/* stts_net: the SottoTTS neural voices in integer C (stts_net.h has the use).
 *
 * The float reference is blowfang tools/sotto_tts/model.py infer_stts_np. Its values live on
 * the Q8 grid (int16, step 1/256) wherever it calls _q8, and in between they are float products
 * of int8 weights and per-tensor float scales. Here each product of scales becomes one 24-bit
 * fixed-point multiplier (the float's own precision), so an accumulator of integers times that
 * multiplier, rounded, lands on the same Q8 value the reference rounds to. Where the reference
 * keeps a value unrounded (the first linear layer before HardSwish, the second before the
 * residual's gamma, the duration and position layers) this keeps it with QI = 20 fraction bits.
 *
 * Rounding is half away from zero; numpy's is half to even. The two differ only on exact
 * ties, and the multipliers' own last bit decides more than that, so parity is "the same Q8
 * value nearly everywhere, a step apart now and then" (tools/stts_check.py measures it).
 * SPDX-License-Identifier: MIT */
#include "stts_net.h"
#include <string.h>

#define MBITS 24              /* multiplier precision, as a float32's mantissa */
#define QI 20                 /* fraction bits of the values kept between a layer's two roundings */
#define RMS_K 24              /* extra bits in RMSNorm's per-row factor */

static int16_t rd16(const int16_t *p, int i) {
  const uint8_t *b = (const uint8_t *)(p + i);
  return (int16_t)(b[0] | b[1] << 8);
}
static uint32_t rd32(const uint8_t *b) { return b[0] | b[1] << 8 | (uint32_t)b[2] << 16 | (uint32_t)b[3] << 24; }
static uint16_t rdu16(const uint8_t *b) { return (uint16_t)(b[0] | b[1] << 8); }

static int16_t clamp16(int64_t v) { return (int16_t)(v > 32767 ? 32767 : v < -32767 ? -32767 : v); }

/* v / 2^sh, rounded half away from zero */
static int64_t rsh(int64_t v, int sh) {
  if (sh <= 0) return v << -sh;
  int64_t h = (int64_t)1 << (sh - 1);
  return v >= 0 ? (v + h) >> sh : -((-v + h) >> sh);
}
static int64_t mulr(int64_t v, stts_mul_t m) { return rsh(v * m.m, m.sh); }
/* a / b, b > 0, rounded half away from zero */
/* (divisions of magnitudes only: a Cortex-M links __aeabi_uldivmod, not always the signed one) */
static int64_t rdiv(int64_t a, int64_t b) {
  uint64_t q = ((a >= 0 ? (uint64_t)a : (uint64_t)-a) + (uint64_t)b / 2) / (uint64_t)b;
  return a >= 0 ? (int64_t)q : -(int64_t)q;
}

/* ---- fixed-point multipliers from float32 bits: value = m * 2^e ---- */
typedef struct { uint64_t m; int e; } fpv_t;

static fpv_t f32(uint32_t bits) {
  fpv_t v;
  int ex = (int)(bits >> 23 & 255u);
  v.m = (bits & 0x7FFFFFu) | (ex ? 0x800000u : 0);
  v.e = (ex ? ex : 1) - 150;
  return v;
}
static fpv_t fnorm(fpv_t v, int bits) {          /* m to at most `bits` bits, rounded */
  while (v.m >= (1ull << bits)) v.m = (v.m + 1) >> 1, v.e++;
  return v;
}
static fpv_t fmul(fpv_t a, fpv_t b) {
  a = fnorm(a, 31), b = fnorm(b, 31);
  fpv_t r = {a.m * b.m, a.e + b.e};
  return fnorm(r, 32);
}
static stts_mul_t mkmul(fpv_t v, int pow2) {     /* v * 2^pow2 as m / 2^sh, m < 2^MBITS */
  stts_mul_t r = {0, 0};
  if (!v.m) return r;
  v = fnorm(v, MBITS);
  while (v.m < (1ull << (MBITS - 1))) v.m <<= 1, v.e--;
  int sh = -(v.e + pow2);
  while (sh > 62) v.m = (v.m + 1) >> 1, sh--;
  r.m = (int32_t)v.m, r.sh = (int8_t)sh;
  return r;
}

