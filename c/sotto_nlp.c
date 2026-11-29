/*
 * Non-linear pitch estimator implementation.
 * Written from docs/sinusoidal-core.md.
 * SPDX-License-Identifier: MIT
 */

#include "sotto_nlp.h"

#include <math.h>
#include <stdlib.h>

struct sm_nlp {
    float sq[SM_M];
    float mem_x;
    float mem_y;
    float mem_fir[48];
    float w[64];
    sotto_fft_cfg fwd512;
};

static const float fir[48] = {
    -1.0818124e-03, -1.1008344e-03, -9.2768838e-04, -4.2289438e-04,
     5.5034190e-04,  2.0029849e-03,  3.7058509e-03,  5.1449415e-03,
     5.5924666e-03,  4.3036754e-03,  8.0284511e-04, -4.8204610e-03,
    -1.1705810e-02, -1.8199275e-02, -2.2065282e-02, -2.0920610e-02,
    -1.2808831e-02,  3.2204775e-03,  2.6683811e-02,  5.5520624e-02,
     8.6305944e-02,  1.1480192e-01,  1.3674206e-01,  1.4867556e-01,
     1.4867556e-01,  1.3674206e-01,  1.1480192e-01,  8.6305944e-02,
     5.5520624e-02,  2.6683811e-02,  3.2204775e-03, -1.2808831e-02,
    -2.0920610e-02, -2.2065282e-02, -1.8199275e-02, -1.1705810e-02,
    -4.8204610e-03,  8.0284511e-04,  4.3036754e-03,  5.5924666e-03,
     5.1449415e-03,  3.7058509e-03,  2.0029849e-03,  5.5034190e-04,
    -4.2289438e-04, -9.2768838e-04, -1.1008344e-03, -1.0818124e-03
};

struct sm_nlp *sm_nlp_create(void) {
    struct sm_nlp *s = calloc(1, sizeof(*s));
    if (!s) {
        return NULL;
    }

    for (int i = 0; i < 64; i++) {
        s->w[i] = 0.5 - 0.5 * cosf(2 * SM_PI * i / (64 - 1));
    }

    s->fwd512 = sotto_fft_alloc(SM_NFFT, 0);
    if (!s->fwd512) {
        free(s);
        return NULL;
    }

    return s;
}

void sm_nlp_destroy(struct sm_nlp *s) {
    if (!s) {
        return;
    }
    sotto_fft_free(s->fwd512);
    free(s);
}

float sm_nlp(struct sm_nlp *s, const float Sn[SM_M], float *pitch, float *prev_f0) {
    for (int i = SM_M - SM_N; i < SM_M; i++) {
        s->sq[i] = Sn[i] * Sn[i];
    }

    for (int i = SM_M - SM_N; i < SM_M; i++) {
        float y = s->sq[i] - s->mem_x;
        y += 0.95 * s->mem_y;
        s->mem_x = s->sq[i];
        s->mem_y = y;
        s->sq[i] = y + 1.0;
    }

    for (int i = SM_M - SM_N; i < SM_M; i++) {
        for (int j = 0; j < 47; j++) {
            s->mem_fir[j] = s->mem_fir[j + 1];
        }
        s->mem_fir[47] = s->sq[i];
        s->sq[i] = 0.0;
        for (int j = 0; j < 48; j++) {
            s->sq[i] += s->mem_fir[j] * fir[j];
        }
    }

    sotto_cpx F[SM_NFFT];
    for (int i = 0; i < SM_NFFT; i++) {
        F[i].real = 0.0;
        F[i].imag = 0.0;
    }
    for (int i = 0; i < 64; i++) {
        F[i].real = s->sq[i * 5] * s->w[i];
    }
    sotto_fft_inplace(s->fwd512, F, SM_NFFT);
    for (int i = 0; i < SM_NFFT; i++) {
        F[i].real = F[i].real * F[i].real + F[i].imag * F[i].imag;
    }

    float gmax = 0.0;
    int gmax_bin = SM_NFFT * 5 / SM_P_MAX;
    for (int i = SM_NFFT * 5 / SM_P_MAX; i <= SM_NFFT * 5 / SM_P_MIN; i++) {
        if (F[i].real > gmax) {
            gmax = F[i].real;
            gmax_bin = i;
        }
    }

    int min_bin = SM_NFFT * 5 / SM_P_MAX;
    int cmax_bin = gmax_bin;
    int prev_bin = *prev_f0 * (SM_NFFT * 5) / SM_FS;
    for (int mult = 2; gmax_bin / mult >= min_bin; mult++) {
        int b = gmax_bin / mult;
        int bmin = 0.8 * b;
        int bmax = 1.2 * b;
        if (bmin < min_bin) {
            bmin = min_bin;
        }
        float thresh;
        if (prev_bin > bmin && prev_bin < bmax) {
            thresh = 0.3 * 0.5 * gmax;
        } else {
            thresh = 0.3 * gmax;
        }
        float lmax = 0;
        int lmax_bin = bmin;
        for (b = bmin; b <= bmax; b++) {
            if (F[b].real > lmax) {
                lmax = F[b].real;
                lmax_bin = b;
            }
        }
        if (lmax > thresh && lmax > F[lmax_bin - 1].real && lmax > F[lmax_bin + 1].real) {
            cmax_bin = lmax_bin;
        }
    }

    float f0 = (float)cmax_bin * SM_FS / (SM_NFFT * 5);
    for (int i = 0; i < SM_M - SM_N; i++) {
        s->sq[i] = s->sq[i + SM_N];
    }
    *pitch = (float)SM_FS / f0;
    *prev_f0 = f0;
    return f0;
}
