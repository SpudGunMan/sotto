# sotto's sinusoidal core

libsotto's float coder analyses and synthesises speech with a harmonic sinusoidal
model: in each 10 ms step at 8 kHz, a fundamental Wo (radians per sample), L
harmonics with amplitudes A[1..L] and phases phi[1..L], and a voicing flag. Until
2026-11-29 this core came from Codec 2 (LGPL-2.1, `codec/codec2/`); it is now sotto's
own MIT code in `c/sotto_model.c` and `c/sotto_nlp.c`, written from this description
of the method, with the FFT from kiss_fft (BSD-3, Mark Borgerding) in `c/kissfft/`.
Codec 2 stays in `codec/` for the research tools and comparisons, and libsotto no
longer links it.

This page is the specification those files were written from. The method is
McAulay and Quatieri's sinusoidal model as used by Rowe's harmonic coders (D. Rowe,
"Techniques for harmonic sinusoidal coding", PhD thesis, 1997, chapters 3 and 4),
with sotto's choices of sizes and constants. Everything here runs at 8 kHz; the
16 kHz hiss band (`sotto_hiss.c`) uses only the FFT.

All arithmetic is in `float` unless a step says otherwise, and sums run in
increasing index order, so a build with `-ffp-contract=off` gives the same bits on
every platform. The formulas are written as C expressions: `Wo`, `A`, `phi`, sums and
named variables are `float`, the constants named in the table and written with a
decimal point are `double`, and C's usual promotions apply.

## Types and constants

The signatures below leave out the FFT configurations: in `c/sotto_model.h` and
`c/sotto_nlp.h`, which hold the exact declarations, a function that runs an FFT takes
its configuration (or the forward and inverse pair) first, and the pitch estimator's
state is `struct sm_nlp`.

```c
typedef struct { float real, imag; } sotto_cpx;

#define SOTTO_MAX_AMP 160              /* harmonics a model can hold, A[0] unused */
typedef struct {
  float Wo;                            /* fundamental, radians per sample */
  int L;                               /* number of harmonics */
  float A[SOTTO_MAX_AMP + 1];          /* amplitudes, A[1..L] */
  float phi[SOTTO_MAX_AMP + 1];        /* phases, phi[1..L] */
  int voiced;                          /* 0 unvoiced, 1 voiced, >= 2 voiced below harmonic `voiced` */
} sotto_model;
```

| Name | Value | Meaning |
|---|---|---|
| `SM_PI` | `3.141592654` (a double literal) | pi as the model uses it |
| `SM_TWO_PI` | `6.283185307` (a double literal) | 2 pi as the model uses it |
| `SM_FS` | 8000 | sample rate |
| `SM_N` | 80 | samples per 10 ms step |
| `SM_M` | 320 | pitch analysis buffer, 40 ms |
| `SM_NW` | 279 | analysis window length |
| `SM_NFFT` | 512 | encoder and decoder FFT size |
| `SM_TW` | 40 | half the synthesis window's ramp, 5 ms |
| `SM_P_MIN` | 20 | shortest pitch period, samples (2.5 ms) |
| `SM_P_MAX` | 160 | longest pitch period, samples (20 ms) |
| `SM_V_THRESH` | 6.0 | voicing SNR threshold, dB |
| `SM_PHASE_NFFT` | 128 | FFT size for the minimum-phase step |

## FFT (`c/kissfft/`, `c/sotto_fft.h`)

kiss_fft and kiss_fftr, unchanged from Mark Borgerding's BSD-3 release with their
notice, `kiss_fft_scalar` float. `sotto_fft.h` names the configurations and the calls
libsotto makes: a complex FFT of `n` points, forward or inverse (`inverse` = 1), and
a real FFT and its inverse. Neither direction scales: an inverse of a forward gives
`n` times the input.

## Analysis (`c/sotto_model.c`)

### Analysis window

`sm_analysis_window(float w[SM_M], float W[SM_NFFT])`, with the forward 512-point
complex FFT.

