"""Offline C6 gate on the corpus: oracle phonemes + stand-in cues at each SNR -> STOI and WER.

    python -m nascosto.c6_synth.gate [--snrs -3 0] [--asr parakeet:DIR] [--transcripts FILE]
                                     [--corpus human|synth] [--espeak] [--experiments] [--wav-dir DIR]

Oracle phonemes come from the stand-in aligner (align.py) on each clip's text: the LibriSpeech
text in nascosto/data/transcripts.json when it is there (C7), else the recogniser's transcript of
the clean clip, which is then also the WER reference. The channel is the band-pass + in-band AWGN
stand-in of the unit tests (C4's snr_db meaning); cues are cues.extract with C5-gate pitch errors.
--experiments also runs the coarser-phoneme study (timing grids, dropped stress and prosody tokens,
merged inventories, erasures, ids without timing) at 0 and -3 dB.

Recognisers: parakeet:DIR is NVIDIA Parakeet-TDT 0.6B v2 (int8) for sherpa-onnx (pip install
sherpa-onnx; the model from github.com/k2-fsa/sherpa-onnx releases, tag asr-models,
sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8). Anything else is handed to C7's nascosto.c7_eval.asr
when that module is importable.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys

import numpy as np
from scipy.signal import butter, sosfiltfilt

from nascosto.contracts import PhonemeEvent
from tts import stts_ref as R

from . import align as AL
from . import analysis as A
from . import cues as C
from . import stts_drive as D
from .synth import C6Config, HybridSynth

HERE = os.path.dirname(os.path.abspath(__file__))
NASC = os.path.dirname(HERE)
SOS = butter(8, [300, 2700], btype="band", fs=16000, output="sos")


def channel(x, snr_db, seed=7):
    y = sosfiltfilt(SOS, x)
    if snr_db >= 100:
        return y.astype(np.float32)
    n = sosfiltfilt(SOS, np.random.default_rng(seed).standard_normal(len(x)))
    return (y + n * np.sqrt(np.mean(y ** 2) / np.mean(n ** 2) / 10 ** (snr_db / 10))).astype(np.float32)


def words(t):
    return re.sub(r"[^a-z' ]", " ", t.lower()).split()


def wer(ref, hyp):
    r, h = words(ref), words(hyp)
    d = np.arange(len(h) + 1, dtype=float)
    for i in range(1, len(r) + 1):
        prev, d[0] = d.copy(), i
        for j in range(1, len(h) + 1):
            d[j] = min(prev[j] + 1, d[j - 1] + 1, prev[j - 1] + (r[i - 1] != h[j - 1]))
    return d[len(h)] / max(1, len(r))


def recogniser(spec):
    if spec.startswith("parakeet:"):
        import sherpa_onnx
        dd = spec.split(":", 1)[1]
        rec = sherpa_onnx.OfflineRecognizer.from_transducer(
            encoder=os.path.join(dd, "encoder.int8.onnx"), decoder=os.path.join(dd, "decoder.int8.onnx"),
            joiner=os.path.join(dd, "joiner.int8.onnx"), tokens=os.path.join(dd, "tokens.txt"),
            model_type="nemo_transducer", num_threads=4)

        def run(x):
            s = rec.create_stream()
            s.accept_waveform(16000, np.asarray(x, np.float32))
            rec.decode_stream(s)
            return s.result.text
        return run
    from nascosto.c7_eval.asr import get_asr  # C7's backends (whisper:<model>, faster-whisper:<model>)
    return get_asr(spec).transcribe


def load_corpus(transcripts=None, corpus="human"):
    """[(clip id, 16 kHz audio, text or None)]. corpus "human": the 8 LibriSpeech clips; "synth":
    C7's phrase set in the Flite and eSpeak voices (the SottoTTS ones would flatter C6)."""
    import soundfile as sf
    from scipy.signal import resample_poly
    if corpus == "synth":
        man = json.load(open(os.path.join(NASC, "data", "synth", "manifest.json")))
        out = []
        for c in man["clips"]:
            if c["voice"].startswith("stts"):
                continue
            x, sr = sf.read(os.path.join(NASC, "data", "synth", c["path"]), dtype="float32")
            out.append((c["id"], resample_poly(x, 16000, sr).astype(np.float32), c["text"]))
        return out
    man = json.load(open(os.path.join(NASC, "data", "corpus_manifest.json")))
    tr = {}
    path = transcripts or os.path.join(NASC, "data", "transcripts.json")
    if os.path.exists(path):
        tr = {k: v.get("text") for k, v in json.load(open(path))["clips"].items()}
    out = []
    for c in man["clips"]:
        x, sr = sf.read(os.path.normpath(os.path.join(NASC, "data", c["path"])), dtype="float32")
        out.append((c["id"], x, tr.get(c["id"])))
    return out


