# C6: hybrid speech reconstructor

`HybridSynth().reconstruct(events, cues, pcm_rx)` (the frozen `HybridSynth` protocol) turns decoded
phonemes, C5's 10 ms analog cues and the received SSB audio into boosted 16 kHz speech.

[`c6_neural`](../c6_neural/README.md) is a neural voice for the same job. It sounds better and needs a download.

| file | what |
| --- | --- |
| `synth.py` | `HybridSynth`, `C6Config`: fusion, synthesis, analog switch |
| `stts_drive.py` | SottoTTS Sotto-Sweet (`tts/stts_ref.py`) with durations given from outside (bit-exact with the reference at its own durations) |
| `sotto_raw.py` | ctypes binding to sotto's fixed-point raw-parameter synthesiser (`sotto_dec_synth_raw`, the one `c/tts/stts_cli` plays); compiled on first use into `_build/` |
| `analysis.py` | sotto-scale analysis on the cue grid (YIN pitch, harmonic powers, rate-K envelope) |
| `cues.py` | stand-in `AnalogCue` extractor until C5 lands (noise-subtracted harmonic powers; pitch from the caller, with C5-gate errors from `degrade_pitch`) |
| `denoise.py` | decision-directed Wiener filter for the analog path |
| `align.py` | this folder's oracle aligner: the voice reads the text (espeak spelling), DTW onto the real audio (10 ms median boundary error on a known-truth test); the gate can use C1's instead (`--phonemes`) |
| `gate.py` | offline corpus gate and the coarser-phoneme study (needs an ASR) |

## How it works

Per 10 ms frame: the events become tokens with frame counts on the 20 ms grid and the voice renders
pitch, energy, voicing and the 20-band envelope with those durations. The cue envelope replaces the
voice's band by band, weighted by `rk_snr_db` (logistic, half weight at 0 dB); outside 300-2700 Hz
the voice fills in. Pitch follows confident cue frames, else the voice's contour moved to the
talker's register. Energy follows the cue where the frame SNR allows. sotto's synthesiser plays the
result. The whole call then goes either to that synthesis or to the Wiener-denoised analog audio,
picked by the call's SNR (about 8 dB, where the two cross in WER), and switches only on a large,
lasting change (hysteresis 4/12 dB, 3 s dwell) with a 40 ms crossfade. A half-and-half blend is
two renderings of the same words at once (WER 26% at +10 dB against 7-10% for either), and one
switch mid-sentence cost the recogniser the rest of the sentence on some clips. Missing phonemes
(`block_ok_mask` false, no events, `conf_q8` < 64) fall back to analog, never to silence.

Cue scales (agreed with C5): `rk_db` at `sim/vocoder_lab.KFREQ` from harmonic amplitudes on the
int16 scale, mean removed; `energy_db` = 10 log10(sum A^2) after noise subtraction; frame k centred
at sample 160k + 80; bands outside the passband read `rk_snr_db` = -20.

## Results (stand-in channel, cues and aligner)

