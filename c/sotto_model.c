/*
 * Sinusoidal speech analysis and synthesis model implementation.
 * Written from docs/sinusoidal-core.md.
 * SPDX-License-Identifier: MIT
 */

#include "sotto_model.h"

#include <math.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

void sm_rand_init(sm_rand *r) {
    r->next = 1;
}

int sm_rand_next(sm_rand *r) {
    r->next = r->next * 1103515245 + 12345;
    return (unsigned)(r->next / 65536) % 32768;
}

void sm_analysis_window(sotto_fft_cfg fwd512, float w[SM_M], float W[SM_NFFT]) {
    for (int i = 0; i < SM_M; i++) {
        w[i] = 0.0;
    }

    int start = SM_M / 2 - SM_NW / 2;
    int end = SM_M / 2 + SM_NW / 2;
    for (int i = start; i < end; i++) {
        int j = i - start;
        w[i] = 0.5 - 0.5 * cosf(SM_TWO_PI * j / (SM_NW - 1));
    }

    float m = 0.0;
    for (int i = start; i < end; i++) {
        m += w[i] * w[i];
    }
    m = 1.0 / sqrtf(m * SM_NFFT);
    for (int i = 0; i < SM_M; i++) {
        w[i] *= m;
    }

    sotto_cpx buf[SM_NFFT];
    sotto_cpx X[SM_NFFT];
    for (int i = 0; i < SM_NFFT; i++) {
        buf[i].real = 0.0;
        buf[i].imag = 0.0;
    }
    for (int k = 0; k < SM_NW / 2; k++) {
        buf[k].real = w[SM_M / 2 + k];
        buf[SM_NFFT - SM_NW / 2 + k].real = w[start + k];
    }

    sotto_fft(fwd512, buf, X);

    for (int i = 0; i < SM_NFFT / 2; i++) {
        W[i] = X[i + SM_NFFT / 2].real;
        W[i + SM_NFFT / 2] = X[i].real;
    }
}

void sm_dft_speech(sotto_fft_cfg fwd512, sotto_cpx Sw[SM_NFFT], const float Sn[SM_M], const float w[SM_M]) {
    for (int i = 0; i < SM_NFFT; i++) {
        Sw[i].real = 0.0;
        Sw[i].imag = 0.0;
    }

    int start = SM_M / 2 - SM_NW / 2;
    for (int k = 0; k < SM_NW / 2; k++) {
        Sw[k].real = Sn[SM_M / 2 + k] * w[SM_M / 2 + k];
        Sw[SM_NFFT - SM_NW / 2 + k].real = Sn[start + k] * w[start + k];
    }

    sotto_fft_inplace(fwd512, Sw, SM_NFFT);
}

static void pitch_search(sotto_model *m, const sotto_cpx Sw[SM_NFFT], float pmin, float pmax, float pstep) {
    m->L = SM_PI / m->Wo;
    float r = SM_TWO_PI / SM_NFFT;
    float one_on_r = 1.0 / r;
    float Wom = m->Wo;
    float Em = 0.0;

    for (float p = pmin; p <= pmax; p += pstep) {
        float E = 0.0;
        float Wo = SM_TWO_PI / p;
        float bf = Wo * one_on_r;
        float c = bf;
        for (int h = 1; h <= m->L; h++) {
            int b = (int)(c + 0.5);
            E += Sw[b].real * Sw[b].real + Sw[b].imag * Sw[b].imag;
            c += bf;
        }
        if (E > Em) {
            Em = E;
            Wom = Wo;
        }
    }

    m->Wo = Wom;
}

