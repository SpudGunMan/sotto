# Nascosto: Analog-Compatible SSB Phoneme-Boosted Voice Mode

*Nascosto* (Italian: "hidden") lives in `sotto/nascosto/` and pairs with Sotto's existing harmonic
phase watermark (`docs/watermark.html`) and SottoTTS neural voices (`c/tts/stts_net.h`,
`tts/stts_ref.py`).

## 1. Concept & Design Goals

Nascosto piggybacks a low-bitrate, erasure-tolerant phoneme stream inside the odd harmonics
(500–2600 Hz) of real analog SSB voice using second-difference phase modulation, then fuses the
decoded phonemes with noise-robust analog cues (pitch $f_0$, voicing, energy, and 20-band
SNR-weighted spectral hints) at the receiver to reconstruct intelligible speech well below the
analog SSB readability floor—while remaining 100% copyable on any legacy analog SSB receiver.

| Goal | Target |
|---|---|
| **Analog backward compatibility** | Legacy SSB receivers hear natural voice: $\Delta\text{STOI} \le 0.015$, $\Delta\text{PESQ} \le 0.25$, $\Delta\text{WER} \le +0.5\%$, $\Delta\text{PAPR} \le 0.5\text{ dB}$ at clean SNR. |
| **Low-SNR "rocket boost"** | $\le 15\%$ WER and $\text{STOI} \ge 0.70$ at **3–6 dB lower SNR** (in 2.4 kHz BW) than unmodified analog SSB. |
| **Graceful degradation** | Smooth SNR-driven blend: denoised analog SSB (high SNR) -> phoneme-guided spectral/harmonic enhancement (mid SNR) -> hybrid SottoTTS/Sotto synthesis steered by $f_0$ + energy + `rk[20]` spectral hints (low SNR). |
| **Real HF SSB resilience** | Receiver tuning error $\Delta f \in [-80, +80]\text{ Hz}$, SSB crystal/DSP filter group delay, unvoiced consonant erasures, and Watterson HF multipath fading. |
| **TX phoneme model roadmap** | Phase 1: existing lightweight streaming/CTC phoneme model on desktop PC behind the frozen `C1` contract. Phase 2: swap in a custom-trained tiny integer model (same interface) for embedded TX. |
| **Target hardware roadmap** | **Primary:** Desktop PC (Python reference -> real-time C99 CLI / audio interface). **First embedded endpoint:** **ESP32** (ESP32-S3 / Xtensa LX7 with SIMD + PSRAM; `stts_net` already runs integer-only in 5.7 KB RAM + 8–17 KB weights). |

---

## 2. Signal Architecture & Physical Invariants

```mermaid
flowchart LR
  subgraph TX["Transmitter (Analog-Compatible SSB)"]
    MIC["Mic Audio (16 kHz / 8 kHz)"] --> PH["C1: Phoneme Frontend + Token Codec"]
    MIC --> WMTX["C3: Pitch-Sync Harmonic Phase Embedder"]
    PH -->|"~38-55 bps tokens"| FEC["C2: Streaming Erasure FEC + Whitener"]
    FEC -->|"4 bits / 32 ms voiced slot"| WMTX
    WMTX -->|"Marked Audio (300-2700 Hz)"| SSB["Standard Analog SSB TX"]
  end

  SSB --> CH["C4: HF SSB Channel Sim (AWGN, CFO, Filter, Fading)"]

  subgraph RX["Receiver ('Rocket Boost')"]
    CH -->|"Noisy SSB Audio"| WMRX["C5: Joint (f0, df) + Phase Demod + Cue Extractor"]
    WMRX -->|"Soft LLRs + erasures"| DEC["C2: Soft Viterbi + Phonotactic Decoder"]
    DEC -->|"SottoTTS 64-sym PhonemeEvents"| SYN["C6: Hybrid SottoTTS Synth & Blender"]
    WMRX -->|"f0, voicing, en_db, rk[20] + band SNR"| SYN
    CH -->|"Raw noisy SSB"| SYN
    SYN --> SPK["Enhanced Audio Output"]
  end

  CH -.->|"Legacy analog RX"| LEG["Legacy SSB Speaker"]
  SPK --> EV["C7: Automated Speech Quality Suite"]
  LEG --> EV
```