8 LibriSpeech clips (7 with C7's LibriSpeech text, `female_libri198` against the recogniser's
clean transcript), oracle phonemes, ASR Parakeet-TDT 0.6B v2 (int8, sherpa-onnx), espeak-ng
spelling. Channel: 300-2700 Hz band-pass, in-band AWGN against mean TX power (C4's `snr_db`).

| SNR | STOI raw | STOI boosted | WER raw | WER boosted |
| --- | --- | --- | --- | --- |
| -6 dB | 0.477 | 0.597 | 91.0% | 6.3% |
| -3 dB | 0.525 | 0.615 | 73.9% | 7.3% |
| 0 dB | 0.576 | 0.631 | 40.3% | 9.4% |
| +3 dB | 0.627 | 0.646 | 21.8% | 9.2% |
| +6 dB | 0.675 | 0.658 | 13.6% | 9.6% |
| +10 dB | 0.733 | 0.737 | 8.4% | 9.2% |
| +15 dB | 0.788 | 0.787 | 6.1% | 5.2% |
| +30 dB | 0.855 | 0.854 | 4.6% | 4.4% |

- **WER gate (<= 10% at 0 and -3 dB): met** with oracle phonemes. Raw SSB crosses 15% WER near
  +5 dB; boosted stays under 10% down to -6 dB, so the WER gain is more than 11 dB.
- **STOI (>= 0.78): a long-term target, not the gate** (Jeff, 2026-12-29: C6 is judged on WER
  plus a STOI gain over raw SSB; note in `../SPEC.md`). Measured 0.61-0.63. The ceiling is the parametric synthesiser, not the
  phonemes: sotto resynthesis of the *clean* clips with clean parameters scores 0.85, and C6 fed
  clean oracle cues at 0 dB scores 0.77. With noisy cues the band envelopes are the loss (clean
  `rk` alone lifts 0.57 to 0.69 on 4 clips). STOI also never rewards the phonemes' main gift:
  speech rendered from phoneme ids at the voice's own pace has WER 6% and STOI 0.32, because STOI
  needs the talker's exact timing. `tests/test_c6_synth.py::test_stoi_long_term_target` is an xfail.
- **A neural vocoder may do better.** The limit is the underlying parametric vocoder, so a neural
  vocoder (in place of sotto's sinusoidal synthesiser, or as a post-stage on its parameters) is the
  most likely route to STOI 0.78.
- C7's synthesized phrases (Flite and eSpeak voices only): 0 dB STOI 0.644 -> 0.673, WER 92.9% ->
  30.3% (the recogniser scores 21.5% on these voices clean).
- Adding the voice's out-of-band bands to the analog path lifted STOI by 0.03 but cost 8 WER
  points, so it is off (`oob_fill`).

### With C5's real cues

C5's `WmReceiver` (sotto PR #225, branch `claude/project-thread-7pawlb`) in place of the stand-in,
same channel and oracle phonemes (`gate.py --cues c5`):

| SNR | STOI raw | STOI boosted | WER raw | WER boosted |
| --- | --- | --- | --- | --- |
| -6 dB | 0.477 | 0.587 | 91.0% | 6.6% |
| -3 dB | 0.525 | 0.607 | 73.9% | 7.9% |
| 0 dB | 0.576 | 0.622 | 40.3% | 8.1% |
| +3 dB | 0.627 | 0.643 | 21.8% | 9.8% |
| +6 dB | 0.675 | 0.657 | 13.6% | 11.1% |
| +10 dB | 0.733 | 0.730 | 8.4% | 9.5% |
| +15 dB | 0.788 | 0.787 | 6.1% | 5.8% |
| +30 dB | 0.855 | 0.854 | 4.6% | 4.6% |

C5 floors silent frames at `snr_db` -30, which made the first long-term SNR estimate read 15 dB
low (calls stayed on synthesis at +15 dB, WER 17%). The noise level is now one median per call
over frames off the floor, and both cue sources read within 1.5 dB of each other.

## Fewer or coarser phonemes (0 dB, -3 dB)

The corpus averages 11.7 phonemes and 18.3 tokens per second (with stress marks and word spaces).
Unigram entropy 4.6 bits per token (85 bps), bigram about 2.7 bits on this small corpus (50 bps,
optimistic); durations on a 40 ms grid about 1.7 bits per token (32 bps).

| what is sent | STOI 0 / -3 dB | WER 0 / -3 dB |
| --- | --- | --- |
| everything, oracle timing | 0.631 / 0.615 | 9.4% / 7.3% |
| timing on a 40 ms grid | 0.626 / 0.608 | 10.4% / 9.2% |
| timing on a 60 ms grid | 0.618 / 0.601 | 15.4% / 14.0% |
| timing on an 80 ms grid | 0.599 / 0.583 | 28.6% / 26.9% |
| no stress marks | 0.586 / 0.568 | 11.6% / 12.1% |
| no stress, spaces or punctuation | 0.577 / 0.559 | 24.5% / 23.2% |
| vowels merged to 6 | 0.613 / 0.597 | 26.2% / 21.3% |
| vowels to 6 + voicing pairs merged | 0.599 / 0.582 | 24.9% / 21.9% |
| 10% of phonemes erased | 0.598 / 0.578 | 33.4% / 29.4% |
| 20% of phonemes erased | 0.560 / 0.536 | 63.2% / 61.8% |
| 10% of 1 s blocks lost | 0.606 / 0.585 | 21.8% / 21.7% |
| 25% of 1 s blocks lost | 0.581 / 0.548 | 48.5% / 56.5% |
| ids only, timed at RX by warping the voice onto the noisy audio | 0.508 / 0.465 | 7.2% / 5.5% |
| ids only, the voice's own timing | 0.322 / 0.298 | 6.4% / 6.0% |

What it says for the link budget: the phoneme identities carry the intelligibility; durations buy
STOI (time alignment with the talker), not words. Sending ids alone (with stress and spaces) keeps
WER at 6-7%, and the receiver can recover usable timing from the analog audio. If durations are
sent, 40 ms steps are nearly free and 80 ms steps are not. The inventory should not be merged.
Erasures are the expensive failure: 10% of phonemes lost costs more than dropping all timing, so
spare bits are better spent on FEC than on durations.

## With C1's phonemes (C5 cues, 0 dB, -3 dB)

C1's events go through its `TokenCodec` (pack, then unpack) before C6 sees them; the bit rates
are the packed payloads over the clips. "no timing" sends ids only and C6 times them at the
receiver by warping the voice onto the noisy audio (`gate._rx_timing`).

| phonemes | timing | bit rate | STOI 0 / -3 dB | WER 0 / -3 dB |
| --- | --- | --- | --- | --- |
| this folder's aligner (espeak spelling) | exact | - | 0.623 / 0.606 | 7.2% / 7.1% |
| C1 oracle (known words, PocketSphinx) | 15 ms | 59-70 bps | 0.641 / 0.626 | 11.5% / 9.6% |
| C1 oracle | none | 33-43 bps | 0.474 / 0.435 | 10.4% / 8.1% |
| C1 recognizer (ZIPA small CTC) | 15 ms | 61-77 bps | 0.583 / 0.565 | 10.6% / 8.9% |
| C1 recognizer | none | 37-51 bps | 0.451 / 0.416 | 15.6% / 13.4% |

Raw SSB is STOI 0.576 / 0.525 and WER 40.3% / 73.9%.

- With 15 ms timing, C1's real recognizer is level with C1's own oracle (WER within 1 point), and
  both trail this folder's espeak-spelled aligner by 2-4 points: the voice was trained on espeak's
  spelling, and C1 spells with CMUdict through PocketSphinx. STOI with the recognizer's timing is
  just above raw at 0 dB (0.583 vs 0.576); the oracle's timing gets 0.641.
- Without timing the recognizer costs 5 more points (15.6% / 13.4%), at 37-51 bps.
- Without timing, words hold up (WER 10-17%) at 40-45 bps, but STOI falls below raw SSB: the
  receiver's warping loses time alignment with the talker. Timing is what keeps STOI above raw.
- Three C6 fixes came from C1's events. C1 gives stress marks and word spaces 1 ms, which the
  voice turned into mumbling (WER 18% to 6% on 4 clips once `restore_prosody_frames` lends them up
  to 3 frames). The voice's sound runs about 35 ms ahead of its token frames, so C6 now plays
  events 35 ms late (`stts_drive.VOICE_LAG_MS`; C1-oracle STOI 0.50 to 0.63) and this folder's
  aligner subtracts the same lag. And a gap before a BOS or word-space event no longer gets a
  second BOS or space put in front of it (C1 oracle 15 ms WER 14.5% to 11.5% at 0 dB).

## Running

    python -m pytest -q nascosto/tests/test_c6_synth.py      # ~7 s, no ASR
    python -m nascosto.c6_synth.gate --espeak --asr parakeet:DIR --snrs -3 0 [--cues c5] [--channel c4] [--experiments] [--corpus synth]
    python -m nascosto.c6_synth.gate --espeak --asr parakeet:DIR --cues c5 --phonemes c1-ctc --zipa DIR --timing none

`--phonemes c1-oracle` needs pip `pocketsphinx`; `c1-ctc` needs pip `kaldi_native_fbank` and C1's
ZIPA model folder.
