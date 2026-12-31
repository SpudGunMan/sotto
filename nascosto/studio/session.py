"""The studio's workflow without any window: record, encode, send, receive, decode.
SPDX-License-Identifier: MIT

Five takes move through it:

    recorded  --encode-->  marked  --send (PTT + play)-->  the air
    the air   --receive-->  received  --decode-->  synth (the synthesizer alone) and boosted

Methods that take time (encode, decode, send) block; the window runs them in worker threads. log()
messages go to on_log. Every transmission is appended to txlog.csv in the data folder (UTC time,
frequency, mode, seconds).
"""
from __future__ import annotations

import csv
import datetime as dt
import os
import threading
import time
from dataclasses import dataclass, field
from typing import Callable

import numpy as np

from . import SAMPLE_RATE_HZ
from .audio import AudioBackend, Capture, Playback, make_backend
from .codec import CodecError, DecodeResult, EncodeResult, make_codec
from .config import Settings, data_dir
from .ptt import NullPtt, Ptt, PttError, check_frequency, make_ptt
from .take import Take

TAKES = (
    "recorded",
    "marked",
    "received",
    "synth",
    "boosted",
)


class SendRefused(RuntimeError):
    pass


@dataclass
class SendReport:
    started_utc: str = ""
    seconds: float = 0.0
    frequency_hz: float | None = None
    mode: str | None = None
    keyed: bool = False
    watchdog_fired: bool = False
    stopped: bool = False
    warnings: list[str] = field(default_factory=list)
    rx_starts_at_s: float | None = None