/* ---- integer log2 and 2^x ---- */
/* log2(x) in Q24, x >= 1 (24 fraction bits by repeated squaring) */
static int32_t ilog2_q24(uint32_t x) {
  int ip = 31;
  while (!(x >> ip)) ip--;
  uint64_t y = ip >= 30 ? (uint64_t)x >> (ip - 30) : (uint64_t)x << (30 - ip);   /* Q30 in [1, 2) */
  int32_t r = ip << 24;
  for (int b = 23; b >= 0; b--) {
    y = (y * y) >> 30;
    if (y >= (2ull << 30)) y >>= 1, r |= 1 << b;
  }
  return r;
}
#define LN2_Q30 744261118     /* ln 2 */
/* ln(x) in QI */
static int32_t iln_qi(uint32_t x) { return (int32_t)rsh((int64_t)ilog2_q24(x) * LN2_Q30, 54 - QI); }

/* 2^(f / 256), f in [0, 256), Q30: the product of 2^(2^-k) for the set bits */
static const uint32_t EXP2_BIT[8] = {1518500250u, 1276901417u, 1170923762u, 1121280436u,
                                     1097253708u, 1085434106u, 1079572136u, 1076653033u};
static uint32_t iexp2_frac_q30(int f) {
  uint64_t r = 1u << 30;
  for (int k = 0; k < 8; k++)
    if (f >> (7 - k) & 1) r = (r * EXP2_BIT[k] + (1u << 29)) >> 30;
  return (uint32_t)r;
}

/* ---- loading ---- */
static uint32_t crc32_le(const uint8_t *p, uint32_t n) {
  uint32_t c = 0xFFFFFFFFu;
  while (n--) {
    c ^= *p++;
    for (int k = 0; k < 8; k++) c = c >> 1 ^ (0xEDB88320u & (0u - (c & 1)));
  }
  return ~c;
}

typedef struct { const uint8_t *p, *end; int bad; } rdr_t;
static const int8_t *get_i8(rdr_t *r, uint32_t n, fpv_t *scale) {
  if (r->bad || r->p + 4 + n > r->end) { r->bad = 1; return 0; }
  *scale = f32(rd32(r->p));
  const int8_t *w = (const int8_t *)(r->p + 4);
  r->p += 4 + n;
  return w;
}
static const int16_t *get_bq(rdr_t *r, uint32_t n) {
  if (r->bad || r->p + 2 * n > r->end) { r->bad = 1; return 0; }
  const int16_t *b = (const int16_t *)r->p;
  r->p += 2 * n;
  return b;
}

/* the header's shape, checked against the limits; 0 or -1 (bad), -3 (too big) */
static int read_header(stts_t *s, const uint8_t *h) {
  memset(s, 0, sizeof *s);
  if (memcmp(h, "STTS", 4) || rdu16(h + 4) != 1 || rdu16(h + 6) != 32) return -1;
  s->vocab = rdu16(h + 8), s->e = rdu16(h + 10), s->d = rdu16(h + 12);
  s->n_tok = rdu16(h + 14), s->n_frm = rdu16(h + 16), s->kern = rdu16(h + 18);
  int mult = rdu16(h + 20), nout = rdu16(h + 22);
  s->dm = s->d * mult;
  if (s->d > STTS_DMAX || s->dm > STTS_DMAX || s->e > STTS_EMAX || s->kern > STTS_KMAX || !(s->kern & 1) ||
      s->n_tok > STTS_BMAX || s->n_frm > STTS_BMAX || nout != STTS_NOUT)
    return -3;
  return 0;
}

uint32_t stts_part_a_bytes(const uint8_t *h) {
  uint32_t vocab = rdu16(h + 8), e = rdu16(h + 10), d = rdu16(h + 12), n_tok = rdu16(h + 14);
  uint32_t kern = rdu16(h + 18), dm = d * rdu16(h + 20);
  uint32_t blk = (4 + d * kern) + 2 * d + (4 + d) + (4 + dm * d) + 2 * dm + (4 + d * dm) + 2 * d + (4 + d);
  return (4 + vocab * e) + (4 + d * e) + 2 * d + n_tok * blk;
}