### Physical Invariants
1. **Second-Difference Phase Invariance Under SSB $\Delta f$:**
   Each odd harmonic $k \in \{3, 5, \dots\}$ in $500\text{–}2600\text{ Hz}$ is measured against its
   even neighbors:
   $$D_k = \phi_k - \tfrac{1}{2}(\phi_{k-1} + \phi_{k+1})$$
   Under SSB tuning error $\Delta f$, partial $k$ lands at $k f_0 + \Delta f$. Because
   $\tfrac{1}{2}[(k-1)f_0 + \Delta f + (k+1)f_0 + \Delta f] = k f_0 + \Delta f$, once C5 locks its
   harmonic mixer to $k f_0 + \Delta f$, **$D_k$ cancels carrier phase $\theta_0$, carrier offset
   $\Delta f$, and linear filter group delay $\tau\omega$ identically.** Quadratic filter phase
   curvature ("phase bend") is estimated blindly across the passband, matching `watermark.html`.
2. **Direct Vocabulary & Parameter Alignment with SottoTTS:**
   - **Phoneme IDs:** Directly uses `tts.stts_ref.SYMBOLS` (the frozen 64-symbol IPA table `0..63`
     used by `c/tts/stts_net.c` and `c/tts/voices/{micro,sweet}.stts`). Zero translation layer.
   - **Spectral Hints:** C5 extracts **20 log-envelope bands (`rk[20]`)** on the exact same
     frequency scale as `stts_net`'s `dframe_t.rk[20]`, plus per-band reliability `bark_snr[20]`,
     enabling direct per-band SNR-weighted fusion inside C6 before Sotto's sinusoidal + hiss
     synthesizer.
3. **Bitrate & Erasure Budget:**
   - Voiced vowels occupy ~45–60% of speech -> at 4 bits / 32 ms voiced slot (Mode A), raw capacity
     is ~55–75 bps average (Mode B fallback: 2 bits / 32 ms in 900–2000 Hz, ~30–40 bps).
   - Conversational English runs 10–14 phonemes/sec -> entropy/bigram-coded SottoTTS phone tokens
     + coarse durations fit in ~38–52 bps net payload, carried across voiced slots while unvoiced
     slots (`llr == 0`) are treated as erasures (~300–450 ms RX lookahead).

---

## 3. Frozen Inter-Component Contracts (`nascosto/contracts/`)

All 7 components communicate **strictly** through the frozen schemas in
`nascosto/contracts/schemas.py` and `nascosto/contracts/nascosto_contracts.h`:

- `SAMPLE_RATE_HZ = 16000`, `FRAME_HOP_MS = 10` (`160` samples), `WM_SLOT_MS = 32` (`512` samples).
- `PhonemeEvent(ph_id: 0..63, start_ms, dur_ms, conf_q8)` — `ph_id` indexes `tts.stts_ref.SYMBOLS`.
- `WmSlotTx(slot_idx, voiced, n_bits, bits[n_bits])` and
  `WmSlotRx(slot_idx, voiced_prob_q8, n_bits, llr[n_bits], f0_hz, df_hz, snr_db)` (`llr == 0`: erasure),
  with `n_bits` 0, 2 (Mode B), 4 (Mode A) or, since contract version 2, 48 (Mode H).
- Since contract version 3, `HissSlotTx(slot_idx, bits[120])` and `HissSlotRx(slot_idx, llr[120], df_hz, snr_db)`: the
  hiss, beside a slot's `WmSlotTx` and `WmSlotRx` and not in place of them.
- `AnalogCue(frame_idx, f0_hz, df_hz, voiced_prob, energy_db, snr_db, rk_db[20], rk_snr_db[20])`.
- `ChannelConfig(snr_db, cfo_hz, filter_preset, fading_profile, agc_clip_db, seed)`.

---

## 4. Discrete Components & Automated Unit Gates

