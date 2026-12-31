/* WebAssembly entry points for sotto-tts (c/tts/sotto_tts.c): the text-to-speech page
 * (docs/tts.html) types text into tts_text(), calls tts_say() and plays tts_pcm(). Everything
 * the K6 would run: the unit tables and prosody trees, the fixed-point sotto 1200 coder, and
 * the fixed-point decoder (the same bits and samples as c/tts/sotto_tts -pcm).
 * SPDX-License-Identifier: MIT */
#include <stdlib.h>
#include <string.h>
#include "../sotto.h"
#include "../tts/sotto_tts.h"

#define EXPORT(name) __attribute__((export_name(#name)))
#define MAXTEXT 8192

static char text[MAXTEXT];
static struct sotto_tts *tts[2];
static short *pcm;
static int npcm;

/* the buffer the page writes its text into (NUL-terminated ASCII, up to MAXTEXT - 1 bytes) */
EXPORT(tts_text) char *tts_text(void) { return text; }
EXPORT(tts_text_max) int tts_text_max(void) { return MAXTEXT; }

/* table 0: the diphone table (37 KB), 1: the robot table (493 B); trained 0: rule prosody,
   1: the trained trees; nowords 1: callsigns from the table, not the whole-word units. Returns the number of superframes, or -1. The speech is then in
   tts_pcm() (8 kHz, tts_npcm() samples). */
EXPORT(tts_say) int tts_say(int table, double rate, double pitch, int trained, int nowords) {
  table = table ? 1 : 0;
  if (!tts[table])
    tts[table] = table ? sotto_tts_create(sotto_tts_robot, sotto_tts_robot_len, sotto_tts_prosody, sotto_tts_prosody_len)
                       : sotto_tts_create(sotto_tts_diphone, sotto_tts_diphone_len, sotto_tts_prosody, sotto_tts_prosody_len);
  struct sotto_tts *t = tts[table];
  if (!t) return -1;
  text[MAXTEXT - 1] = 0;
  sotto_tts_trained(t, trained);
  if (sotto_tts_set_words(t, nowords ? NULL : sotto_tts_wordunits, sotto_tts_wordunits_len)) return -1;
  int n = sotto_tts_say(t, text, rate, pitch);
  if (n < 0) return -1;
  free(pcm);
  pcm = malloc((size_t)(n + 4) * SOTTO_LR_SAMPLES_PER_FRAME * sizeof *pcm);
  struct sotto_lr_dec *d = sotto_lr_dec_create();
  if (!pcm || !d) return free(d), -1;
  npcm = 0;
  const unsigned char *sf = sotto_tts_superframes(t);
  for (int k = 0; k < n; k++) {
    sotto_lr_decode(d, sf + SOTTO_BYTES_PER_FRAME * k, 1, pcm + npcm);
    if (k >= SOTTO_LR_DEC_DELAY) npcm += SOTTO_LR_SAMPLES_PER_FRAME;
  }
  while (npcm < (n + 2) * SOTTO_LR_SAMPLES_PER_FRAME && sotto_lr_dec_flush(d, pcm + npcm)) npcm += SOTTO_LR_SAMPLES_PER_FRAME;
  sotto_lr_dec_destroy(d);
  return n;
}

EXPORT(tts_pcm) short *tts_pcm(void) { return pcm; }
EXPORT(tts_npcm) int tts_npcm(void) { return npcm; }
EXPORT(tts_superframes) const unsigned char *tts_superframes(int table) { return sotto_tts_superframes(tts[table ? 1 : 0]); }
EXPORT(tts_phones) const char *tts_phones(int table) { return sotto_tts_phones(tts[table ? 1 : 0]); }
EXPORT(tts_words) const char *tts_words(int table) { return sotto_tts_words(tts[table ? 1 : 0]); }
EXPORT(tts_word_times) const double *tts_word_times(int table) {
  const double *t0;
  sotto_tts_word_times(tts[table ? 1 : 0], &t0);
  return t0;
}
EXPORT(tts_table_bytes) int tts_table_bytes(int table) { return table ? (int)sotto_tts_robot_len : (int)sotto_tts_diphone_len; }
EXPORT(tts_prosody_bytes) int tts_prosody_bytes(void) { return (int)sotto_tts_prosody_len; }