static void read_blocks(rdr_t *r, stts_t *s, stts_blk_t *B, int nb) {
  int d = s->d, dm = s->dm;
  fpv_t sc;
  for (int i = 0; i < nb; i++) {
    B[i].dw = get_i8(r, (uint32_t)(d * s->kern), &sc), B[i].mdw = mkmul(sc, 0);
    B[i].dwb = get_bq(r, (uint32_t)d);
    B[i].nw = get_i8(r, (uint32_t)d, &sc), B[i].mn = mkmul(sc, 8 + 12);   /* 256 sn 4096 */
    B[i].p1 = get_i8(r, (uint32_t)(dm * d), &sc), B[i].mp1 = mkmul(sc, QI - 8);  /* QI out */
    B[i].p1b = get_bq(r, (uint32_t)dm);
    B[i].p2 = get_i8(r, (uint32_t)(d * dm), &sc), B[i].mp2 = mkmul(sc, QI - 8);  /* QI out */
    B[i].p2b = get_bq(r, (uint32_t)d);
    B[i].g = get_i8(r, (uint32_t)d, &sc), B[i].mg = mkmul(sc, 8 - QI);
  }
}

int stts_init_parts(stts_t *s, const uint8_t *hdr, const uint8_t *a, uint32_t a_len, const uint8_t *b,
                    uint32_t b_len) {
  int e = read_header(s, hdr);
  if (e) return e;
  uint32_t pay = rd32(hdr + 28);                      /* (no sum that could wrap) */
  if (a_len != stts_part_a_bytes(hdr) || a_len > pay || b_len != pay - a_len) return -1;
  int d = s->d;
  fpv_t se, sp, sc;
  rdr_t r = {a, a + a_len, 0};                        /* part A: the token side */
  s->emb = get_i8(&r, (uint32_t)(s->vocab * s->e), &se);
  s->proj = get_i8(&r, (uint32_t)(d * s->e), &sp);
  s->projb = get_bq(&r, (uint32_t)d);
  s->memb = mkmul(fmul(se, sp), 8);                   /* x_q = 256 se sp acc + b */
  read_blocks(&r, s, s->tok, s->n_tok);
  if (r.bad || r.p != r.end) return -1;
  rdr_t q = {b, b + b_len, 0};                        /* part B: the frame side */
  read_blocks(&q, s, s->frm, s->n_frm);
  s->dur = get_i8(&q, (uint32_t)d, &sc), s->mdur = mkmul(sc, QI - 8);
  s->durb = get_bq(&q, 1);
  s->pos = get_i8(&q, (uint32_t)(d * 3), &sc), s->mpos = mkmul(sc, 0);
  s->posb = get_bq(&q, (uint32_t)d);
  s->head = get_i8(&q, (uint32_t)(STTS_NOUT * d), &sc), s->mhead = mkmul(sc, 0);
  s->headb = get_bq(&q, STTS_NOUT);
  if (q.bad || q.p != q.end) return -1;
  stts_set_rate(s, 256);
  return 0;
}

int stts_init(stts_t *s, const uint8_t *blob, uint32_t len) {
  if (len < 40) return -1;
  int e = read_header(s, blob);
  if (e) return e;
  uint32_t pay = rd32(blob + 28), a = stts_part_a_bytes(blob);
  if (len != 32 + pay + 8 || a > pay) return -1;
  if (crc32_le(blob + 32, pay) != rd32(blob + 32 + pay) || crc32_le(blob, 32 + pay) != rd32(blob + 36 + pay))
    return -2;
  return stts_init_parts(s, blob, blob + 32, a, blob + 32 + a, pay - a);
}