| ID | Directory | Responsibility | Automated Unit Gate |
|---|---|---|---|
| **C1** | `nascosto/c1_phoneme/` | Oracle forced-aligner + lightweight pretrained streaming CTC phoneme recognizer (`PCM -> PhonemeEvent[]`), plus compact token bitpacker (`PhonemeEvent[] <-> bytes`). Designed for later custom tiny model swap-in. | 0% codec symbol loss, $\le 15\text{ ms}$ timing quantization error, streaming PER $\le 12\%$ on clean corpus, bitrate $\le 50\text{ bps}$. |
| **C2** | `nascosto/c2_fec/` | Erasure-tolerant streaming `K=7` rate-1/2 convolutional code + PN whitening + sync/CRC framing + soft Viterbi + optional phonotactic bigram reranker (Mode A 4-bit & Mode B 2-bit). | Synthetic 50% bursty erasures + 5% edge mismatch: BLER $< 5\%$ at $E_b/N_0 \le 4.5\text{ dB}$; unmarked FAR $< 10^{-4}$. |
| **C3** | `nascosto/c3_wm_tx/` | Real-time pitch-sync harmonic phase embedder on live mic audio (odd harmonics 500–2600 Hz, max $\pm 90^\circ$ rotation, smooth slot crossfade, unchanged even harmonics/unvoiced bands). | Clean marked vs. original: $\Delta\text{STOI} \le 0.015$, $\Delta\text{PESQ} \le 0.25$, $\Delta\text{WER} \le +0.5\%$, $\Delta\text{PAPR} \le 0.5\text{ dB}$; clean loopback raw BER $\le 2\%$. |
| **C4** | `nascosto/c4_channel/` | Seeded HF SSB channel simulator: 300–2700 Hz crystal/DSP roofing filters with group delay, exact Hilbert CFO $\Delta f$, calibrated 2.4 kHz AWGN, ITU-R F.1487 Watterson fading, optional RX AGC/clipping. | SNR within $\pm 0.2\text{ dB}$, CFO within $\pm 0.1\text{ Hz}$, 100% deterministic per seed. |
| **C5** | `nascosto/c5_wm_rx/` | Blind joint $(f_0, \Delta f)$ inharmonic comb tracker, shifted 30 Hz LPF harmonic mixer, blind filter phase-bend estimator, soft-LLR extractor, and 10 ms `AnalogCue` (`f0`, `en_db`, `rk_db[20]`, `rk_snr_db[20]`) extractor. | At $0\text{ dB}$ SNR & $\Delta f \in [-80, +80]\text{ Hz}$: $|\hat{\Delta f}-\Delta f| \le 1.5\text{ Hz}$, pitch GPE $\le 10\%$, raw BER $\le 12\%$ at $+3\text{ dB}$ / $\le 20\%$ at $0\text{ dB}$. |
| **C6** | `nascosto/c6_synth/` | Hybrid reconstructor driving `stts_net` / `stts_ref` + Sotto sinusoidal/hiss synth with recovered $f_0$, timing, and SNR-weighted `rk[20]` fusion, plus smooth SNR cross-fader to denoised analog SSB on high SNR / CRC drop. | Oracle phonemes + C5 cues at $0\text{ dB}$ & $-3\text{ dB}$: WER $\le 10\%$, STOI above raw SSB, click-free transitions, monotonic SNR curve. $\text{STOI} \ge 0.78$ is a long-term target (see note below). |
| **C7** | `nascosto/c7_eval/` | Automated benchmark runner over `data/corpus_manifest.json` (8 LibriSpeech voices): STOI/ESTOI, PESQ, Whisper WER/PER, raw BER/BLER, CFO/GPE, net SNR gain (dB) vs. raw SSB, JSON + HTML listening page. | Deterministic report generation + regression assertions against M1–M4 gates. |


**Note on C6's STOI target (Jeff, 2026-12-29).** C6 is judged on WER plus a STOI gain over raw SSB;
$\text{STOI} \ge 0.78$ stays a long-term target. The limit is the underlying vocoder, not the
phonemes: sotto's parametric sinusoidal synthesiser scores STOI 0.85 resynthesising *clean* speech
from clean parameters, and 0.77 with clean oracle cues at 0 dB, while C6 reaches about 0.63 with
noisy cues. A neural vocoder in place of (or after) the sinusoidal synthesiser may lead to better
results. Measurements: `nascosto/c6_synth/README.md`. It did: with `nascosto/c6_neural/`, STOI is 0.77 at 0 dB.

