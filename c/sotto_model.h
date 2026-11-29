/*
 * Sinusoidal speech analysis and synthesis model declarations.
 * Written from docs/sinusoidal-core.md.
 * SPDX-License-Identifier: MIT
 */

#ifndef SOTTO_MODEL_H
#define SOTTO_MODEL_H

#include <stdint.h>
#include "sotto_fft.h"

#define SOTTO_MAX_AMP 160

#define SM_PI         3.141592654
#define SM_TWO_PI     6.283185307
#define SM_FS         8000
#define SM_N          80
#define SM_M          320
#define SM_NW         279
#define SM_NFFT       512
#define SM_TW         40
#define SM_P_MIN      20
#define SM_P_MAX      160
#define SM_V_THRESH   6.0
#define SM_PHASE_NFFT 128

typedef struct {
    float Wo;
    int L;
    float A[SOTTO_MAX_AMP + 1];
    float phi[SOTTO_MAX_AMP + 1];
    int voiced;
} sotto_model;

/* 64 bits everywhere, so wasm32 and Windows (32-bit long) give the same phases as 64-bit Linux */
typedef struct {
    uint64_t next;
} sm_rand;

void sm_rand_init(sm_rand *r);
int sm_rand_next(sm_rand *r);

void sm_analysis_window(sotto_fft_cfg fwd512, float w[SM_M], float W[SM_NFFT]);
void sm_dft_speech(sotto_fft_cfg fwd512, sotto_cpx Sw[SM_NFFT], const float Sn[SM_M], const float w[SM_M]);
void sm_refine_pitch(sotto_model *m, const sotto_cpx Sw[SM_NFFT]);
void sm_amplitudes(sotto_model *m, const sotto_cpx Sw[SM_NFFT]);
float sm_voicing(sotto_model *m, const sotto_cpx Sw[SM_NFFT], const float W[SM_NFFT]);

void sm_synthesis_window(float Pn[2 * SM_N]);
void sm_min_phase(sotto_fft_cfg fwd128, sotto_fft_cfg inv128, sotto_cpx H[SOTTO_MAX_AMP + 1], const sotto_model *m);
void sm_phase_synth(sotto_model *m, float *ex_phase, const sotto_cpx H[SOTTO_MAX_AMP + 1], sm_rand *rng);
void sm_postfilter(sotto_model *m, float *bg_est, sm_rand *rng);
void sm_synthesise(sotto_fftr_cfg inv512, float Sn_[2 * SM_N], const sotto_model *m, const float Pn[2 * SM_N]);

#endif