/* dur = max(1, round(expm1(logd) * scale)): the m-th threshold is ln(1 + (m - 0.5) / scale) */
void stts_set_rate(stts_t *s, int32_t scale_q8) {
  if (scale_q8 < 32) scale_q8 = 32;
  for (int m = 1; m <= STTS_DURMAX; m++) {
    /* ln((2 scale + (2m - 1) 256) / (2 scale)), each side scaled into 32 bits */
    uint32_t a = (uint32_t)(2 * scale_q8 + (2 * m - 1) * 256), b = (uint32_t)(2 * scale_q8);
    s->dthr[m - 1] = iln_qi(a) - iln_qi(b);
  }
}

/* ---- one ConvNeXt-1D block, output row t of stage st ---- */
static uint64_t isqrt64(uint64_t x) {
  uint64_t r = 0, b = 1ull << 62;
  while (b > x) b >>= 2;
  while (b) {
    if (x >= r + b) x -= r + b, r = (r >> 1) + b;
    else r >>= 1;
    b >>= 2;
  }
  return r;
}

static const int16_t *ring_row(const stts_t *s, const stts_stage_t *st, int32_t i) {
  return (i < 0 || i >= st->in) ? 0 : st->row[i % s->kern];
}

static void block_row(const stts_t *s, const stts_blk_t *B, const stts_stage_t *st, int32_t t, int16_t *out) {
  int d = s->d, dm = s->dm, kern = s->kern, half = kern / 2, c, j, k;
  int16_t y[STTS_DMAX], h[STTS_DMAX];
  const int16_t *x = ring_row(s, st, t);
  /* depthwise convolution, zero rows past either end, Q8 */
  int64_t S = 0;
  for (c = 0; c < d; c++) {
    int32_t acc = 0;
    for (k = 0; k < kern; k++) {
      const int16_t *xr = ring_row(s, st, t + k - half);
      if (xr) acc += xr[c] * B->dw[c * kern + k];
    }
    y[c] = clamp16(mulr(acc, B->mdw) + rd16(B->dwb, c));
    S += (int32_t)y[c] * y[c];
  }
  /* RMSNorm: y * w / sqrt(mean(y^2) + 1e-5), with y in Q8: sq = 2^k sqrt(S / d + 0.65536),
     k as large as the 64-bit sum allows (up to 20) so sq's truncation stays far below a step */
  int k2 = 20;
  while (k2 > 8 && ((uint64_t)S >> (62 - 2 * k2))) k2--;
  uint64_t z = ((uint64_t)S << (2 * k2)) / (uint64_t)d + (uint64_t)rsh(720575940379ll, 40 - 2 * k2);
  int64_t sq = (int64_t)isqrt64(z);
  if (sq < 1) sq = 1;
  int64_t G = (int64_t)(((uint64_t)(uint32_t)B->mn.m << (RMS_K + k2 - 12)) / (uint64_t)sq);
  for (c = 0; c < d; c++) y[c] = clamp16(rsh((int64_t)y[c] * B->nw[c] * G, B->mn.sh + RMS_K));
  /* HardSwish(p1 y + b), p1's output kept in QI */
  for (j = 0; j < dm; j++) {
    int32_t acc = 0;
    const int8_t *w = B->p1 + j * d;
    for (c = 0; c < d; c++) acc += y[c] * w[c];
    int64_t u = mulr(acc, B->mp1) + ((int64_t)rd16(B->p1b, j) << (QI - 8));
    int64_t tt = u + ((int64_t)3 << QI);
    tt = tt < 0 ? 0 : tt > ((int64_t)6 << QI) ? ((int64_t)6 << QI) : tt;
    h[j] = clamp16(rdiv(u * tt, (int64_t)6 << (2 * QI - 8)));
  }
  /* x + gamma (p2 h + b), p2's output kept in QI */
  for (c = 0; c < d; c++) {
    int32_t acc = 0;
    const int8_t *w = B->p2 + c * dm;
    for (j = 0; j < dm; j++) acc += h[j] * w[j];
    int64_t o = mulr(acc, B->mp2) + ((int64_t)rd16(B->p2b, c) << (QI - 8));
    out[c] = clamp16(x[c] + mulr(o * B->g[c], B->mg));
  }
}

/* the position input (2p + 1) / 2D in 32 bits, QI (stts_frame) */
typedef char stts_durmax_fits[STTS_DURMAX <= 2000 ? 1 : -1];