---

## 5. Automated Milestone Gates (M0–M5)

| Milestone | Scope | Automated Pass Criteria |
|---|---|---|
| **M0: Contracts** | `contracts/`, `data/corpus_manifest.json`, `tests/test_contracts.py` | Schema round-trips, `stts_ref.SYMBOLS` parity, stub pipeline smoke test pass. |
| **M1: Analog Transparency** | C3 + C7 (clean) | $\Delta\text{STOI} \le 0.015$, $\Delta\text{PESQ} \le 0.25$, $\Delta\text{WER} \le +0.5\%$, $\Delta\text{PAPR} \le 0.5\text{ dB}$. |
| **M2: Blind SSB Watermark Link** | C2 + C3 + C4 + C5 (oracle phonemes) | At $0\text{ dB}$ SNR, $\Delta f = \pm 50\text{ Hz}$, crystal filter: $|\hat{\Delta f}-\Delta f| \le 1.5\text{ Hz}$, post-FEC BLER $\le 10\%$, FAR $< 10^{-4}$. |
| **M3: Hybrid Reconstruction** | C4 + C5 + C6 + C7 (oracle phonemes) | Boosted speech beats raw SSB by **$\ge 4\text{ dB}$** at 15% WER and achieves $\text{STOI} \ge 0.72$ at $0\text{ dB}$. |
| **M4: Full Closed-Loop** | C1..C7 (real speech, no oracle) | **$\ge 3\text{ dB}$ net SNR gain** over raw SSB on AWGN + CFO + crystal filter; Watterson Good fading $\le 20\%$ WER at $+3\text{ dB}$. |
| **M5: C99 Desktop + ESP32 Path** | C99 core (`c/`) + PC audio CLI + ESP32-S3 benchmark | Bit-exact parity with Python reference; real-time on desktop PC; RX (`C5+C2+C6`) + TX phase embedder (`C3`) profiled within ESP32-S3 RAM/CPU budget (reusing integer `stts_net` + `FX_FAST_SYNTH`). |

---

## 6. Multi-Agent Parallel Execution Plan

```mermaid
flowchart TD
  W0["Wave 0 (Done): Frozen contracts/, corpus manifest, SPEC.md, smoke tests"]
  W0 --> A1["Agent 1: c1_phoneme/ + tests/test_c1_phoneme.py"]
  W0 --> A2["Agent 2: c2_fec/ + tests/test_c2_fec.py"]
  W0 --> A3["Agent 3: c3_wm_tx/ + c5_wm_rx/ + tests/test_c3_c5_modem.py"]
  W0 --> A4["Agent 4: c4_channel/ + c7_eval/ + tests/test_c4_c7_eval.py"]
  W0 --> A5["Agent 5: c6_synth/ + tests/test_c6_synth.py"]
  A1 --> W2["Wave 2: pipeline/ + tests/test_e2e_gates.py (M1-M4 sweeps & tuning)"]
  A2 --> W2
  A3 --> W2
  A4 --> W2
  A5 --> W2
  W2 --> W3["Wave 3: c/ (C99 PC CLI + ESP32-S3 integer/SIMD port) + custom tiny C1 training"]
```

### Zero-Conflict Agent Ownership Matrix (Wave 1)
- **Agent 1 (C1):** owns `nascosto/c1_phoneme/**`, `nascosto/tests/test_c1_phoneme.py`
- **Agent 2 (C2):** owns `nascosto/c2_fec/**`, `nascosto/tests/test_c2_fec.py`
- **Agent 3 (C3 + C5):** owns `nascosto/c3_wm_tx/**`, `nascosto/c5_wm_rx/**`, `nascosto/tests/test_c3_c5_modem.py`
- **Agent 4 (C4 + C7):** owns `nascosto/c4_channel/**`, `nascosto/c7_eval/**`, `nascosto/tests/test_c4_c7_eval.py`
- **Agent 5 (C6):** owns `nascosto/c6_synth/**`, `nascosto/tests/test_c6_synth.py`