void sm_refine_pitch(sotto_model *m, const sotto_cpx Sw[SM_NFFT]) {
    float pmax = SM_TWO_PI / m->Wo + 5;
    float pmin = SM_TWO_PI / m->Wo - 5;
    pitch_search(m, Sw, pmin, pmax, 1.0);

    pmax = SM_TWO_PI / m->Wo + 1;
    pmin = SM_TWO_PI / m->Wo - 1;
    pitch_search(m, Sw, pmin, pmax, 0.25);

    if (m->Wo < SM_TWO_PI / SM_P_MAX) {
        m->Wo = SM_TWO_PI / SM_P_MAX;
    }
    if (m->Wo > SM_TWO_PI / SM_P_MIN) {
        m->Wo = SM_TWO_PI / SM_P_MIN;
    }

    m->L = floorf(SM_PI / m->Wo);
    if (m->Wo * m->L >= 0.95 * SM_PI) {
        m->L--;
    }
}

void sm_amplitudes(sotto_model *m, const sotto_cpx Sw[SM_NFFT]) {
    float r = SM_TWO_PI / SM_NFFT;
    float one_on_r = 1.0 / r;

    for (int h = 1; h <= m->L; h++) {
        int am = (int)((h - 0.5) * m->Wo * one_on_r + 0.5);
        int bm = (int)((h + 0.5) * m->Wo * one_on_r + 0.5);

        float den = 0.0;
        for (int i = am; i < bm; i++) {
            den += Sw[i].real * Sw[i].real + Sw[i].imag * Sw[i].imag;
        }
        m->A[h] = sqrtf(den);

        int b = (int)(h * m->Wo / r + 0.5);
        m->phi[h] = atan2f(Sw[b].imag, Sw[b].real);
    }
}

float sm_voicing(sotto_model *m, const sotto_cpx Sw[SM_NFFT], const float W[SM_NFFT]) {
    int l1k = m->L * 1000.0 / (SM_FS / 2);

    float sig = 1e-4;
    for (int h = 1; h <= l1k; h++) {
        sig += m->A[h] * m->A[h];
    }

    float Wo = m->Wo;
    float error = 1e-4;
    for (int h = 1; h <= l1k; h++) {
        sotto_cpx Am = {0.0, 0.0};
        float den = 0.0;
        int al = ceilf((h - 0.5) * Wo * SM_NFFT / SM_TWO_PI);
        int bl = ceilf((h + 0.5) * Wo * SM_NFFT / SM_TWO_PI);
        int offset = SM_NFFT / 2 - h * Wo * SM_NFFT / SM_TWO_PI + 0.5;

        for (int i = al; i < bl; i++) {
            Am.real += Sw[i].real * W[offset + i];
            Am.imag += Sw[i].imag * W[offset + i];
            den += W[offset + i] * W[offset + i];
        }
        Am.real = Am.real / den;
        Am.imag = Am.imag / den;

        for (int i = al; i < bl; i++) {
            float er = Sw[i].real - Am.real * W[offset + i];
            float ei = Sw[i].imag - Am.imag * W[offset + i];
            error += er * er;
            error += ei * ei;
        }
    }

    float snr = 10.0 * log10f(sig / error);
    m->voiced = snr > SM_V_THRESH ? 1 : 0;

    int l2k = m->L * 2000.0 / (SM_FS / 2);
    int l4k = m->L * 4000.0 / (SM_FS / 2);
    float elow = 1e-4;
    float ehigh = 1e-4;
    for (int h = 1; h <= l2k; h++) {
        elow += m->A[h] * m->A[h];
    }
    for (int h = l2k; h <= l4k; h++) {
        ehigh += m->A[h] * m->A[h];
    }
    float eratio = 10.0 * log10f(elow / ehigh);

    if (m->voiced == 0 && eratio > 10.0) {
        m->voiced = 1;
    }
    if (m->voiced == 1) {
        if (eratio < -10.0) {
            m->voiced = 0;
        }
        float sixty = 60.0 * SM_TWO_PI / SM_FS;
        if (eratio < -4.0 && m->Wo <= sixty) {
            m->voiced = 0;
        }
    }

    return snr;
}