/* ---- the streaming stacks ---- */
static void sink_row(stts_t *s, const int16_t *x) {
  if (s->sink == 0) {
    memcpy(s->tokx + s->st[s->n_tok].in * s->d, x, (size_t)s->d * sizeof *x);
    s->st[s->n_tok].in++;                 /* the token stack's output count */
    return;
  }
  int16_t *o = s->q[(s->qh + s->qn) % STTS_QLEN];
  for (int k = 0; k < STTS_NOUT; k++) {
    int32_t acc = 0;
    const int8_t *w = s->head + k * s->d;
    for (int c = 0; c < s->d; c++) acc += x[c] * w[c];
    o[k] = clamp16(mulr(acc, s->mhead) + rd16(s->headb, k));
  }
  s->qn++;
}

/* A row into stage i (or the sink past the last stage). The stages then run as a depth-first
   recursion would (each row a stage makes goes all the way down before the stage makes the next,
   so no ring holds more than kern rows) but in a loop: the deepest stage with a row ready goes
   first. No recursion, so a firmware's static stack check can bound it. */
static void push(stts_t *s, int i, const int16_t *row) {
  int nb = s->sink ? s->n_frm : s->n_tok;
  if (i >= nb) { sink_row(s, row); return; }
  stts_stage_t *st = &s->st[i];
  memcpy(st->row[st->in % s->kern], row, (size_t)s->d * sizeof *row);
  st->in++;
}

/* stage i can make a row: its centre's right half is in, or it is done (flushing: zeros past the end) */
static int ready(const stts_t *s, int i) {
  const stts_stage_t *st = &s->st[i];
  return st->out < st->in && (st->done || st->out <= st->in - 1 - s->kern / 2);
}

/* The frame stack stops at its first finished frame (stts_frame reads it, and the next call
   carries on where this stopped), so no call does more than one frame's work, the end of an
   utterance too, and one queued frame is enough. The token stack runs until nothing is ready. */
static void pump(stts_t *s) {
  int nb = s->sink ? s->n_frm : s->n_tok;
  int16_t out[STTS_DMAX];
  for (;;) {
    if (s->sink && s->qn) return;
    int i = nb - 1;
    while (i >= 0 && !ready(s, i)) i--;
    if (i < 0) return;
    stts_stage_t *st = &s->st[i];
    block_row(s, (s->sink ? s->frm : s->tok) + i, st, st->out, out);
    st->out++;
    push(s, i + 1, out);
  }
}

static void stage_emit(stts_t *s, const int16_t *row) {
  push(s, 0, row);
  pump(s);
}

static void stages_flush(stts_t *s) {
  int nb = s->sink ? s->n_frm : s->n_tok;
  for (int i = 0; i < nb; i++) {
    s->st[i].done = 1;
    pump(s);
  }
}

int stts_start(stts_t *s, const uint8_t *ids, int n, int16_t *tokx, uint8_t *dur) {
  int d = s->d, e = s->e, total = 0;
  s->ids = ids, s->tokx = tokx, s->durs = dur, s->n = n;
  memset(s->st, 0, sizeof s->st);
  s->sink = 0, s->qh = s->qn = 0;
  for (int t = 0; t < n; t++) {
    int16_t x[STTS_DMAX];
    const int8_t *em = s->emb + (ids[t] < s->vocab ? ids[t] : 0) * e;
    for (int c = 0; c < d; c++) {
      int32_t acc = 0;
      for (int j = 0; j < e; j++) acc += em[j] * s->proj[c * e + j];
      x[c] = clamp16(mulr(acc, s->memb) + rd16(s->projb, c));
    }
    stage_emit(s, x);
  }
  stages_flush(s);
  for (int t = 0; t < n; t++) {
    const int16_t *x = tokx + t * d;
    int32_t acc = 0;
    for (int c = 0; c < d; c++) acc += x[c] * s->dur[c];
    int64_t l = mulr(acc, s->mdur) + ((int64_t)rd16(s->durb, 0) << (QI - 8));   /* ln(1 + frames), QI */
    int m = 0;
    while (m < STTS_DURMAX && l >= s->dthr[m]) m++;
    dur[t] = (uint8_t)(m < 1 ? 1 : m);
    total += dur[t];
  }
  memset(s->st, 0, sizeof s->st);
  s->sink = 1, s->ti = 0, s->tp = 0;
  return total;
}