class Session:
    def __init__(self, settings: Settings | None = None, backend: AudioBackend | None = None,
                 ptt: Ptt | None = None, codec=None, on_log: Callable[[str], None] | None = None,
                 realtime: bool = True, txlog_path: str | None = None):
        self.settings = settings or Settings()
        self.on_log = on_log
        self.realtime = realtime
        self.takes: dict[str, Take | None] = {k: None for k in TAKES}
        self.last_encode: EncodeResult | None = None
        self.last_decode: DecodeResult | None = None
        self.rx_starts_at_s = 0.0          # where the message starts in the received take
        self._backend = backend
        self._ptt = ptt
        self._codec = codec
        self._rec: Capture | None = None
        self._rx: Capture | None = None
        self._rx_t0 = 0.0
        self._play: Playback | None = None
        self._send_stop = threading.Event()
        self._sending = threading.Lock()
        self.txlog_path = txlog_path or os.path.join(data_dir(), "txlog.csv")

    # ------------------------------------------------------------ parts
    def log(self, msg: str) -> None:
        if self.on_log is not None:
            self.on_log(msg)

    @property
    def backend(self) -> AudioBackend:
        if self._backend is None:
            self._backend = make_backend(self.settings.audio.backend, self.channel_config, self.realtime)
        return self._backend

    def set_backend(self, backend: AudioBackend | None) -> None:
        if self._backend is not None and self._backend is not backend:
            self._backend.close()
        self._backend = backend

    @property
    def ptt(self) -> Ptt:
        if self._ptt is None:
            self._ptt = make_ptt(self.settings.ptt)
        return self._ptt

    def set_ptt(self, ptt: Ptt | None) -> None:
        if self._ptt is not None and self._ptt is not ptt:
            try:
                self._ptt.close()
            except PttError as e:
                self.log(f"PTT close: {e}")
        self._ptt = ptt

    @property
    def codec(self):
        if self._codec is None:
            self._codec = make_codec(self.settings.codec)
        return self._codec

    def set_codec(self, codec) -> None:
        self._codec = codec

    def channel_config(self):
        """C4 settings for the loopback backend and simulate()."""
        from nascosto.contracts import ChannelConfig
        c = self.settings.channel
        return ChannelConfig(snr_db=float(c.snr_db), cfo_hz=float(c.cfo_hz), filter_preset=c.filter_preset,
                             fading_profile=c.fading_profile, seed=int(c.seed))

    def device(self, kind: str, setting: str):
        return self.backend.find(getattr(self.settings.audio, setting), kind)

    def _report(self, cap: Capture) -> None:
        if cap.error:
            self.log(cap.error)
        if cap.bad_samples:
            self.log(f"warning: {cap.bad_samples} samples from the device weren't numbers, silenced")

    # ------------------------------------------------------------ record (push to record)
    def start_recording(self, on_block=None) -> Capture:
        if self._rec is not None:
            return self._rec
        self._rec = self.backend.capture(self.device("input", "mic"), on_block)
        self.log("recording")
        return self._rec

    @property
    def recording(self) -> bool:
        return self._rec is not None

    def stop_recording(self) -> Take | None:
        if self._rec is None:
            return None
        cap, self._rec = self._rec, None
        pcm = cap.stop()
        self._report(cap)
        if not len(pcm):
            self.log("nothing was recorded")
            return None
        t = Take(pcm, "recorded")
        self.set_take("recorded", t)
        self.log(f"recorded {t.seconds:.1f} s, peak {t.peak:.2f}")
        if t.peak == 0:
            self.log("warning: only silence came in: check the input device and that it isn't muted")
        return t

    def set_take(self, key: str, take: Take | None) -> None:
        if key not in TAKES:
            raise KeyError(key)
        self.takes[key] = take
        if key == "recorded":           # a new voice makes the old encode stale
            self.takes["marked"] = None
            self.last_encode = None
        if key == "received":
            self.takes["synth"] = None
            self.takes["boosted"] = None
            self.last_decode = None

    # ------------------------------------------------------------ encode / decode
    def encode(self, progress=None) -> EncodeResult:
        rec = self.takes["recorded"]
        if rec is None:
            raise CodecError("record or load a take first")
        r = self.codec.encode(rec.pcm, progress)
        self.last_encode = r
        self.takes["marked"] = Take(r.marked, "marked", dict(r.info))
        self.log(summarize(r.info))
        if r.info.get("warning"):
            self.log("warning: " + r.info["warning"])
        return r

    def decode(self, progress=None) -> DecodeResult:
        rx = self.takes["received"]
        if rx is None:
            raise CodecError("receive or load a take first")
        r = self.codec.decode(rx.pcm, progress, starts_at_s=self.rx_starts_at_s)
        self.last_decode = r
        self.takes["synth"] = None if r.synth is None else Take(r.synth, "synth", dict(r.info))
        if r.boosted is not None:
            self.takes["boosted"] = Take(r.boosted, "boosted", dict(r.info))
        self.log(summarize(r.info))
        if r.words:
            self.log("words: " + r.words)
        return r

    def simulate(self) -> Take:
        """The marked take through C4 at once (no audio devices), as the received take."""
        m = self.takes["marked"]
        if m is None:
            raise CodecError("encode first")
        from nascosto.c4_channel import HfSsbChannel
        heard = HfSsbChannel(snr_ref="active").apply(m.pcm, self.channel_config())
        c = self.settings.channel
        t = Take(heard, "received", {"simulated": True, "snr_db": c.snr_db, "cfo_hz": c.cfo_hz,
                                     "filter": c.filter_preset, "fading": c.fading_profile})
        self.set_take("received", t)
        self.rx_starts_at_s = 0.0
        self.log(f"simulated channel: {c.snr_db:g} dB, {c.cfo_hz:+g} Hz, {c.filter_preset}, {c.fading_profile}")
        return t

    # ------------------------------------------------------------ playback for review
    def play(self, key: str, on_done=None) -> Playback:
        t = self.takes[key]
        if t is None:
            raise CodecError(f"no {key} take")
        self.stop_playback()
        pcm = t.pcm
        if t.peak > 1.0:                 # review a clipping take (C6 can overshoot) without the harshness
            pcm = pcm * np.float32(0.98 / t.peak)
        self._play = self.backend.play(self.device("output", "monitor_out"), pcm,
                                       self.settings.audio.monitor_gain_db)
        if on_done is not None:
            threading.Thread(target=lambda p=self._play: (p.wait(), on_done()), daemon=True).start()
        return self._play

    def stop_playback(self) -> None:
        if self._play is not None:
            self._play.stop()
            self._play = None

    # ------------------------------------------------------------ receive
    def start_rx(self, on_block=None) -> Capture:
        if self._rx is None:
            self._rx = self.backend.capture(self.device("input", "rx_in"), on_block)
            self._rx_t0 = time.monotonic()
            self.log("receiving")
        return self._rx

    @property
    def receiving(self) -> bool:
        return self._rx is not None

    def stop_rx(self, starts_at_s: float | None = None) -> Take | None:
        if self._rx is None:
            return None
        cap, self._rx = self._rx, None
        pcm = cap.stop()
        self._report(cap)
        if not len(pcm):
            self.log("nothing was received")
            return None
        t = Take(pcm, "received")
        self.set_take("received", t)
        self.rx_starts_at_s = float(starts_at_s or 0.0)
        self.log(f"received {t.seconds:.1f} s, peak {t.peak:.2f}")
        if t.peak == 0:
            self.log("warning: only silence came in: check the input device and that it isn't muted")
        return t

    # ------------------------------------------------------------ send
    def preflight(self) -> SendReport:
        """What a send would do, and whether it's allowed. Raises SendRefused."""
        rep = SendReport()
        if self.takes["marked"] is None:
            raise SendRefused("encode a take first")
        ps = self.settings.ptt
        if isinstance(self.ptt, NullPtt):
            rep.warnings.append("no radio control: key the radio yourself (or use VOX)")
            return rep
        if not ps.tx_enabled:
            raise SendRefused("transmit is switched off: tick 'Transmit enabled' first")
        rep.frequency_hz = self.ptt.frequency_hz()
        rep.mode = self.ptt.mode()
        try:
            w = check_frequency(rep.frequency_hz, ps.allow_any_frequency)
        except PttError as e:
            raise SendRefused(str(e)) from e
        if w:
            rep.warnings.append(w)
        if self.takes["marked"].seconds + (ps.lead_in_ms + ps.tail_ms) / 1000 > ps.max_tx_s:
            raise SendRefused(f"the take is longer than the {ps.max_tx_s:g} s transmit limit")
        return rep

    def stop_send(self) -> None:
        self._send_stop.set()

    def send(self, on_state: Callable[[str], None] | None = None) -> SendReport:
        """Key, wait lead_in, play the marked take to tx_out, wait tail, unkey. A watchdog unkeys at
        max_tx_s and stop_send() cuts it short; unkey always runs. With capture_rx_during_send the
        rx_in device records from before keying to after unkeying, and becomes the received take."""
        if not self._sending.acquire(blocking=False):
            raise SendRefused("already sending")
        try:
            return self._send(on_state or (lambda s: None))
        finally:
            self._sending.release()

    def _send(self, state: Callable[[str], None]) -> SendReport:
        rep = self.preflight()
        for w in rep.warnings:
            self.log("warning: " + w)
        ps = self.settings.ptt
        marked = self.takes["marked"]
        assert marked is not None
        self._send_stop.clear()
        capture = self.settings.capture_rx_during_send
        if capture:
            self.stop_rx()
            self.start_rx()
            time.sleep(0.2 if self.realtime else 0.0)
        cap_t0 = self._rx_t0
        rep.started_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        fired = threading.Event()
        keyed_at = time.monotonic()

        def watchdog():
            fired.set()
            self._send_stop.set()
            self.log(f"watchdog: {ps.max_tx_s:g} s reached, unkeying")
            try:
                if self._play is not None:
                    self._play.stop()
            finally:
                self._safe_unkey()

        dog = threading.Timer(ps.max_tx_s, watchdog)
        play: Playback | None = None
        try:
            state("keying")
            self.ptt.key()
            rep.keyed = True
            keyed_at = time.monotonic()
            dog.start()
            self.log("keyed" + (f" on {rep.frequency_hz / 1e6:.4f} MHz" if rep.frequency_hz else ""))
            if self._wait(ps.lead_in_ms / 1000):
                state("sending")
                play_t0 = time.monotonic()
                play = self.backend.play(self.device("output", "tx_out"), marked.pcm, self.settings.audio.tx_gain_db)
                self._play = play
                rep.rx_starts_at_s = max(0.0, play_t0 - cap_t0 + getattr(play, "offset_s", 0.0)) if capture else None
                while not play.wait(0.05):
                    if self._send_stop.is_set():
                        play.stop()
                        break
                if play.error:
                    self.log(play.error)
                self._wait(ps.tail_ms / 1000)
        finally:
            dog.cancel()
            state("unkeying")
            if rep.keyed:
                self._safe_unkey()
            rep.seconds = round(time.monotonic() - keyed_at, 2) if rep.keyed else 0.0
            rep.watchdog_fired = fired.is_set()
            rep.stopped = self._send_stop.is_set() and not fired.is_set()
            self._play = None
            self._log_tx(rep)
            state("idle")
        if capture:
            time.sleep(0.5 if self.realtime else 0.0)
            self.stop_rx(rep.rx_starts_at_s)
        self.log(f"sent {rep.seconds:.1f} s" + (" (stopped)" if rep.stopped else "")
                 + (" (watchdog)" if rep.watchdog_fired else ""))
        return rep

    def _wait(self, seconds: float) -> bool:
        """Sleep unless stopped; False if stopped."""
        if not self.realtime:
            return not self._send_stop.is_set()
        return not self._send_stop.wait(seconds)

    def _safe_unkey(self) -> None:
        for attempt in range(3):
            try:
                self.ptt.unkey()
                self.log("unkeyed")
                return
            except PttError as e:
                self.log(f"unkey failed ({attempt + 1}/3): {e}")
                time.sleep(0.2)
        self.log("COULD NOT CONFIRM UNKEY: check the radio now")

    def _log_tx(self, rep: SendReport) -> None:
        if not rep.keyed:
            return
        try:
            os.makedirs(os.path.dirname(self.txlog_path), exist_ok=True)
            new = not os.path.exists(self.txlog_path)
            with open(self.txlog_path, "a", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                if new:
                    w.writerow(["utc", "frequency_hz", "mode", "seconds", "ptt", "watchdog", "stopped"])
                w.writerow([rep.started_utc, int(rep.frequency_hz) if rep.frequency_hz else "", rep.mode or "", rep.seconds,
                            self.ptt.name, int(rep.watchdog_fired), int(rep.stopped)])
        except OSError as e:
            self.log(f"tx log: {e}")

    # ------------------------------------------------------------ files
    def save_take(self, key: str, path: str) -> None:
        t = self.takes[key]
        if t is None:
            raise CodecError(f"no {key} take")
        t.save_wav(path)
        self.log(f"saved {key} to {path}")

    def load_take(self, key: str, path: str) -> Take:
        t = Take.load(path, key)
        self.set_take(key, t)
        if key == "received":
            self.rx_starts_at_s = 0.0
        self.log(f"loaded {key}: {t.seconds:.1f} s")
        return t

    def close(self) -> None:
        self.stop_playback()
        if self._rec is not None:
            self._rec.stop()
            self._rec = None
        if self._rx is not None:
            self._rx.stop()
            self._rx = None
        self.set_ptt(None)
        self.set_backend(None)


def summarize(info: dict) -> str:
    """One line for the log from an encode or decode info dict."""
    keys = (
        "codec",
        "phonemes",
        "mode",
        "blocks",
        "blocks_room",
        "packets_sent",
        "packets_wanted",
        "blocks_dropped",
        "payload_bytes",
        "bit_rate",
        "bit_rate_bps",
        "blocks_ok",
        "blocks_expected",
        "pattern_ok",
        "gaps",
        "locked",
        "df_hz",
        "snr_db",
        "snr_db_median",
        "starts_at_s",
        "encode_s",
        "decode_s",
    )
    parts = []
    for k in keys:
        if k in info and info[k] is not None:
            v = info[k]
            if isinstance(v, float):
                v = f"{v:.1f}"
            parts.append(f"{k}={v}")
    return " ".join(parts)


def seconds(pcm: np.ndarray) -> float:
    return len(pcm) / SAMPLE_RATE_HZ
