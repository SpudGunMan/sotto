/* stts_net: the SottoTTS neural voices (Sotto-Micro, Sotto-Sweet) in integer C.
 *
 * A voice is an STTS blob (blowfang tools/sotto_tts/model.py export_stts: int8 weights with a
 * float scale per tensor, int16 Q8 biases, CRC-32 checked). It turns a sequence of phoneme ids
 * (the 64-symbol set of blowfang tools/sotto_tts/phonemes.py) into one 28-value frame every 20 ms:
 * log2 pitch, energy, the voicing of the two 10 ms halves, and a 20-band envelope, which
 * stts_params() turns into the sotto decoder's own frame (pitch, energy, voicing, rk[20]) for its
 * synthesiser. No codebook, no bitstream: the network drives the synthesiser directly.
 *
 * Integer only: no floating point, no libm, no malloc. The float scales are read from their
 * IEEE-754 bits at load time. It reproduces the float reference (model.py infer_stts_np) to the
 * Q8 step: the same rounding points, with fixed-point multipliers in place of float products.
 *
 *   stts_t s;      // 5.7 KB at the limits below; 2.4 KB with -DSTTS_DMAX=32 -DSTTS_KMAX=5
 *                  // -DSTTS_BMAX=2 (enough for Micro)
 *   if (stts_init(&s, blob, blob_len)) fail;
 *   int nf = stts_start(&s, ids, n, tokbuf, dur); // tokbuf: n * d int16, dur: n bytes
 *   int16_t o[STTS_NOUT];
 *   while (stts_frame(&s, o)) { ... stts_params(o, &p) ... }
 *
 * The frames come out streaming (each block's kernel-5 convolution holds a few rows), so the
 * memory is the token buffer plus the state, whatever the length of the utterance.
 * SPDX-License-Identifier: MIT */
#ifndef STTS_NET_H
#define STTS_NET_H
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

#define STTS_NOUT 28
/* the largest voice it takes (each a -D to shrink the state for a small radio) */
#ifndef STTS_DMAX
#define STTS_DMAX 48          /* model width d (micro 24, sweet 32, rich 40) */
#endif
#ifndef STTS_EMAX
#define STTS_EMAX 16          /* embedding width e */
#endif
#ifndef STTS_KMAX
#define STTS_KMAX 7           /* depthwise kernel */
#endif
#ifndef STTS_BMAX
#define STTS_BMAX 4           /* blocks per stack */
#endif
#ifndef STTS_DURMAX
#define STTS_DURMAX 96        /* longest token, frames (1.92 s); longer ones are clamped */
#endif
#ifndef STTS_QLEN
#define STTS_QLEN 1           /* finished frames waiting to be read (one is enough) */
#endif

typedef struct { int32_t m; int8_t sh; } stts_mul_t;   /* x * m / 2^sh */

typedef struct {
  const int8_t *dw, *nw, *p1, *p2, *g;
  const int16_t *dwb, *p1b, *p2b;    /* unaligned in the blob: read bytewise */
  stts_mul_t mdw, mn, mp1, mp2, mg;
} stts_blk_t;

typedef struct {
  int16_t row[STTS_KMAX][STTS_DMAX];  /* the last kern input rows, a ring */
  int32_t in, out;                    /* rows pushed, rows produced */
  int8_t done;
} stts_stage_t;

typedef struct stts {
  /* the voice */
  int vocab, e, d, n_tok, n_frm, kern, dm;
  const int8_t *emb, *proj, *dur, *pos, *head;
  const int16_t *projb, *durb, *posb, *headb;
  stts_mul_t memb, mdur, mpos, mhead;
  stts_blk_t tok[STTS_BMAX], frm[STTS_BMAX];
  int32_t dthr[STTS_DURMAX];          /* log duration thresholds, QI (20 fraction bits) (stts_set_rate) */
  /* the utterance */
  const uint8_t *ids;
  int16_t *tokx;                      /* n x d token states */
  uint8_t *durs;
  int n, ti, tp;                      /* tokens, the token and frame within it being fed */
  int32_t lq;                         /* ln(D) / 3 of the token being fed, QI */
  stts_stage_t st[STTS_BMAX + 1];
  int16_t q[STTS_QLEN][STTS_NOUT];
  int qh, qn;
  int sink;                           /* 0: token stack into tokx, 1: frame stack into q */
} stts_t;

/* The same from a voice in two pieces (a radio keeps the token side, part A, elsewhere and copies it
   into RAM only for stts_start; the frames need only part B): hdr is the blob's 32-byte header,
   part A the payload's first stts_part_a_bytes(hdr) bytes (embedding, projection, token blocks),
   part B the rest of the payload (frame blocks, duration, position, head). No CRC check here.
   Part A must stay in place until stts_start has returned, part B as long as frames are read. */
int stts_init_parts(stts_t *s, const uint8_t *hdr, const uint8_t *a, uint32_t a_len, const uint8_t *b,
                    uint32_t b_len);
uint32_t stts_part_a_bytes(const uint8_t *hdr);

/* the sotto decoder's frame, as c/fixed/sotto_fx_dec.c's dframe_t holds it */
typedef struct {
  uint32_t wo;        /* pitch, Q32 turns per sample (f0 / 8000 * 2^32) */
  int32_t en;         /* energy, dB Q8 */
  int32_t rk[20];     /* envelope, dB Q8, zero mean */
  int16_t v[2];       /* voicing of the two halves: 0 unvoiced, 1 voiced, 2 mixed */
} stts_params_t;

/* 0, or -1 bad magic/size, -2 CRC, -3 a size this build can't hold */
int stts_init(stts_t *s, const uint8_t *blob, uint32_t len);
/* speaking rate: frames per token times scale_q8 / 256 (256 = as trained). Uses a table of
   ln(1 + (m - 0.5) / scale) values, computed here with integers. */
void stts_set_rate(stts_t *s, int32_t scale_q8);
/* Runs the token stack over ids[0..n) (first BOS 0, last EOS 1), writes the state rows into
   tokx (n * d) and each token's frame count into dur; returns the total frames. */
int stts_start(stts_t *s, const uint8_t *ids, int n, int16_t *tokx, uint8_t *dur);
/* the next frame's 28 head outputs, Q8; 0 after the last */
int stts_frame(stts_t *s, int16_t out[STTS_NOUT]);
/* model.py head_to_sfrm10ms + sotto_synth_oracle's sfrm_to_dframe, in integers */
void stts_params(const int16_t out[STTS_NOUT], stts_params_t *p);

#ifdef __cplusplus
}
#endif
#endif
