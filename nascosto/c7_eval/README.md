# C7: evaluation suite

```sh
python -m nascosto.c7_eval --sweep smoke                       # 2 clips x 4 s, a few seconds
python -m nascosto.c7_eval --sweep m4 --asr whisper:base.en --assert M4
```

Writes `report.json` (deterministic: no timestamps, sorted keys, floats rounded to 5 digits) and
`index.html` (gates, SNR gains, STOI/WER/PESQ curves with table views, and WAV players) to
`nascosto/c7_eval/reports/<sweep>/` (Git-ignored) or `--out`.

## Pieces

| File | What it does |
|---|---|
| `evaluator.py` | `SpeechQualityEvaluator` implements `QualityEvaluator`: STOI (+ESTOI), PESQ narrow band (+wide band), WER, PAPR, PER, raw slot BER, post-FEC BLER, CFO error, pitch GPE |
| `metrics.py` | the metric functions, YIN pitch tracker, envelope alignment, SNR-at-threshold interpolation |
| `runner.py` | `run(SweepSpec, Pipeline)`: corpus x channel grid through any subset of C1-C6 |
| `gates.py` | M1-M4 checks from SPEC.md section 5: each gate is pass, fail or skipped (no data) |
| `asr.py` | `none`, `whisper:<model>`, `faster-whisper:<model>` backends for WER |
| `report_html.py` | the static listening page |
| `make_synth_set.py` | rebuilds `data/synth/` (needs flite, espeak-ng and `c/tts/stts_cli`) |

## Choices worth knowing

* **Raw SSB baseline** is the unmarked original through the channel. What a legacy receiver
  hears of the marked signal is scored separately (`legacy` in each point, and the
  "Legacy RX of marked" curve).
* **Alignment** uses speech-band envelopes, not waveforms: a 50 Hz SSB offset decorrelates
  waveforms and pulls a waveform cross-correlation to a wrong lag (STOI fell from 0.87 to
  0.46 on one clip that way).
* **WER reference**: the LibriSpeech text in `data/transcripts.json` (only the words inside each
  12 s cut; the last word was placed by alignment and checked on the waveform) and each
  synthesized phrase's own text. `female_libri198` (train-clean-100) has no text in hand yet,
  so it falls back to the ASR transcript of its clean audio. The M1 delta is
  `wer_marked - wer(clean)`.
* **Synthesized phrases** (`data/synth/`, `--corpus synth`, sweep `synth`): 16 ham and Harvard
  phrases x SottoTTS, Flite kal16/slt and eSpeak NG. Reported under `by_set` per voice and
  never in the gates. `synth_oracle_events` gives the SottoTTS clips' exact phoneme events, for
  `Pipeline(oracle_events=...)`. Judge C6 on the non-SottoTTS voices, since C6 speaks SottoTTS.
* **M1 deltas**: delta_stoi = 1 - STOI(ref, marked); delta_pesq = PESQ(ref, ref) - PESQ(ref, marked);
  PAPR is on the analytic envelope (what sets SSB PEP).
* **Net SNR gain** = SNR where raw SSB reaches the target minus SNR where boosted does
  (WER 15%, STOI 0.70), interpolated on the sweep grid. "lower" bound means boosted already
  met the target at the lowest grid SNR.
* **FAR** counts CRC passes when the unmarked signal goes through C5 + C2, over the blocks the
  transmitter sent; the report gives its resolution (1 / trials), as 1e-4 needs 10,000+ trials.
* **Transmit without C1** (M2): a seeded random payload at 48 bps. The blocks C2 sent are found
  by decoding the transmit slots with perfect LLRs, so the runner needs nothing beyond the
  frozen protocols.