# ------------------------------------------------------------------ coarser phonemes
PROSODY = set(range(2, 13)) | set(range(60, 64))   # ids 2-12 (space, punctuation, stress, length), 60-63 reserved
_PAIRS = {
    "b": "p",
    "d": "t",
    "ɡ": "k",
    "v": "f",
    "ð": "θ",
    "z": "s",
    "ʒ": "ʃ",
    "ɾ": "t",
    "ʔ": "t",
    "r": "ɹ",
    "x": "k",
    "c": "k",
    "g": "k",
}
_VOW = {
    "i": "i",
    "ɪ": "i",
    "e": "ɛ",
    "ɛ": "ɛ",
    "æ": "ɛ",
    "a": "ɑ",
    "ɑ": "ɑ",
    "ɒ": "ɑ",
    "ɔ": "ɑ",
    "o": "u",
    "ʊ": "u",
    "u": "u",
    "ʌ": "ə",
    "ə": "ə",
    "ɚ": "ə",
    "ɜ": "ə",
    "ɐ": "ə",
    "ᵻ": "i",
    "ᵊ": "ə",
}


def _map(table):
    m = {i: R.SYM_TO_ID[table.get(s, s)] for s, i in R.SYM_TO_ID.items()}
    return lambda ev, z: [PhonemeEvent(m[e.ph_id], e.start_ms, e.dur_ms, e.conf_q8) for e in ev]


def _quant(q):
    def f(ev, z):
        out = []
        for e in ev:
            s, t = int(round(e.start_ms / q) * q), int(round((e.start_ms + e.dur_ms) / q) * q)
            out.append(PhonemeEvent(e.ph_id, s, max(1, t - s), e.conf_q8))
        return out
    return f


def _drop(ids):
    def f(ev, z):
        out = []
        for e in ev:
            if e.ph_id in ids:
                if out:
                    p = out[-1]
                    out[-1] = PhonemeEvent(p.ph_id, p.start_ms, p.dur_ms + e.dur_ms, p.conf_q8)
            else:
                out.append(e)
        return out
    return f


def _erase(p, seed=3):
    def f(ev, z):
        rng = np.random.default_rng(seed)
        return [e for e in ev if rng.random() >= p]
    return f


