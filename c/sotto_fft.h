/* The FFTs libsotto's sinusoidal core and hiss band use: kiss_fft (c/kissfft/,
   BSD-3, Mark Borgerding), float, unscaled both ways (docs/sinusoidal-core.md).
   SPDX-License-Identifier: MIT */
#ifndef SOTTO_FFT_H
#define SOTTO_FFT_H

#include <string.h>
#include "kissfft/kiss_fft.h"
#include "kissfft/kiss_fftr.h"

typedef struct { float real, imag; } sotto_cpx;   /* the same layout as kiss_fft_cpx */

typedef kiss_fft_cfg sotto_fft_cfg;
typedef kiss_fftr_cfg sotto_fftr_cfg;

/* a complex FFT of n points, inverse when inverse is 1; a real one */
static inline sotto_fft_cfg sotto_fft_alloc(int n, int inverse) { return kiss_fft_alloc(n, inverse, NULL, NULL); }
static inline sotto_fftr_cfg sotto_fftr_alloc(int n, int inverse) { return kiss_fftr_alloc(n, inverse, NULL, NULL); }
static inline void sotto_fft_free(sotto_fft_cfg c) { free(c); }
static inline void sotto_fftr_free(sotto_fftr_cfg c) { free(c); }

/* in and out must not overlap */
static inline void sotto_fft(sotto_fft_cfg c, const sotto_cpx *in, sotto_cpx *out) {
  kiss_fft(c, (const kiss_fft_cpx *)in, (kiss_fft_cpx *)out);
}
/* in place, through a copy (up to 512 points) */
static inline void sotto_fft_inplace(sotto_fft_cfg c, sotto_cpx *x, int n) {
  sotto_cpx in[512];
  memcpy(in, x, (size_t)n * sizeof *x);
  kiss_fft(c, (const kiss_fft_cpx *)in, (kiss_fft_cpx *)x);
}
/* n real samples to n/2 + 1 bins, and back */
static inline void sotto_fftr(sotto_fftr_cfg c, const float *in, sotto_cpx *out) {
  kiss_fftr(c, in, (kiss_fft_cpx *)out);
}
static inline void sotto_fftri(sotto_fftr_cfg c, const sotto_cpx *in, float *out) {
  kiss_fftri(c, (const kiss_fft_cpx *)in, out);
}

#endif
