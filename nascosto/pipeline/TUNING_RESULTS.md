# Link tuning handoff: results and notes

Branch `nascosto-link-tuning` (from `claude/project-thread-a80wy9` @ `3cc6c18`), carrying out [TUNING.md](TUNING.md).

## `linkbench --full` before and after

All runs use the standard `--full` set (8 LibriSpeech clips, crystal8 filter, 50 Hz CFO, `-3/0/3/6/9 dB`, `none` and `watterson_good`). `wrong == 0` across all 160 points (80 on seed 100, 80 on unseen seed 7).

### Seed 100 (`0.254` -> `0.386`, +52% relative)

| Packets that arrive (seed 100) | -3 dB | 0 dB | 3 dB | 6 dB | 9 dB | Score |
|---|---:|---:|---:|---:|---:|---:|
| Before — no fading | 4% | 16% | 36% | 58% | 68% | 0.364 |
| After — no fading | 0% (0/50) | **34%** (17/50) | **64%** (32/50) | **76%** (38/50) | **80%** (40/50) | **0.508** |
| Before — mild fading | 0% | 10% | 14% | 22% | 26% | 0.144 |
| After — mild fading | 0% (0/50) | 0% (0/50) | **22%** (11/50) | **40%** (20/50) | **70%** (35/50) | **0.264** |

- Hiss lock rate (seed 100): `100%` at 0–9 dB (`none`) and 3–9 dB (`watterson_good`); `88%` at -3 dB (`none`), `62%` / `50%` at -3 / 0 dB (`watterson_good`).
- Bitrate delivered (`none`, seed 100, of `65.6 bit/s` asked): `0.0 / 22.3 / 41.8 / 49.6 / 52.2 bit/s`.
- At 9 dB no fading, `40 / 40` sent packets arrive (`100%` delivery of planned blocks); `min_block_info=2.8` holds back 10 of 50 asked packets on clips with dense upper-band speech interference rather than thinning all blocks below threshold.

### Unseen noise seed (`--seed 7`, `0.388`, `wrong == 0`)

| Packets that arrive (seed 7) | -3 dB | 0 dB | 3 dB | 6 dB | 9 dB | Score |
|---|---:|---:|---:|---:|---:|---:|
| After — no fading | 0% (0/50) | 26% (13/50) | **70%** (35/50) | 78% (39/50) | 80% (40/50) | **0.508** |
| After — mild fading | 0% (0/50) | 10% (5/50) | 28% (14/50) | 38% (19/50) | 58% (29/50) | **0.268** |

- Hiss lock rate (seed 7): `100%` at 0–9 dB (`none`) and 6–9 dB (`watterson_good`); `88%` at -3 dB (`none`) and 0–3 dB (`watterson_good`).
- Bitrate delivered (`none`, seed 7, of `65.6 bit/s` asked): `0.0 / 17.2 / 45.6 / 50.9 / 52.2 bit/s`.

## What helped (one commit per idea)

1. **`7dc9340` — C5 MRC channel-gain weighting, LOO `pilot_z` lock, high-SNR `sigma` floor (`nascosto/c5_wm_rx/hissrx.py`)**
   - Replaced unit-norm phase-only derotation (`u / |u|`) with local complex MRC weighting (`h_loc = u / w_sm`, clipped at `2.5`, LOO-calibrated scalar `mrc_scale`) so time-varying and sub-band fading amplitudes weight each hiss bit proportionally to SNR. Soft-value MI jumped by +25–44% under mild fading (82 → 103 bits/pkt at 3 dB, 93 → 134 bits/pkt at 6 dB) and +3–6% without fading.
   - Added refined LOO `pilot_z` lock fallback (`has_hiss_lock`: `(peak >= 2.9 or (peak >= 2.35 and pz >= 6.5)) and trust > 0.05`) to recover clips whose wideband correlation peak dips just below 2.9 while coherent pilot energy is clear.
   - Added a `0.04 * rms` floor on `sigma` to prevent high-SNR/clean `s2` blowup.
2. **`af238ac` — C5 MRC hiss LLR gain calibration and `pilot_z` threshold (`nascosto/c5_wm_rx/hissrx.py`)**
   - Calibrated `HissParams.gain` from `1.4 -> 1.7` to the Bayes-optimal MI peak across 0/3/6 dB AWGN and `watterson_good`, and tightened `pilot_z >= 6.0` (above unmarked speech max `5.94`, with `peak >= 2.35` above unmarked speech max `2.20`).
