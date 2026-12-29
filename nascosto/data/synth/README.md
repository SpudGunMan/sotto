# Synthesized test phrases

16 phrases (9 ham-radio exchanges, 7 Harvard sentences), each spoken by four voices from three
synthesizers: SottoTTS Sotto-Sweet (`stts_sweet`), CMU Flite kal16 and slt, and eSpeak NG en-us.
8 kHz 16-bit FLAC, peak 0.5; loaders resample to 16 kHz. `manifest.json` holds each clip's text
and, for the SottoTTS clips, the exact phoneme events (`[ph_id, start_ms, dur_ms]` in
`tts.stts_ref.SYMBOLS`, from the model's own frame counts): an oracle for C1.

- Scored apart from the human corpus (`../corpus_manifest.json`); the M1-M4 gates never use them.
  Synthetic voices have cleaner pitch and phase than people and could flatter C3 and C5.
- C6 speaks with SottoTTS, so judge C6 on the Flite and eSpeak voices.
- Callsigns are spoken in NATO phonetics.

Rebuild with `make -C c/tts stts_cli && python -m nascosto.c7_eval.make_synth_set` (needs flite
and espeak-ng). Synthesizer output carries no licence of its own; the Harvard sentences (IEEE
1969) are public domain.
