/* stts_cli: run a SottoTTS neural voice (c/tts/stts_net.c) on phoneme ids.
 *   stts_cli [-rate R] [-head OUT.txt] [-pcm OUT.raw] VOICE.stts ID ID ...
 *   stts_cli [-rate R] [-head OUT.txt] [-pcm OUT.raw] -text "TEXT" VOICE.stts
 * IDs are the 64-symbol set (tts/stts_ref.py SYMBOLS), BOS 0 first and EOS 1 last; -text makes
 * them with sotto-tts's front end (sotto_tts_ids, tts/stts_frontend.py) and prints them.
 * -head writes each token's frame count on the first line, then one line of the 28 Q8 head
 * outputs per 20 ms frame (tools/stts_check.py compares them with the float reference);
 * -pcm synthesises them with the fixed-point sotto decoder (8 kHz 16-bit mono).
 * SPDX-License-Identifier: MIT */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "stts_net.h"
#include "../fixed/fx.h"
#include "sotto_tts.h"

struct sotto_dec *sotto_dec_create(void);
void sotto_dec_destroy(struct sotto_dec *d);

static void raw_frame(const stts_params_t *p, fx_rawframe_t *r) {
  r->wo = p->wo, r->en = p->en, r->v[0] = p->v[0], r->v[1] = p->v[1];
  memcpy(r->rk, p->rk, sizeof r->rk);
}

int main(int argc, char **argv) {
  int i = 1;
  double rate = 1;
  const char *head = NULL, *pcm = NULL, *text = NULL;
  for (; i < argc && argv[i][0] == '-'; i++) {
    if (!strcmp(argv[i], "-rate") && i + 1 < argc) rate = atof(argv[++i]);
    else if (!strcmp(argv[i], "-head") && i + 1 < argc) head = argv[++i];
    else if (!strcmp(argv[i], "-pcm") && i + 1 < argc) pcm = argv[++i];
    else if (!strcmp(argv[i], "-text") && i + 1 < argc) text = argv[++i];
    else break;
  }
  if (argc - i < (text ? 1 : 2))
    return fprintf(stderr, "usage: stts_cli [-rate R] [-head OUT.txt] [-pcm OUT.raw] {VOICE.stts ID ... | -text TEXT VOICE.stts}\n"), 2;
  FILE *f = fopen(argv[i], "rb");
  if (!f) return perror(argv[i]), 1;
  static unsigned char blob[65536];
  unsigned len = (unsigned)fread(blob, 1, sizeof blob, f);
  fclose(f);
  static stts_t s;
  int r = stts_init(&s, blob, len);
  if (r) return fprintf(stderr, "stts_cli: bad voice (%d)\n", r), 1;
  if (rate != 1) stts_set_rate(&s, (int32_t)(rate * 256 + 0.5));
  int n = argc - i - 1;
  unsigned char *ids = malloc(text ? 4096 : (size_t)n);
  if (text) {
    struct sotto_tts *t = sotto_tts_create(NULL, 0, NULL, 0);
    n = t ? sotto_tts_ids(t, text, ids, 4096) : -1;
    if (n < 0) return fprintf(stderr, "stts_cli: front end failed\n"), 1;
    printf("%s\n", sotto_tts_ipa(t));
    for (int k = 0; k < n; k++) printf("%d%c", ids[k], k + 1 < n ? ' ' : '\n');
    sotto_tts_destroy(t);
  }
  int16_t *tokx = malloc((size_t)n * s.d * sizeof *tokx);
  unsigned char *dur = malloc((size_t)n);
  for (int k = 0; !text && k < n; k++) ids[k] = (unsigned char)atoi(argv[i + 1 + k]);
  int nf = stts_start(&s, ids, n, tokx, dur);
  FILE *fh = head ? fopen(head, "w") : NULL;
  FILE *fp = pcm ? fopen(pcm, "wb") : NULL;
  if (fh) {
    for (int k = 0; k < n; k++) fprintf(fh, "%d%c", dur[k], k + 1 < n ? ' ' : '\n');
  }
  struct sotto_dec *d = fp ? sotto_dec_create() : NULL;
  int16_t o[STTS_NOUT];
  stts_params_t p[2];
  int have = 0, got = 0;
  short out[160];
  for (;;) {
    int ok = stts_frame(&s, o);
    if (ok) {
      got++;
      if (fh) for (int k = 0; k < STTS_NOUT; k++) fprintf(fh, "%d%c", o[k], k + 1 < STTS_NOUT ? ' ' : '\n');
      stts_params(o, &p[have & 1]);
    }
    if (d && have && (ok || have)) {          /* the previous frame, now that its next is known */
      const stts_params_t *a = &p[(have - 1) & 1], *b = ok ? &p[have & 1] : NULL;
      fx_rawframe_t ra, rb;
      raw_frame(a, &ra);
      if (b) raw_frame(b, &rb);
      sotto_dec_synth_raw(d, &ra, b ? &rb : NULL, out);
      fwrite(out, sizeof out[0], 160, fp);
    }
    if (!ok) break;
    have++;
  }
  if (fh) fclose(fh);
  if (fp) fclose(fp), sotto_dec_destroy(d);
  fprintf(stderr, "stts_cli: %d tokens, %d frames (%d)\n", n, got, nf);
  return got == nf ? 0 : 1;
}