3. **`b601625` — Productionized `InterleavedFec` + unit and false-alarm tests (`nascosto/c2_fec/interleave.py`, `nascosto/c2_fec/__init__.py`, `nascosto/tests/test_interleave.py`)**
   - Moved the interleaver draft into `nascosto/c2_fec/interleave.py` (`block_bytes=16`, `coded_bits=1024`, `kernel="boxplus"`, `list_size=64`, `crc_bits=16`, `group_sizes=(1, 2, 3, 4)`, `spans=(32..256)`).
   - Added full-slot blind search fallback when `pattern_row is None` (Mode H alone, stricter `blind_first_threshold=7.5`), padding-XOR CRC for short last packets, batched 16-block polar probing (5.2x speedup on noise trials), and proportional contiguous sub-interval `start_slot..end_slot` per block so `runs_from_blocks()` preserves order and splits runs on any lost block inside a group, and `timed_events()` gets accurate per-packet slot positions for C6.
4. **`2fb4088` — Wire `InterleavedFec` into pipeline + Mode H `voiced_cap=2.5` (`nascosto/pipeline/link.py`, `nascosto/c2_fec/interleave.py`)**
   - Appended optional fields with defaults to `PipelineConfig` (`interleaved=True`, `list_size=64`, `voiced_cap=2.5`, `group_sizes=(1, 2, 3, 4)`, `min_block_info=2.8`; added `224` to `spans`) while keeping `Transmitter`, `Receiver`, `transmit`, and `receive` signatures unchanged.
   - Raising Mode H `voiced_cap` from `1.0 -> 2.5` nats (`2.5 * tanh(0.6 * x / 2.5)`) recovered +18–20% Mode H MI across all SNRs.
   - Capped `max_trials_per_12s = 120` (identical packet recovery vs. 280, faster runtime and fewer noise probes).
5. **`d89348c` — Delete `nascosto/pipeline/handoff/`** per handoff instructions.
6. **`cbfde94` — 75-tone spectral Shannon `slot_weights()` (`nascosto/c2_fec/hiss_fec.py`)**
   - Replaced the broadband envelope proxy with per-slot 75-tone Shannon capacity over nominal 0 dB noise plus per-tone TX voice self-interference (`sum log2(1 + h_tone / (n0_tone + spec_tone))` using a 512-pt Hann `rfft` at `TONES`, scaled by `0.012`, `voiced_bonus=0.005`).
   - Lifted correlation with measured 3 dB soft capacity from `0.704 -> 0.817` across clips and `0.762 -> 0.791` within clips, lifting `none` seed 100 from `0.480 -> 0.508` (0 dB: `20% -> 34%`, 3 dB: `60% -> 64%`) and mild fading 6 dB from `34% -> 40%`.

## What was tried and didn't help (not kept)

- **Larger interleaver groups (`group_sizes` up to 6 or 8, spans up to 384 or 512):**
  - `g <= 8, span <= 512` reached `36/50` (72%) at 3 dB AWGN on replay (`min_block_info=0` or `2.4`), but collapsed under mild fading (`3 dB: 2–6/50`, `6 dB: 6–10/50`) and dropped overall replay score (`0.336–0.360`) because long groups spread deep Watterson fades across too many packets.
  - Even `g <= 6, span <= 384` lost to `g <= 4, span <= 256` (`0.380` vs `0.394` on replay with spectral weights) while doing ~3x more search work and 3x more false-alarm trials.
- **Polar Gaussian-Approximation `design_db`:**
  - `design_db=-3.0` hurt replay (`0.348 -> 0.324`); `design_db=-7.5` was neutral (`0.346`). The existing polarization-weight sequence (`design_db=None`, $2^{j/4}$) remained best.
- **Other polar block lengths (`N=512` and `N=2048`):**
  - Both lost substantially on replay (`0.284` for `N=512`, `0.302` for `N=2048` vs `0.348` for `N=1024`).
- **Shorter CRC (`crc_bits=12`):**
  - Gained +2–3 packets at 3 dB on replay, but produced a false decoded block (`wrong=1`) even after raising surprise thresholds. Rejected to keep `wrong == 0` ironclad.
- **Unequal Error Protection (`uep_ratio=1.8, 2.5`):**
  - Hurt 3 dB no fading (`30 -> 22–26`) and overall replay score (`0.320` / `0.304`).
- **2-sub-band incoherent acquisition fallback in `hissrx.py`:**
  - Scored worse than wideband acquisition on `watterson_good 0 dB` once `pilot_z >= 6.0` was in place (wideband already locked 6/8 clips).
- **Dropping `WordCodec` timing anchors (`anchor_interval_ms=None`):**
  - Only reduced packet count across the 8 clips from `50 -> 47` (-6%), not worth risking C6 word-alignment / STOI regressions.

## Tests verified