def _erase_blocks(p, blk_ms=1000, seed=3):
    def f(ev, z):
        rng = np.random.default_rng(seed)
        nb = int(math.ceil((ev[-1].start_ms + ev[-1].dur_ms) / blk_ms))
        bad = rng.random(nb) < p
        return [e for e in ev if not bad[min(nb - 1, int((e.start_ms + e.dur_ms / 2) // blk_ms))]]
    return f


def _rx_timing(ev, z):
    """ids only: the receiver times them by warping the voice onto the noisy audio."""
    ids = [e.ph_id for e in ev]
    y, frames = AL.tts_render(ids)
    Fr, Ft = AL.band_features(z), AL.band_features(y)
    path = AL.dtw_path(np.sqrt(((Ft[:, None, :] - Fr[None, :, :]) ** 2).sum(-1)))
    m, cnt = np.zeros(len(Ft)), np.zeros(len(Ft))
    np.add.at(m, path[:, 0], path[:, 1])
    np.add.at(cnt, path[:, 0], 1)
    m /= np.maximum(cnt, 1)
    tb = np.minimum(np.concatenate([[0], np.cumsum(frames) * 2]), len(Ft))
    rb = np.interp(tb, np.arange(len(Ft) + 1), np.r_[m, len(Fr)]) * 10.0
    rb[0], rb[-1] = 0.0, len(z) / 16.0
    return AL.events_from_bounds(ids, np.maximum.accumulate(rb), lag_ms=D.VOICE_LAG_MS)


def _voice_timing(ev, z):
    """ids only, the voice's own durations stretched to the call: no timing information at all."""
    ids = [e.ph_id for e in ev]
    _, fr = AL.tts_render(ids)
    tb = np.concatenate([[0], np.cumsum(fr)]) * 20.0
    return AL.events_from_bounds(ids, tb * (len(z) / 16.0) / tb[-1], lag_ms=D.VOICE_LAG_MS)


EXPERIMENTS = (
    ("oracle", None),
    ("timing on a 40 ms grid", _quant(40)),
    ("timing on a 60 ms grid", _quant(60)),
    ("timing on an 80 ms grid", _quant(80)),
    ("no stress marks", _drop({10, 11, 12})),
    ("no prosody tokens (stress, spaces, punctuation)", _drop(PROSODY)),
    ("vowels merged to 6", _map(_VOW)),
    ("vowels to 6 + voicing pairs merged", _map({**_VOW, **_PAIRS})),
    ("10% of phonemes erased", _erase(0.10)),
    ("20% of phonemes erased", _erase(0.20)),
    ("10% of 1 s blocks lost", _erase_blocks(0.10)),
    ("25% of 1 s blocks lost", _erase_blocks(0.25)),
    ("ids only, timed at RX by warping onto the noisy audio", _rx_timing),
    ("ids only, voice's own timing stretched", _voice_timing),
)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--snrs", type=float, nargs="+", default=[-3.0, 0.0])
    ap.add_argument("--asr", default=os.environ.get("NASCOSTO_ASR", ""))
    ap.add_argument("--transcripts")
    ap.add_argument("--corpus", choices=(
        "human",
        "synth",
    ), default="human")
    ap.add_argument("--cues", choices=(
        "standin",
        "c5",
    ), default="standin",
                    help="standin: c6_synth/cues.py with C5-gate pitch errors; c5: C5's WmReceiver")
    ap.add_argument("--phonemes", choices=(
        "oracle",
        "c1-oracle",
        "c1-ctc",
        "c1-word",
    ), default="oracle",
                    help="oracle: align.py; c1-oracle: C1's OracleFrontend; c1-ctc: C1's CtcPhones on the clean TX "
                         "audio (needs --zipa); c1-word: C1's WordCodec with sparse timing anchors")
    ap.add_argument("--timing", choices=(
        "15ms",
        "60ms",
        "120ms",
        "none",
    ), default="15ms",
                    help="C1 packer timing for the c1 phoneme sources; none: C6 times the phonemes at RX via "
                         "production cue-weighted alignment")
    ap.add_argument("--packet-bytes", type=int, default=None,
                    help="Optional standalone packet size in bytes (e.g. 16) for c1-word / c1-*")
    ap.add_argument("--anchor-ms", type=int, default=800,
                    help="Sparse anchor spacing in ms for c1-word (default 800; 0 = start/end only)")
    ap.add_argument("--zipa", help="folder of sherpa-onnx-zipa-small-crctc-multi-lang-int8 for c1-ctc")
    ap.add_argument("--channel", choices=(
        "standin",
        "c4",
    ), default="standin",
                    help="standin: band-pass + in-band AWGN; c4: C4's HfSsbChannel, ssb_crystal8, df +50 Hz")
    ap.add_argument("--espeak", action="store_true", help="spell with espeak-ng (as the voices were trained)")
    ap.add_argument("--experiments", action="store_true")
    ap.add_argument("--wav-dir")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    from pystoi import stoi
    asr = recogniser(a.asr) if a.asr else None
    clips = []
    for cid, x, text in load_corpus(a.transcripts, a.corpus):
        if text is None:
            if asr is None:
                print(f"{cid}: no text and no recogniser, skipped", file=sys.stderr)
                continue
            text = asr(x)
        if a.phonemes == "oracle":
            ev = AL.align(x, text, espeak=a.espeak)
        elif a.phonemes == "c1-word":
            from nascosto.c1_phoneme import WordCodec, reference_events
            from nascosto.c1_phoneme import oracle as c1o
            wc = WordCodec(
                packet_bytes=a.packet_bytes,
                anchor_interval_ms=a.anchor_ms if a.anchor_ms > 0 else None,
                espeak=True,
            )
            refs = reference_events()
            ct = c1o.corpus_text()["clips"]
            if cid in refs and cid in ct:
                # Extract real word timings from reference_events() aligned with corpus_text
                src_ev = refs[cid]
                payload = wc.pack(src_ev)
            else:
                src_ev = AL.align(x, text, espeak=True)
                payload = wc.pack(src_ev)
            ev = wc.unpack(payload)
            print(f"  {cid}: {len(payload) * 8 / (len(x) / 16000):.1f} bps ({len(payload)} B)", flush=True)
        else:
            from nascosto.c1_phoneme.codec import TokenCodec
            from nascosto.c1_phoneme.frontend import OracleFrontend, SpeechFrontend
            codec = TokenCodec(timing=a.timing, packet_bytes=a.packet_bytes)
            if a.phonemes == "c1-oracle":
                from nascosto.c1_phoneme import oracle as c1o
                ct = c1o.corpus_text()               # C1's own text and pronunciations for the corpus clips
                if cid in ct["clips"]:
                    fe = OracleFrontend.for_clip(cid, codec)
                else:
                    fe = OracleFrontend(text.lower(), ct["say"], codec)   # all-caps reads as letters
            else:
                from nascosto.c1_phoneme.recognizer import CtcPhones
                fe = SpeechFrontend(CtcPhones(a.zipa), codec)
            try:
                payload = fe.pack(fe.extract(x))
            except RuntimeError as err:          # C1's aligner refuses text that doesn't fit
                print(f"  {cid}: skipped ({err})", file=sys.stderr)
                continue
            ev = fe.unpack(payload)
            print(f"  {cid}: {len(payload) * 8 / (len(x) / 16000):.1f} bps", flush=True)
        an = A.analyse_clean(x)
        clips.append((cid, x, text, ev, an))
    exps = EXPERIMENTS if a.experiments else EXPERIMENTS[:1]
    report = {}
    for name, fn in exps:
        print(f"== {name}", flush=True)
        for snr in a.snrs:
            s_raw, s_b, w_raw, w_b = [], [], [], []
            for cid, x, text, ev, an in clips:
                if a.channel == "c4":
                    from nascosto.c4_channel import HfSsbChannel
                    from nascosto.contracts import ChannelConfig
                    z = HfSsbChannel().apply(x, ChannelConfig(snr_db=snr, cfo_hz=50.0, filter_preset="ssb_crystal8",
                                                              seed=7))
                else:
                    z = channel(x, snr)
                if a.cues == "c5":
                    from nascosto.c5_wm_rx import WmReceiver
                    _, cs = WmReceiver().demodulate(z, 16000, 4)
                else:
                    f0, vp = C.degrade_pitch(an["f0"], an["voiced_prob"], seed=1)
                    cs = C.extract(z, f0, vp)
                e2 = ev if fn is None else fn(ev, z)
                rx_mode = "always" if (a.phonemes in ("c1-oracle", "c1-ctc") and a.timing == "none") else "auto"
                y = HybridSynth(C6Config(rx_align=rx_mode)).reconstruct(e2, cs, z)
                s_raw.append(stoi(x, z, 16000))
                s_b.append(stoi(x, y, 16000))
                if asr:
                    w_raw.append(wer(text, asr(z)))
                    w_b.append(wer(text, asr(y)))
                if a.wav_dir:
                    import soundfile as sf
                    os.makedirs(a.wav_dir, exist_ok=True)
                    tag = re.sub(r"[^a-z0-9]+", "_", name.lower())
                    sf.write(os.path.join(a.wav_dir, f"{cid}__{tag}__{snr:+.0f}dB.wav"), y, 16000)
            r = {
                "stoi_raw": float(np.mean(s_raw)),
                "stoi_boosted": float(np.mean(s_b)),
            }
            if asr:
                r.update(
                    wer_raw=float(np.mean(w_raw)),
                    wer_boosted=float(np.mean(w_b)),
                )
            report.setdefault(name, {})[snr] = r
            line = f"  {snr:+5.1f} dB  STOI raw {r['stoi_raw']:.3f} boosted {r['stoi_boosted']:.3f}"
            if asr:
                line += f"   WER raw {100 * r['wer_raw']:.1f}% boosted {100 * r['wer_boosted']:.1f}%"
            print(line, flush=True)
    if a.json:
        json.dump(report, open(a.json, "w"), indent=1)
    return report


if __name__ == "__main__":
    main()
