"""python -m nascosto.studio [--backend loopback] [--config FILE]   the window
python -m nascosto.studio --selftest [--clip ID] [--snr DB] ...    a headless loopback round trip

SPDX-License-Identifier: MIT"""
from __future__ import annotations

import argparse
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT not in sys.path:                 # tts/ (SottoTTS's symbol table) lives at the repository root
    sys.path.insert(0, ROOT)


def selftest(args) -> int:
    """Record a corpus clip from the loopback 'mic', encode, send through the HF channel with the
    dummy push to talk, receive, decode. Exit 0 when at least one block arrived."""
    from nascosto.studio.audio import LoopbackBackend, corpus_clips
    from nascosto.studio.config import Settings
    from nascosto.studio.session import Session

    s = Settings()
    s.audio.backend = "loopback"
    s.audio.mic = f"loopback:clip:{args.clip}"
    s.audio.tx_out = "loopback:tx"
    s.audio.rx_in = "loopback:rx"
    s.codec.kind = args.codec
    s.codec.phonemes = args.phonemes
    s.codec.synth = not args.no_synth
    if args.phonemes == "text":
        from nascosto.c7_eval.runner import load_texts
        s.codec.text = load_texts().get(args.clip, "")
    s.channel.snr_db = args.snr
    s.channel.cfo_hz = args.cfo
    s.channel.fading_profile = args.fading
    sess = Session(s, realtime=False, on_log=print, txlog_path=os.devnull)
    sess.set_backend(LoopbackBackend(sess.channel_config, realtime=False))
    if args.clip not in dict(corpus_clips()):
        print(f"no clip {args.clip}")
        return 2
    import time
    cap = sess.start_recording()
    last, still = -1.0, 0
    while cap.seconds < args.seconds and still < 10:      # until the clip ends or enough is in
        time.sleep(0.02)
        still = still + 1 if cap.seconds == last else 0
        last = cap.seconds
    sess.stop_recording()
    sess.encode(print)
    sess.send(print)
    r = sess.decode(print)
    ok = int(r.info.get("blocks_ok", 0) or 0)
    print(f"selftest: {ok} blocks arrived")
    return 0 if ok > 0 else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python -m nascosto.studio")
    ap.add_argument("--config", help="settings file (default ~/.config/nascosto-studio/settings.json)")
    ap.add_argument("--backend", choices=("pipewire", "loopback", "sounddevice"))
    ap.add_argument("--selftest", action="store_true", help="headless loopback round trip")
    ap.add_argument("--clip", default="libri_251_m")
    ap.add_argument("--seconds", type=float, default=12.0)
    ap.add_argument("--codec", default="auto", choices=("auto", "pipeline", "standin", "passthrough"))
    ap.add_argument("--phonemes", default="text", choices=("text", "c1", "pattern"))
    ap.add_argument("--snr", type=float, default=6.0)
    ap.add_argument("--cfo", type=float, default=20.0)
    ap.add_argument("--fading", default="none")
    ap.add_argument("--no-synth", action="store_true")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest(args)
    from nascosto.studio.gui import run
    return run(args.config, args.backend)


if __name__ == "__main__":
    sys.exit(main())