- `pytest -q nascosto/tests/test_c2_fec.py nascosto/tests/test_c2_hiss.py nascosto/tests/test_track1_throughput.py nascosto/tests/test_track3_sic_fading.py nascosto/tests/test_e2e_gates.py nascosto/tests/test_interleave.py`: **93 passed, 4 skipped, 1 xfailed**.
- `pytest -q nascosto/tests/test_c5_wm_rx.py`: first 17 tests (**16 passed, 1 xfailed**) + `-k hiss` (**5 passed**, all 22 tests accounted for, 0 failed).

## Next for Claude

- Run `linkbench --full` on additional unseen noise seeds and the full word-error sweep for M1–M4 to confirm whether `min_block_info=2.8` (40/50 packets sent across the 8 clips) gives the best listener WER/STOI tradeoff at 0–6 dB or if a slightly lower/higher `min_block_info` is better for C6.

## Future work

Ideas motivated by measurements from this pass (noting which ones would require touching files outside the `TUNING.md` scope):

1. **Decision-directed Pass-2 hiss channel re-estimation in C5 (`c5_wm_rx/hissrx.py` + `c2_fec/interleave.py`):**
   - C5 currently estimates the time-frequency channel $h(t, f)$ from the 15 pilot tones (20% of the 75 tones). Once *any* block in an interleaved group passes CRC, its decoded bits turn all 75 tones in those slots (5× the pilot density) into known reference symbols. Re-estimating $h(t, f)$ and local noise variance from those confirmed data bits could lift marginal sibling blocks (and adjacent groups) under `watterson_good` fading with zero TX changes.
2. **Progressive / two-layer redundancy to bridge the unknown-SNR cliff (`c1_phoneme` + `c2_fec` + `link.py`):**
   - Because TX does not know RX's SNR, a single fixed `min_block_info` faces an inherent cliff: `2.8` (40 packets) delivers 64–80% at 3–9 dB AWGN but drops to 0% at -3 dB and 0–10% at 0 dB fading, whereas sending ~20 packets decodes even at -3 dB / 0 dB fading. A two-layer code — a high-redundancy base layer carrying core content words (decoding down to -3..0 dB) plus an enhancement layer carrying remaining words and fine timing/prosody (decoding at 3–9 dB) — would eliminate the all-or-nothing cliff without hurting 3–9 dB throughput.
3. **Importance-ordered packet selection instead of tail truncation (`c1_phoneme` + `pipeline/link.py`):**
   - When `min_block_info` holds back packets (40 of 50 sent across the 8 clips), `link.py` currently drops packets from the *end* of the clip. Dropping low-information filler words or thinning `WordCodec` timing anchors adaptively only when `n_sent < n_asked` would preserve full-utterance coverage for C6 instead of leaving the tail of long phrases uncovered.
4. **C1 syntax / dictionary validation as implicit parity for Polar SCL (`c1_phoneme` + `c2_fec`):**
   - Testing `crc_bits=12` gained +2–3 packets at 3 dB but was rejected due to 1 false alarm. `WordCodec` packets carry strong structural constraints (valid vocabulary indices, monotonic timestamps, valid bit-packing). Using a fast C1 validity check alongside a 12-bit CRC (or rescoring the `L=64` SCL list with a tiny unigram/bigram prior) could reclaim those ~4 bits of CRC overhead (~0.5 dB coding gain) while keeping `wrong == 0`.
5. **Psychoacoustic per-tone water-filling of hiss power (`c3_wm_tx/hiss.py`):**
   - The 75-tone spectral `slot_weights()` analysis exposed large speaker-to-speaker capacity gaps at identical SNR (e.g., `libri_6313_f` yields half the hiss MI of `libri_3081_f` because her upper-band harmonics collide with the fixed `UNDER_SPEECH` tilt). Adapting per-tone hiss power to each frame's masking threshold (building on the psychoacoustic work in PR #230) within the same audibility budget would boost weak speakers automatically — and C5's MRC weighting already exploits per-tone SNR gains out of the box.
6. **Frequency-diversity acquisition for 0 dB / -3 dB fading (`c5_wm_rx/hissrx.py`):**
   - A simple 2-sub-band incoherent fallback underperformed wideband acquisition, but `watterson_good` lock at 0 dB still dips to 50% on seed 100 when a selective notch hits part of the band. Scoring 3–4 overlapping ~400 Hz sub-bands weighted by local pilot coherence (joint peak + `pilot_z`) could recover the remaining 0 dB fading lock misses without raising unmarked-speech false locks.
7. **End-to-end `min_block_info` sweep against M1–M4 WER/STOI (`pipeline/sweep.py`):**
   - Packet share is only an intermediate metric; sweeping `min_block_info` across `{2.2, 2.5, 2.8, 3.2}` on the full C6 synthesis + Whisper WER benchmark will determine whether C6 prefers slightly higher packet count at 6–9 dB or higher reliability at 0–3 dB.