void sm_synthesis_window(float Pn[2 * SM_N]) {
    float win;
    int i;

    for (i = 0; i < SM_N / 2 - SM_TW; i++) {
        Pn[i] = 0.0;
    }
    win = 0.0;
    for (i = SM_N / 2 - SM_TW; i < SM_N / 2 + SM_TW; win += 1.0 / (2 * SM_TW), i++) {
        Pn[i] = win;
    }
    for (i = SM_N / 2 + SM_TW; i < 3 * SM_N / 2 - SM_TW; i++) {
        Pn[i] = 1.0;
    }
    win = 1.0;
    for (i = 3 * SM_N / 2 - SM_TW; i < 3 * SM_N / 2 + SM_TW; win -= 1.0 / (2 * SM_TW), i++) {
        Pn[i] = win;
    }
    for (i = 3 * SM_N / 2 + SM_TW; i < 2 * SM_N; i++) {
        Pn[i] = 0.0;
    }
}

void sm_min_phase(sotto_fft_cfg fwd128, sotto_fft_cfg inv128, sotto_cpx H[SOTTO_MAX_AMP + 1], const sotto_model *m) {
    float AmdB[SOTTO_MAX_AMP + 1];
    float fk[SOTTO_MAX_AMP + 1];

    for (int h = 1; h <= m->L; h++) {
        AmdB[h] = 20.0 * log10f(m->A[h]);
        fk[h] = (float)h * m->Wo * (SM_FS / 2000.0) / M_PI;
    }

    float x[SM_PHASE_NFFT / 2 + 1];
    float G[SM_PHASE_NFFT / 2 + 1];
    int ns = SM_PHASE_NFFT / 2 + 1;

    for (int i = 0; i < ns; i++) {
        x[i] = (SM_FS / 1000.0) * (float)i / SM_PHASE_NFFT;
    }

    const float *xp = &fk[1];
    const float *yp = &AmdB[1];
    int np = m->L;
    int k = 0;
    for (int i = 0; i < ns; i++) {
        float xi = x[i];
        while (xp[k + 1] < xi && k < np - 3) {
            k++;
        }
        float x1 = xp[k];
        float y1 = yp[k];
        float x2 = xp[k + 1];
        float y2 = yp[k + 1];
        float x3 = xp[k + 2];
        float y3 = yp[k + 2];
        float a = ((y3 - y2) / (x3 - x2) - (y2 - y1) / (x2 - x1)) / (x3 - x1);
        float b = ((y3 - y2) / (x3 - x2) * (x2 - x1) + (y2 - y1) / (x2 - x1) * (x3 - x2)) / (x3 - x1);
        G[i] = a * (xi - x2) * (xi - x2) + b * (xi - x2) + y2;
    }

    sotto_cpx S[SM_PHASE_NFFT];
    sotto_cpx c[SM_PHASE_NFFT];
    sotto_cpx cf[SM_PHASE_NFFT];
    sotto_cpx C[SM_PHASE_NFFT];

    S[0].real = G[0];
    S[0].imag = 0.0;
    for (int i = 1; i <= SM_PHASE_NFFT / 2; i++) {
        S[i].real = G[i];
        S[i].imag = 0.0;
        S[SM_PHASE_NFFT - i].real = G[i];
        S[SM_PHASE_NFFT - i].imag = 0.0;
    }

    sotto_fft(inv128, S, c);
    for (int i = 0; i < SM_PHASE_NFFT; i++) {
        c[i].real /= (float)SM_PHASE_NFFT;
        c[i].imag /= (float)SM_PHASE_NFFT;
    }

    cf[0] = c[0];
    for (int i = 1; i < SM_PHASE_NFFT / 2; i++) {
        cf[i].real = c[i].real + c[SM_PHASE_NFFT - i].real;
        cf[i].imag = c[i].imag + c[SM_PHASE_NFFT - i].imag;
    }
    cf[SM_PHASE_NFFT / 2] = c[SM_PHASE_NFFT / 2];
    for (int i = SM_PHASE_NFFT / 2 + 1; i < SM_PHASE_NFFT; i++) {
        cf[i].real = 0.0;
        cf[i].imag = 0.0;
    }

    sotto_fft(fwd128, cf, C);

    float scale = 20.0 / logf(10.0);
    float phase[SM_PHASE_NFFT / 2 + 1];
    for (int i = 0; i < ns; i++) {
        phase[i] = C[i].imag / scale;
    }

    for (int h = 1; h <= m->L; h++) {
        int b = floorf(0.5 + h * m->Wo * SM_PHASE_NFFT / (2.0 * M_PI));
        H[h].real = cosf(phase[b]);
        H[h].imag = sinf(phase[b]);
    }
}