**Rule:** Wave 1 agents treat `nascosto/contracts/**` and `nascosto/data/**` as **read-only**. Any contract change goes through a single Wave 0/Wave 2 bump so parallel branches merge cleanly without conflicts.

---

## 7. Addendum (2026-12-28): Lower Payload Budget, Noisy Pitch Tracking, and Modulation Tradeoff

Findings from the C3 gate measurements (`c3_wm_tx/RESULTS.md`) and capacity race (`c3_wm_tx/race/RACE.md`) establish two hard realities on the 8-clip LibriSpeech corpus:

1. **Voiced duty cycle & upper-band tilt:** Only ~36% of 32 ms slots can be safely marked (not 45–60%), and speech energy near 2 kHz averages **13 dB below 500 Hz**. Layout v1's 3-harmonic triplet product (`z[k-1] * conj(z[k])^2 * z[k+1]`) suffers heavy noise multiplication, capping ideal-code capacity at **9–16 bit/s** across 0–6 dB SNR.
2. **Coherent per-harmonic modulation (`RACE` Idea 3b) reaches 27–46 bit/s blind (40–70 bit/s with better pitch)**, but setting every harmonic independently every 32 ms drops clean PESQ by **0.86** and loses Layout v1's automatic cancellation of crystal-filter phase bend and carrier offset $\Delta f$.

### Recommendation 1: Lower the Net Payload Target from 38–52 bps to **18–26 bps** (Analog-Fused Tokens)
`SPEC.md` Section 2 originally budgeted 38–52 bps assuming the watermark must carry a *standalone* full phoneme + duration stream as if the receiver had no analog audio. On Nascosto, the noisy SSB signal already delivers voicing, syllable boundaries, rhythm, $f_0$, and coarse vowel energy down to ~0 dB; what noise destroys first are **consonants and fine phonetic distinctions**.

