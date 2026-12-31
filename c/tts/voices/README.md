# SottoTTS neural voices

Two trained voices for `c/tts/stts_net.c` (and its NumPy reference, `tts/stts_ref.py`), copied
byte for byte from blowfang's `tools/sotto_tts/voices/` (branch `sotto-tts`, blowfang PR #606,
`docs/k6-sotto-tts.md` there has the training and the scores):

| voice | file | bytes | sha256 | model |
| --- | --- | --- | --- | --- |
| Sotto-Micro | `micro.stts` | 7,974 | `60c2c785ebcb0c64cd6308b332d621c78d07346a78c3e79597af29dfc8d15f92` | d 24, 2 + 2 blocks |
| Sotto-Sweet | `sweet.stts` | 17,326 | `515ad63464ca15e616cc27119cb0b5c3b620658326ceaa5f83c091bbd6c56b81` | d 32, 3 + 3 blocks |

Both were trained on hamlet from Kokoro v1.0's `af_heart` voice (Apache-2.0) reading public-domain
Gutenberg text and generated radio sentences, and are MIT like the rest of this repository. Input:
phoneme ids of the 64-symbol set (`tts/stts_ref.py` SYMBOLS, espeak-ng en-us IPA). Output: one
frame of pitch, energy, voicing and a 20-band envelope every 20 ms, which the sotto decoder's
synthesiser plays (`sotto_dec_synth_raw`).

    make -C c/tts stts_cli
    c/tts/stts_cli -pcm out.raw c/tts/voices/micro.stts $(cut -f1 tests/stts/ids_long.txt | sed -n 3p)
    python3 tools/stts_check.py        # the C port against the reference