void sm_phase_synth(sotto_model *m, float *ex_phase, const sotto_cpx H[SOTTO_MAX_AMP + 1], sm_rand *rng) {
    ex_phase[0] += m->Wo * SM_N;
    ex_phase[0] -= SM_TWO_PI * floorf(ex_phase[0] / SM_TWO_PI + 0.5);

    for (int h = 1; h <= m->L; h++) {
        sotto_cpx ex;
        if (m->voiced && (m->voiced == 1 || h < m->voiced)) {
            ex.real = cosf(ex_phase[0] * h);
            ex.imag = sinf(ex_phase[0] * h);
        } else {
            float q = SM_TWO_PI * (float)sm_rand_next(rng) / 32767;
            ex.real = cosf(q);
            ex.imag = sinf(q);
        }

        sotto_cpx a;
        a.real = H[h].real * ex.real - H[h].imag * ex.imag;
        a.imag = H[h].imag * ex.real + H[h].real * ex.imag;
        m->phi[h] = atan2f(a.imag, a.real + 1e-12);
    }
}

void sm_postfilter(sotto_model *m, float *bg_est, sm_rand *rng) {
    float e = 1e-12;
    for (int h = 1; h <= m->L; h++) {
        e += m->A[h] * m->A[h];
    }
    e = 10.0 * log10f(e / m->L);

    if (e < 40.0 && !m->voiced) {
        *bg_est = *bg_est * (1.0 - 0.1) + e * 0.1;
    }

    float thresh = expf(2.302585092994046f * ((*bg_est + 6.0) / 20.0));

    if (m->voiced) {
        for (int h = 1; h <= m->L; h++) {
            if (m->A[h] < thresh) {
                m->phi[h] = (SM_TWO_PI / 32767) * (float)sm_rand_next(rng);
            }
        }
    }
}

void sm_synthesise(sotto_fftr_cfg inv512, float Sn_[2 * SM_N], const sotto_model *m, const float Pn[2 * SM_N]) {
    for (int i = 0; i < SM_N - 1; i++) {
        Sn_[i] = Sn_[i + SM_N];
    }
    Sn_[SM_N - 1] = 0.0;

    sotto_cpx Sw_[SM_NFFT / 2 + 1];
    for (int i = 0; i < SM_NFFT / 2 + 1; i++) {
        Sw_[i].real = 0.0;
        Sw_[i].imag = 0.0;
    }

    for (int h = 1; h <= m->L; h++) {
        int b = (int)(h * m->Wo * SM_NFFT / SM_TWO_PI + 0.5);
        if (b > SM_NFFT / 2 - 1) {
            b = SM_NFFT / 2 - 1;
        }
        Sw_[b].real = m->A[h] * cosf(m->phi[h]);
        Sw_[b].imag = m->A[h] * sinf(m->phi[h]);
    }

    float s[SM_NFFT];
    sotto_fftri(inv512, Sw_, s);

    for (int i = 0; i < SM_N - 1; i++) {
        Sn_[i] += s[SM_NFFT - SM_N + 1 + i] * Pn[i];
    }
    for (int i = SM_N - 1; i < 2 * SM_N; i++) {
        Sn_[i] = s[i - (SM_N - 1)] * Pn[i];
    }
}