- **Action for C1 (`c1_phoneme/`):** Add a **low-rate hybrid profile ("Profile L", 18–26 bps)** alongside the full phoneme codec:
  - Drop redundant fine duration bits (recover syllable/vowel timing from C5's `AnalogCue` energy & voicing contour).
  - Quantize or class-merge vowels that remain separable from surviving F1/F2 `rk[20]` hints while preserving full resolution on confusable consonants (stops `/p,t,k,b,d,g/`, fricatives `/f,θ,s,ʃ/`, nasals `/m,n,ŋ/`), using bigram/entropy coding to hit **18–26 bps**.
  - Cutting the required payload in half yields **+3 to +4 dB of effective coding gain** on the exact same watermark link and puts 0 dB operation squarely within reach of a gentler, higher-PESQ modulation.

### Recommendation 2: Use `NoisyPitchTracker` (`c3_wm_tx/noisy_pitch.py`) in C5
`RACE.md` showed the clean-speech `PitchTracker` misses ~40% of marked bits at 0 dB SNR. Replacing it with `NoisyPitchTracker` (pause-floor noise PSD tracking, GLRT `log1p(sig/noise)` harmonic comb, noise-compensated ACF, and an online speaker-pitch-range prior) improves both recall and accuracy across all 8 corpus clips (300–2700 Hz SSB):

| SNR (2.4 kHz) | `PitchTracker` Recall / GPE / FA | `NoisyPitchTracker` Recall / GPE / FA |
|---|---|---|
| Clean (100 dB) | 81.4% / 7.8% / 8.5% | **83.5% / 3.7% / 13.3%** |
| +6 dB | 51.5% / 8.9% / 0.7% | **58.3% / 5.2% / 2.3%** |
| +3 dB | 42.1% / 9.1% / 0.3% | **50.3% / 5.2% / 1.5%** |
| 0 dB | 33.5% / 8.1% / 0.1% | **41.5% / 7.4% / 1.1%** |
| -3 dB | 24.2% / 6.5% / 0.0% | **32.8% / 13.9% / 1.2%** |

At 0 dB, `NoisyPitchTracker` increases voiced recall by **+24% relative** (`33.5% -> 41.5%`) while cutting GPE to **7.4%** (comfortably inside C5's $\le 10\%$ gate) and keeping false voicing at **1.1%**.

### Recommendation 3: Frequency-Split Time-Differential Modulation + DX Pre-Emphasis (Candidate Layout v2)
To bridge the gap between Layout v1 (clean sound, 9–16 bps) and Idea 3b (high rate, 0.86 PESQ drop, no filter/CFO cancellation), evaluate **$\pi/4$-DQPSK Split + DX Pre-Emphasis** (`c3_wm_tx/race/render_examples.py`):
- **300–750 Hz:** Leave the strongest 2–4 harmonics **unmodulated as pilots** (protects the ear's most phase-sensitive low critical bands and anchors blind $f_0$, $\Delta f$, and slot timing).
- **750–2700 Hz:** Modulate **time-differential $\pi/4$-DQPSK** ($\Delta\phi_{k,j} = \phi_{k,j} - \phi_{k,j-1} \in \{\pm\pi/4, \pm 3\pi/4\}$) on **every** harmonic (even + odd), anchored to the speaker's natural phase at the start of each voiced run. Static crystal-filter phase bend cancels identically in $\Delta\phi_{k,j}$, and CFO $\Delta f$ collapses to a single scalar rotation $2\pi\Delta f T_{\text{slot}}$ shared across all harmonics.
- **+6 dB/oct DX pre-emphasis (500–2500 Hz)** before marking lifts the 1–2.5 kHz harmonics by 6–10 dB relative to channel noise (standard HF DX practice that also improves analog copy in static).

**Listening & 8-clip capacity results** (perfect pitch/timing, white noise in 2.4 kHz BW, same harness as `RACE.md`):

| Scheme | Listening (clean SSB) | 0 dB | 3 dB | 6 dB |
|---|---|---|---|---|
| Layout v1 (`triplets`, 500–2600 Hz) | Clean | 9 bit/s | 13 bit/s | 16 bit/s |
| Idea 3b (`coherent` QPSK, 300–2700 Hz) | Audible FM tremolo on sustained pitches | 92 bit/s | 113 bit/s | 134 bit/s |
| `dqpsk_split` (pilots <750 Hz, $\pi/4$-DQPSK 750–2700 Hz) | **Clean** | 16 bit/s | 23 bit/s | 31 bit/s |
| **`preemph + dqpsk_split` (750–2700 Hz)** | **Clean** | **23 bit/s** | **32 bit/s** | **42 bit/s** |
| **`preemph + dqpsk_split` (600–2700 Hz)** | **Clean** | **29 bit/s** | **39 bit/s** | **50 bit/s** |

DX pre-emphasis alone adds **+44% capacity at 0 dB** (`16 -> 23 bit/s`), and `preemph + dqpsk_split` (600–2700 Hz) delivers **3.2× Layout v1** while keeping crystal-filter phase-bend cancellation, single-scalar CFO, and clean audio—matching Recommendation 1's **18–26 bps Profile L** payload target right down to 0 dB. (Further +2–3 dB gain is available at the receiver by replacing 1-slot `z1 * conj(z0)` with multi-slot / decision-directed phase averaging over each voiced run.)

### Decision (Jeff, 2026-12-28): Layout v2 reads each harmonic against the one below it

The table above assumes a receiver that knows the pitch. Finding it blind, through crystal filters and
20 Hz off tune, `preemph + dqpsk_split` (600–2700 Hz) carries at most 8 / 11 / 18 bit/s at 0 / 3 / 6 dB. The
same harmonics read against **the harmonic below in the same slot** carry 17 / 24 / 32
([`RACE.md`](c3_wm_tx/race/RACE.md)). Layout v2 keeps this addendum's treble lift, unmarked lows and
lower payload, and changes that one step: [`MODULATION.md`](c3_wm_tx/MODULATION.md) is the definition.
Where the table below says time-differential, read "against the harmonic below".

### Component Updates Required to Adopt Layout v2 + Profile L

| Component | Required Update |
|---|---|
| **`contracts/`** | Bump `CONTRACT_VERSION` to `2` when adopting Layout v2: extend `WmSlotTx` / `WmSlotRx` (and `nascosto_contracts.h`) from fixed `WM_MAX_BITS=4` to per-harmonic `(k, bits/llr)` slots (up to ~48 bits/slot depending on $f_0$). |
| **C1 (`c1_phoneme/`)** | Add **Profile L (18–26 bps)** low-rate hybrid token packing: omit redundant fine duration bits and coarse vowel classes recoverable from `AnalogCue`, prioritizing confusable consonants. |
| **C2 (`c2_fec/`)** | Index code positions by `(slot_idx, harmonic_k)` so a missed harmonic or voicing-edge mismatch becomes a localized erasure without slipping the bitstream; add soft-decision rate `1/4`–`1/6` coding for ~33–36% raw DQPSK BER at 0–3 dB. |
| **C3 (`c3_wm_tx/`)** | Add +6 dB/oct DX pre-emphasis (500–2500 Hz) and Layout v2 embedder: unmodulated pilots 300–600 Hz, time-differential $\pi/4$-DQPSK on every harmonic 600–2700 Hz anchored to natural phase at each voiced-run start. |
| **C4 (`c4_channel/`)** | No changes required (already simulates crystal-filter group delay, CFO, AWGN, and Watterson fading). |
| **C5 (`c5_wm_rx/`)** | Adopt [`NoisyPitchTracker`](c3_wm_tx/noisy_pitch.py); estimate the single scalar per-slot CFO rotation $\theta = 2\pi\Delta f T_{\text{slot}}$ from the 300–600 Hz unmodulated pilots; demodulate time-differential $\pi/4$-DQPSK on 600–2700 Hz (with optional multi-slot decision-directed reference averaging). |
| **C6 (`c6_synth/`)** | Support Profile L reconstruction: drive `stts_net` / sinusoidal+hiss synth by fusing consonant-focused tokens with C5's `AnalogCue` voicing, syllable timing, $f_0$, and `rk_db[20]` vowel formants. |
| **C7 (`c7_eval/`)** | Score transparency of pre-emphasized marked audio against the matched pre-emphasized unmarked reference (as in `RACE.md`), and add Profile L 0–6 dB SNR gain gates against raw SSB. |

### Further Work: Psychoacoustic-Model-Guided Embedding (Phase 2)
Rather than relying solely on a static frequency cutoff (`600 Hz`), a lightweight Bark/ERB psychoacoustic masking model (as used in Opus/CELT or MPEG-1 Model 2) can guide **perceptual water-filling** at the transmitter:
- **Simultaneous masking (adaptive phase depth):** Compute per-harmonic Signal-to-Mask Ratio (SMR) per 32 ms slot—attenuate phase excursion on perceptually exposed low/sustained harmonics (preventing FM tremolo) while allocating full $\pi/4$-DQPSK or higher-order/faster symbols to heavily masked high-SNR F2/F3 harmonics.
- **Masked unvoiced & post-masking transport:** Harvest unvoiced fricatives (`/s,ʃ,f/`) and the 50–100 ms temporal post-masking shadow after loud vowels by injecting a noise-shaped spread-spectrum (DSSS) carrier strictly below the instantaneous masking threshold $M(f, t)$.
- **Blind-receiver invariant:** Keep the `(slot, harmonic)` bit indexing completely deterministic and use the psychoacoustic model only to modulate continuous embedding strength ($\alpha_k \in [0, 1]$ / DSSS gain $\le M(f, t)$), so a 0 dB noisy receiver never loses framing sync and soft LLRs weight each symbol automatically.

### Decision (Jeff, 2026-12-29): a hiss on top of Mode H for weak signals

The masking idea above was tried in several forms and chosen by ear. Noise kept strictly under the masking threshold
survives an SSB channel but carries little below 0 dB, and gave a low voice a second, shifted pitch. What Jeff chose is a hiss that
stays soft in pauses, drops under quiet speech and rises with loud speech. With Mode H it could carry about 18 / 36 / 60 / 87 bit/s
at -6 / -3 / 0 / 3 dB, against 3 / 9 / 19 / 27 for Mode H alone. It is audible on a strong signal.
[`HISS.md`](c3_wm_tx/HISS.md) is the definition, [`RESULTS.md`](c3_wm_tx/RESULTS.md) has the numbers. The contracts have room for it since
version 3. C2 and C5 don't use it yet.