/* ---- the neural voices (c/tts/stts_net.c): text -> phoneme ids (sotto_tts_ids, no espeak) ->
   the network's raw frame parameters every 20 ms -> sotto's fixed-point synthesiser
   (sotto_dec_synth_raw), the same as c/tts/stts_cli -text -pcm ---- */
#include "../tts/stts_net.h"
#include "../fixed/fx.h"
struct sotto_dec *sotto_dec_create(void);
void sotto_dec_destroy(struct sotto_dec *d);

static struct sotto_tts *fe;
static stts_t net[2];
static int net_ok[2];
static uint8_t ids[4096], durs[4096];
static int nids;
static double wtimes[1024];
static int nwords;

static void rawf(const stts_params_t *p, double pitch, fx_rawframe_t *r) {
  double wo = p->wo * pitch;
  if (wo < 26843546.0) wo = 26843546.0;
  if (wo > 268435456.0) wo = 268435456.0;
  r->wo = (uint32_t)wo, r->en = p->en, r->v[0] = p->v[0], r->v[1] = p->v[1];
  memcpy(r->rk, p->rk, sizeof r->rk);
}

/* voice 0: Micro, 1: Sweet. rate > 1 speaks faster, pitch scales f0. Returns the 20 ms frames,
   or -1; the speech is then in tts_pcm(), the IPA in tts_neural_ipa() and each word's start
   (seconds) in tts_neural_word_times() */
EXPORT(tts_neural) int tts_neural(int voice, double rate, double pitch) {
  voice = voice ? 1 : 0;
  if (!net_ok[voice]) {
    if (voice ? stts_init(&net[1], sotto_tts_sweet, sotto_tts_sweet_len)
              : stts_init(&net[0], sotto_tts_micro, sotto_tts_micro_len)) return -1;
    net_ok[voice] = 1;
  }
  if (!fe && !(fe = sotto_tts_create(NULL, 0, NULL, 0))) return -1;
  text[MAXTEXT - 1] = 0;
  nids = sotto_tts_ids(fe, text, ids, (int)sizeof ids);
  if (nids < 2) return -1;
  stts_t *s = &net[voice];
  stts_set_rate(s, (int32_t)(256.0 / (rate > 0.2 ? rate : 0.2) + 0.5));
  static int16_t tokx[4096 * STTS_DMAX];
  int frames = stts_start(s, ids, nids, tokx, durs);
  nwords = 0;
  int at = 0;
  for (int k = 0; k < nids; k++) {         /* a word starts at a phoneme after BOS or a space */
    int prev = k ? ids[k - 1] : -1;
    if ((prev == 0 || prev == 2) && ids[k] >= 10 && nwords < 1024) wtimes[nwords++] = at * 0.02;
    at += durs[k];
  }
  free(pcm);
  pcm = malloc((size_t)(frames + 2) * 160 * sizeof *pcm);
  struct sotto_dec *d = sotto_dec_create();
  if (!pcm || !d) return free(d), -1;
  npcm = 0;
  int16_t o[STTS_NOUT];
  stts_params_t p[2];
  int have = 0, left = frames;
  for (;;) {
    int ok = left > 0 && stts_frame(s, o);
    if (ok) left--, stts_params(o, &p[have & 1]);
    if (!have && !ok) break;
    if (have) {
      fx_rawframe_t a, b;
      rawf(&p[(have - 1) & 1], pitch, &a);
      if (ok) rawf(&p[have & 1], pitch, &b);
      sotto_dec_synth_raw(d, &a, ok ? &b : 0, pcm + npcm);
      npcm += 160;
      have = ok ? have + 1 : 0;
      if (!ok) break;
    } else have = 1;
  }
  sotto_dec_destroy(d);
  return frames;
}

EXPORT(tts_neural_ipa) const char *tts_neural_ipa(void) { return fe ? sotto_tts_ipa(fe) : ""; }
EXPORT(tts_neural_word_times) const double *tts_neural_word_times(void) { return wtimes; }
EXPORT(tts_neural_words) int tts_neural_words(void) { return nwords; }
EXPORT(tts_neural_ids) int tts_neural_ids(void) { return nids; }
EXPORT(tts_voice_bytes) int tts_voice_bytes(int voice) { return voice ? (int)sotto_tts_sweet_len : (int)sotto_tts_micro_len; }
