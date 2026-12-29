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
- `WmSlotTx(slot_idx, voiced, n_bits, bits[4])` and
  `WmSlotRx(slot_idx, voiced_prob_q8, n_bits, llr[4], f0_hz, df_hz, snr_db)` (`llr == 0`: erasure).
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
results. Measurements: `nascosto/c6_synth/README.md`.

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