- `w` is zero except `SM_NW - 1` = 278 samples centred on sample `SM_M / 2` = 160:
  indices `i` from `160 - 139 = 21` to `160 + 139 - 1 = 298`. With `j = i - 21`
  counting from 0, `w[i] = 0.5 - 0.5 * cosf(SM_TWO_PI * j / (SM_NW - 1))`, a Hann
  window. (The last point of the 279-point Hann, j = 278, is left out.)
- Normalise: `m` = the float sum of `w[i] * w[i]` over the 278 points in index
  order, then `m = 1.0 / sqrtf(m * SM_NFFT)` and every `w[i] *= m`.
- `W` is the window's spectrum, centred: put the window in a 512-point complex
  buffer with the analysis centre at index 0 (buffer `[k] = w[160 + k]` for k = 0 to
  138, and buffer `[512 - 139 + k] = w[21 + k]` for k = 0 to 138, the rest 0, imag
  all 0), take the forward FFT, and keep the real parts rotated by half:
  `W[i] = X[i + 256].real` and `W[i + 256] = X[i].real` for i = 0 to 255. So `W[256]`
  is the window's DC term, and `W[256 + d]` its response `d` bins off a harmonic.

### Speech spectrum

`sm_dft_speech(sotto_cpx Sw[SM_NFFT], const float Sn[SM_M], const float w[SM_M])`:
zero `Sw`, then `Sw[k].real = Sn[160 + k] * w[160 + k]` for k = 0 to 138 and
`Sw[512 - 139 + k].real = Sn[21 + k] * w[21 + k]` for k = 0 to 138, and a forward
512-point complex FFT in place. Centring the window on time 0 makes the phases those
of the frame's centre.

### Harmonic-sum pitch refinement

`sm_refine_pitch(sotto_model *m, const sotto_cpx Sw[SM_NFFT])`. On entry `m->Wo`
holds the NLP estimate.

A search `search(pmin, pmax, pstep)` over pitch periods:
- `L = (int)(SM_PI / m->Wo)` from the Wo on entry to this search (truncated toward 0),
  kept for every candidate in the search.
- `r = SM_TWO_PI / SM_NFFT` and `one_on_r = 1.0 / r`, both float.
- For `p = pmin`, then `p += pstep` while `p <= pmax` (p is a float, accumulated):
  `Wo = SM_TWO_PI / p`; `bf = Wo * one_on_r`; a running `c = bf`; for harmonics
  1 to L: bin `b = (int)(c + 0.5)`, `E += |Sw[b]|^2` (real squared plus imag squared,
  float), then `c += bf`. Start `E` at 0 for each p.
- Keep the Wo whose E is the largest, the first one on ties (a strictly greater E
  replaces it), starting from the Wo on entry with a best E of 0.
- Set `m->Wo` to it.

Run the search with the float variables `pmax = SM_TWO_PI / m->Wo + 5`,
`pmin = SM_TWO_PI / m->Wo - 5` (each worked out in double, then stored) and
`pstep = 1.0`; then again from its result with `+ 1`, `- 1` and `0.25`. Then
`if (m->Wo < SM_TWO_PI / SM_P_MAX) m->Wo = SM_TWO_PI / SM_P_MAX;` and
`if (m->Wo > SM_TWO_PI / SM_P_MIN) m->Wo = SM_TWO_PI / SM_P_MIN;` (compared in
double), `m->L = floorf(SM_PI / m->Wo)`, and if `m->Wo * m->L >= 0.95 * SM_PI` take
one off L.

### Amplitudes

`sm_amplitudes(sotto_model *m, const sotto_cpx Sw[SM_NFFT])`, with `r` and
`one_on_r` as above. For each harmonic h = 1 to L:
- `am = (int)((h - 0.5) * m->Wo * one_on_r + 0.5)` and
  `bm = (int)((h + 0.5) * m->Wo * one_on_r + 0.5)`;
- `A[h] = sqrtf(sum over am <= i < bm of |Sw[i]|^2)`;
- `phi[h] = atan2f(Sw[b].imag, Sw[b].real)` at `b = (int)(h * m->Wo / r + 0.5)`.

### Voicing