int stts_frame(stts_t *s, int16_t out[STTS_NOUT]) {
  for (;;) {
    if (s->n_frm) pump(s);                /* what the last call left ready */
    if (s->qn) break;
    if (s->ti >= s->n) {                  /* the end: the stages finish one by one, as rows allow */
      int i = 0;
      while (i < s->n_frm && s->st[i].done) i++;
      if (i >= s->n_frm) return 0;
      s->st[i].done = 1;                  /* the stage before it (if any) is done and empty */
      continue;
    }
    /* the frame's input: its token's state plus the position layer, Q8 */
    int D = s->durs[s->ti], p = s->tp, d = s->d;
    if (p == 0) s->lq = (int32_t)rdiv(iln_qi((uint32_t)D), 3);   /* once a token */
    /* (2p + 1) / 2D, QI: p < D <= STTS_DURMAX, so 32 bits hold it */
    int32_t aq = (int32_t)((((uint32_t)(2 * p + 1) << QI) + (uint32_t)D) / (uint32_t)(2 * D));
    int32_t bq = (1 << QI) - aq;
    int32_t lq = s->lq;
    const int16_t *x = s->tokx + s->ti * d;
    int16_t h[STTS_DMAX];
    for (int c = 0; c < d; c++) {
      const int8_t *w = s->pos + 3 * c;
      int64_t acc = (int64_t)w[0] * aq + (int64_t)w[1] * bq + (int64_t)w[2] * lq;
      int64_t vq = mulr(acc, s->mpos) + ((int64_t)rd16(s->posb, c) << (QI - 8));
      h[c] = clamp16(x[c] + rsh(vq, QI - 8));
    }
    if (++s->tp >= D) s->ti++, s->tp = 0;
    if (s->n_frm) push(s, 0, h);
    else sink_row(s, h);
  }
  memcpy(out, s->q[s->qh], sizeof s->q[0]);
  s->qh = (s->qh + 1) % STTS_QLEN, s->qn--;
  return 1;
}

/* ---- head -> the decoder's frame ---- */
static int argmax3(const int16_t *v) { return v[1] > v[0] ? (v[2] > v[1] ? 2 : 1) : (v[2] > v[0] ? 2 : 0); }

void stts_params(const int16_t o[STTS_NOUT], stts_params_t *p) {
  /* f0 = clip(150 2^clip(o0, -2, 2), 50, 500); wo = f0 / 8000 * 2^32 = 805306368 / 10 * 2^(c / 256) */
  int32_t c = o[0] < -512 ? -512 : o[0] > 512 ? 512 : o[0];
  int ip = c >> 8, f = c & 255;                         /* floor */
  uint64_t num = 805306368ull * iexp2_frac_q30(f);       /* Q30 */
  num = ip >= 0 ? num << ip : num >> -ip;
  uint64_t wo = (num + (5ull << 30)) / (10ull << 30);
  if (wo < 26843546u) wo = 26843546u;                   /* 50 Hz, the decoder's WO_MIN */
  if (wo > 268435456u) wo = 268435456u;                 /* 500 Hz */
  p->wo = (uint32_t)wo;
  int32_t en = o[1] * 30 + 50 * 256;
  p->en = en < -60 * 256 ? -60 * 256 : en > 86 * 256 ? 86 * 256 : en;
  p->v[0] = (int16_t)argmax3(o + 2), p->v[1] = (int16_t)argmax3(o + 5);
  int32_t sum = 0;
  for (int k = 0; k < 20; k++) sum += o[8 + k];
  for (int k = 0; k < 20; k++) {
    int32_t r = 20 * o[8 + k] - sum;
    p->rk[k] = r < -80 * 256 ? -80 * 256 : r > 90 * 256 ? 90 * 256 : r;
  }
}