`float sm_voicing(sotto_model *m, const sotto_cpx Sw[SM_NFFT], const float W[SM_NFFT])`
sets `m->voiced` and returns the SNR in dB. It fits each low harmonic as a perfectly
voiced one (the window's spectrum scaled by one complex amplitude) and compares.

- `l1k = (int)(m->L * 1000.0 / (SM_FS / 2))` (double arithmetic, truncated).
- `sig = 1e-4 + sum of A[h]^2` for h = 1 to l1k.
- `error = 1e-4`. For each harmonic h = 1 to l1k:
  - `al = ceilf((h - 0.5) * Wo * SM_NFFT / SM_TWO_PI)`,
    `bl = ceilf((h + 0.5) * Wo * SM_NFFT / SM_TWO_PI)` (the products in double, the
    ceiling in float);
  - `offset = (int)(SM_NFFT / 2 - h * Wo * SM_NFFT / SM_TWO_PI + 0.5)`, so that
    `W[offset + i]` is the window's response at bin i for a harmonic exactly at
    `h Wo`;
  - `Am = sum of Sw[i] * W[offset + i]` and `den = sum of W[offset + i]^2` over
    `al <= i < bl`, then `Am /= den` (both parts);
  - `error += |Sw[i] - Am * W[offset + i]|^2` over the same bins (real and imag
    squared, added to error one after the other).
- `sig`, `error`, `den`, `Am` and the residual are float variables.
- `snr = 10.0 * log10f(sig / error)`, a float; voiced when `snr > SM_V_THRESH`.
- Then the low/high energy check: `l2k = (int)(L * 2000.0 / 4000)`,
  `l4k = (int)(L * 4000.0 / 4000)`; `elow = 1e-4 + sum of A[h]^2` for h = 1 to l2k;
  `ehigh = 1e-4 + sum of A[h]^2` for h = l2k to l4k (l2k is counted in both);
  `eratio = 10.0 * log10f(elow / ehigh)` (elow, ehigh and eratio float). An
  unvoiced frame with eratio > 10.0 becomes voiced. A voiced frame with
  eratio < -10.0 becomes unvoiced, and so does one with eratio < -4.0 and
  `Wo <= sixty`, where the float `sixty = 60.0 * SM_TWO_PI / SM_FS` (a 60 Hz or
  lower pitch on noise).

## Pitch estimate (`c/sotto_nlp.c`)

The non-linear pitch estimator (Rowe 1997, chapter 4): square the speech, which
puts a strong component at F0 even when the fundamental itself is weak, take out
DC, low-pass, decimate, and pick the spectrum's peak, then check sub-multiples.

State (`sm_nlp_create`, `sm_nlp_destroy`): `sq[320]` (all 0), the notch's `mem_x`
and `mem_y` (0), the FIR's 48 past inputs (0), a 64-point window
`w[i] = 0.5 - 0.5 * cosf(2 * SM_PI * i / (64 - 1))`, i = 0 to 63, and a 512-point
forward complex FFT.

`float sm_nlp(state, const float Sn[SM_M], float *pitch, float *prev_f0)`, run once
per 10 ms step, after the newest 80 samples were shifted into the end of `Sn`:

1. For i = 240 to 319: `sq[i] = Sn[i] * Sn[i]`.
2. DC notch, for i = 240 to 319 in order: `y = sq[i] - mem_x; y += 0.95 * mem_y;
   mem_x = sq[i]; mem_y = y; sq[i] = y + 1.0`.
3. Low-pass, for i = 240 to 319 in order: shift the 48 past inputs down by one, put
   `sq[i]` last, and `sq[i]` = the float sum over j = 0 to 47 of `past[j] * fir[j]`,
   accumulated from 0.0 in order, with `fir` a `const float` array, the 600 Hz
   low-pass below (symmetric, 48 taps):

   ```
   -1.0818124e-03, -1.1008344e-03, -9.2768838e-04, -4.2289438e-04,
    5.5034190e-04,  2.0029849e-03,  3.7058509e-03,  5.1449415e-03,
    5.5924666e-03,  4.3036754e-03,  8.0284511e-04, -4.8204610e-03,
   -1.1705810e-02, -1.8199275e-02, -2.2065282e-02, -2.0920610e-02,
   -1.2808831e-02,  3.2204775e-03,  2.6683811e-02,  5.5520624e-02,
    8.6305944e-02,  1.1480192e-01,  1.3674206e-01,  1.4867556e-01,
   ```
   and the same 24 in reverse. (sotto's fixed-point core carries the same taps in Q15,
   `fx_nlp_fir`.)
4. Decimate by 5 and window: a 512-point complex buffer, zero, with
   `buf[i].real = sq[5 i] * w[i]` for i = 0 to 63. Forward FFT, then
   `F[i] = re^2 + im^2` for every bin.
5. Global peak: `gmax = 0`, `gmax_bin = 512 * 5 / 160 = 16`; for bins
   16 to `512 * 5 / 20 = 128` inclusive, a strictly larger F[i] becomes gmax and
   gmax_bin.
6. Sub-multiples: `min_bin = 16`, `best = gmax_bin`,
   `prev_bin = (int)(*prev_f0 * (512 * 5) / 8000)`. For mult = 2, 3, ... while
   `gmax_bin / mult >= min_bin` (integer division):
   `b = gmax_bin / mult`; `bmin = (int)(0.8 * b)`, `bmax = (int)(1.2 * b)`, `bmin`
   raised to min_bin; the float threshold is `0.3 * 0.5 * gmax` when
   `bmin < prev_bin < bmax` and `0.3 * gmax` otherwise (gmax and lmax are float); the largest F over
   `bmin <= i <= bmax` (strictly larger replaces, starting from 0 at bmin) is lmax at
   lmax_bin; when `lmax > threshold` and lmax is larger than both its neighbours
   F[lmax_bin - 1] and F[lmax_bin + 1], `best = lmax_bin`. Later multiples override
   earlier ones.
7. `f0 = (float)best * 8000 / (512 * 5)`; shift `sq` down by 80 (sq[i] = sq[i + 80]
   for i = 0 to 239); `*pitch = 8000.0f / f0`; `*prev_f0 = f0`; return f0.

## Synthesis (`c/sotto_model.c`)

### Synthesis window

`sm_synthesis_window(float Pn[2 * SM_N])`: a trapezoid over 160 samples. Zero for
i < 40 - 40 = 0 (none), then rising: for i = 0 to 79, `Pn[i] = win` with `win`
starting at 0.0 and `win += 1.0 / (2 * SM_TW)` after each sample (accumulated in
float); flat at 1.0 for i from 80 to `3 * 80 / 2 - 40 = 80` (none at these sizes);
then falling: for i = 80 to 159, `Pn[i] = win` with `win` starting at 1.0 and
`win -= 1.0 / (2 * SM_TW)` after each; zero beyond. In general, with N and TW:
0 up to N/2 - TW, a rise of 2 TW samples, 1 up to 3N/2 - TW, a fall of 2 TW, 0 up
to 2N.

### Phases from magnitudes

`sm_min_phase(sotto_cpx H[SOTTO_MAX_AMP + 1], const sotto_model *m)`, with the
128-point complex FFTs forward and inverse. It gives each harmonic the phase of a
minimum-phase filter with the model's magnitude response.

1. `AmdB[h] = 20.0 * log10f(A[h])` and `fk[h] = (float)h * Wo * (8000 / 2000.0) / M_PI`
   (the harmonic's frequency in kHz; `M_PI` is `<math.h>`'s double) for h = 1 to L. Every A[h] is above 0.
2. Sample the dB response at the 65 bins of a 128-point FFT,
   `x[i] = (8000 / 1000.0) * (float)i / 128` kHz, by parabolic interpolation through
   the (fk, AmdB) points (needs L >= 3): for each x in increasing order, move a start
   index k (from 0, never back) forward while `fk[k + 1] < x` and `k < L - 3`
   (indices here count the harmonics from 0); with the three points
   (x1, y1), (x2, y2), (x3, y3) from k, `a = ((y3 - y2)/(x3 - x2) - (y2 - y1)/(x2 - x1))
   / (x3 - x1)`, `b = ((y3 - y2)/(x3 - x2) * (x2 - x1) + (y2 - y1)/(x2 - x1) * (x3 - x2))
   / (x3 - x1)`, and `G = a (x - x2)^2 + b (x - x2) + y2`. Outside the harmonics it
   extrapolates the end parabola.
3. Minimum phase from the real cepstrum: a 128-point complex buffer with
   `S[0] = G[0]`, and `S[i] = S[128 - i] = G[i]` for i = 1 to 64 (imag 0); inverse FFT
   and divide every element (both parts) by `(float)128`, giving the cepstrum c; fold
   it: `cf[0] = c[0]`, `cf[i] = c[i] + c[128 - i]` for i = 1 to 63, `cf[64] = c[64]`,
   the rest 0; forward FFT to C; with the float `scale = 20.0 / logf(10.0)`,
   `phase[i] = C[i].imag / scale` for i = 0 to 64 (the scale turns dB into nepers).
   AmdB, fk, the sample frequencies, G, phase and the parabola's variables are all
   float.
4. `H[h] = (cosf(phase[b]), sinf(phase[b]))` at `b = (int)floorf(0.5 + h * Wo * 128
   / (2.0 * M_PI))` for h = 1 to L.

### Excitation phases

`sm_phase_synth(sotto_model *m, float *ex_phase, const sotto_cpx H[], sm_rand *rng)`:

- Advance the fundamental's phase track: `ex_phase += Wo * SM_N`, then
  `ex_phase -= SM_TWO_PI * floorf(ex_phase / SM_TWO_PI + 0.5)`.
- For h = 1 to L: the excitation is `(cosf(ex_phase * h), sinf(ex_phase * h))` when
  the harmonic is voiced (m->voiced is 1, or m->voiced >= 2 and h < m->voiced),
  else `(cosf(q), sinf(q))` with `q = SM_TWO_PI * (float)rand() / 32767` from the
  decoder's generator. Multiply by H[h] (complex), and `phi[h] =
  atan2f(imag, real + 1e-12)`.

### Background postfilter

`sm_postfilter(sotto_model *m, float *bg_est, sm_rand *rng)`: it keeps a background
level from quiet unvoiced frames and randomises the phase of voiced harmonics that
sit within 6 dB of it, so noise between formants is not synthesised as buzz.

- `e = 1e-12 + sum of A[h]^2` (float, h = 1 to L), `e = 10.0 * log10f(e / L)`.
- When `e < 40.0` and the frame is unvoiced: `*bg_est = *bg_est * (1.0 - 0.1) +
  e * 0.1`.
- `thresh = expf(2.302585092994046f * ((*bg_est + 6.0) / 20.0))`, a float (ten to
  the power, the same on every C library).
- In a voiced frame, every harmonic with `A[h] < thresh` gets
  `phi[h] = (SM_TWO_PI / 32767) * (float)rand()`.

### The generator

`sm_rand`: a 64-bit unsigned `next` (`uint64_t`), starting at 1 in each decoder;
`next = next * 1103515245 + 12345`, and the value is `(unsigned)(next / 65536) % 32768`.
(The C standard's sample rand() with the state of a 64-bit `unsigned long`, kept at 64
bits on wasm32 and Windows too, where `long` is 32 bits, so every platform makes the
same phases. Each decoder has its own, so two decoders in one process don't disturb
each other.)

### Sine synthesis and overlap-add

`sm_synthesise(float Sn_[2 * SM_N], const sotto_model *m, const float Pn[2 * SM_N])`,
with the inverse 512-point real FFT, `shift` always on:

1. Shift the output memory: `Sn_[i] = Sn_[i + 80]` for i = 0 to 78, and `Sn_[79] = 0`.
2. A 257-bin spectrum, zero; for h = 1 to L, at `b = (int)(h * Wo * SM_NFFT /
   SM_TWO_PI + 0.5)`, held to at most 255: `(A[h] cosf(phi[h]), A[h] sinf(phi[h]))`
   (a later harmonic at the same bin replaces it).
3. Inverse real FFT to 512 samples `s` (unscaled).
4. Overlap-add: `Sn_[i] += s[512 - 80 + 1 + i] * Pn[i]` for i = 0 to 78, then
   `Sn_[i] = s[i - 79] * Pn[i]` for i = 79 to 159.

`Sn_[0..79]` is the step's output.
