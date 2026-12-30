"""Studio core without Qt or DSP: takes, settings, push to talk, PipeWire plumbing, the session.
SPDX-License-Identifier: MIT"""
from __future__ import annotations

import json
import os
import shutil
import socket
import subprocess
import threading
import time

import numpy as np
import pytest

from nascosto.studio import config as C
from nascosto.studio.audio import LoopbackBackend
from nascosto.studio.audio.base import AudioBackend, Capture, Device, Playback
from nascosto.studio.audio.pipewire import PipeWireBackend, _WavSkipper, parse_dump
from nascosto.studio.codec import PassthroughCodec, speech_span_ms
from nascosto.studio.ptt import (
    BandRefused,
    PttError,
    RigctlNetPtt,
    check_frequency,
)
from nascosto.studio.session import SendRefused, Session
from nascosto.studio.take import Take, envelope

SR = 16000


def tone(seconds=1.0, f=440.0, amp=0.5):
    t = np.arange(int(seconds * SR)) / SR
    return (amp * np.sin(2 * np.pi * f * t)).astype(np.float32)


# ---------------------------------------------------------------- takes and settings

def test_take_wav_round_trip(tmp_path):
    t = Take(tone(0.5), "x")
    p = str(tmp_path / "x.wav")
    t.save_wav(p)
    back = Take.load(p)
    assert len(back.pcm) == len(t.pcm)
    assert np.max(np.abs(back.pcm - t.pcm)) < 1e-3


def test_envelope_bins():
    lo, hi = envelope(np.array([0, 1, -1, 0.5], np.float32), 2)
    assert list(hi) == [1.0, 0.5]
    assert list(lo) == [0.0, -1.0]
    lo, hi = envelope(np.zeros(3, np.float32), 100)      # more columns than samples
    assert len(lo) == 3


def test_settings_never_save_transmit_enabled(tmp_path):
    s = C.Settings()
    s.ptt.tx_enabled = True
    s.ptt.kind = "rigctl"
    s.channel.snr_db = -3.0
    p = str(tmp_path / "s.json")
    C.save(s, p)
    with open(p) as f:
        assert json.load(f)["ptt"]["tx_enabled"] is False
    back = C.load(p)
    assert back.ptt.kind == "rigctl"
    assert back.channel.snr_db == -3.0
    assert back.ptt.tx_enabled is False


def test_settings_ignore_unknown_and_bad_files(tmp_path):
    p = tmp_path / "s.json"
    p.write_text(json.dumps({"audio": {"backend": "loopback", "nonsense": 1}, "extra": True}))
    assert C.load(str(p)).audio.backend == "loopback"
    p.write_text("{not json")
    assert C.load(str(p)).audio.backend == "pipewire"


def test_speech_span():
    x = np.concatenate([np.zeros(SR), tone(1.0), np.zeros(SR)])
    a, b = speech_span_ms(x)
    assert 950 <= a <= 1050
    assert 1950 <= b <= 2050


# ---------------------------------------------------------------- band guard

@pytest.mark.parametrize("hz", [
    14_250_000,
    7_200_000,
    145_750_000,
    223_440_000,
    440_850_000,
])
def test_band_guard_allows_amateur(hz):
    assert check_frequency(hz) is None


@pytest.mark.parametrize("hz", [
    118_000_000,
    121_500_000,
    136_975_000,
])
def test_band_guard_never_airband(hz):
    with pytest.raises(BandRefused):
        check_frequency(hz, allow_any=True)


def test_band_guard_outside_amateur():
    with pytest.raises(BandRefused):
        check_frequency(162_550_000)
    assert "outside" in check_frequency(162_550_000, allow_any=True)
    assert "unknown" in check_frequency(None)


# ---------------------------------------------------------------- rigctld

class FakeRigctld:
    """Enough of rigctld's line protocol: f, F, m, t, T. Records every command."""

    def __init__(self, refuse_unkey: int = 0):
        self.freq = 14_250_000
        self.ptt = 0
        self.log: list[str] = []
        self.refuse_unkey = refuse_unkey
        self.srv = socket.socket()
        self.srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.srv.bind(("127.0.0.1", 0))
        self.srv.listen(4)
        self.port = self.srv.getsockname()[1]
        threading.Thread(target=self._serve, daemon=True).start()

    def _serve(self):
        while True:
            try:
                c, _ = self.srv.accept()
            except OSError:
                return
            threading.Thread(target=self._client, args=(c,), daemon=True).start()

    def _client(self, c):
        f = c.makefile("rwb", buffering=0)
        for raw in f:
            cmd = raw.decode().strip()
            self.log.append(cmd)
            if cmd == "f":
                out = f"{self.freq}\n"
            elif cmd.startswith("F "):
                self.freq = int(cmd.split()[1])
                out = "RPRT 0\n"
            elif cmd == "m":
                out = "USB\n2400\n"
            elif cmd == "t":
                out = f"{self.ptt}\n"
            elif cmd.startswith("T "):
                v = int(cmd.split()[1])
                if v == 0 and self.refuse_unkey > 0:
                    self.refuse_unkey -= 1
                    out = "RPRT -5\n"
                else:
                    self.ptt = 1 if v else 0
                    out = "RPRT 0\n"
            else:
                out = "RPRT -11\n"
            f.write(out.encode())

    def close(self):
        self.srv.close()


@pytest.fixture
def rig():
    r = FakeRigctld()
    yield r
    r.close()


def test_rigctl_key_unkey_and_reads(rig):
    p = RigctlNetPtt("127.0.0.1", rig.port)
    assert p.frequency_hz() == 14_250_000
    assert p.mode() == "USB 2400 Hz"
    assert p.is_keyed() is False
    p.key()
    assert rig.ptt == 1 and p.is_keyed() is True
    p.unkey()
    assert rig.ptt == 0
    assert "T 1" in rig.log and "T 0" in rig.log
    p.close()


def test_rigctl_unkey_retries(rig):
    rig.refuse_unkey = 2
    p = RigctlNetPtt("127.0.0.1", rig.port)
    p.key()
    p.unkey(tries=3)
    assert rig.ptt == 0
    assert rig.log.count("T 0") == 3


def test_rigctl_unreachable():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    p = RigctlNetPtt("127.0.0.1", port, timeout_s=0.5)
    with pytest.raises(PttError):
        p.key()
    assert p.frequency_hz() is None


@pytest.mark.skipif(shutil.which("rigctld") is None, reason="Hamlib's rigctld isn't installed")
def test_hamlib_dummy_rig():
    """The real rigctld with Hamlib's dummy rig (model 1, PTT by CAT)."""
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    proc = subprocess.Popen(["rigctld", "-m", "1", "-P", "RIG", "-t", str(port)],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        p = RigctlNetPtt("127.0.0.1", port)
        for _ in range(50):
            if p.frequency_hz() is not None:
                break
            time.sleep(0.1)
        assert p.frequency_hz() is not None
        p.key()
        assert p.is_keyed() is True
        p.unkey()
        assert p.is_keyed() is False
        p.close()
    finally:
        proc.terminate()
        proc.wait(5)


# ---------------------------------------------------------------- PipeWire plumbing

DUMP = [
    {"type": "PipeWire:Interface:Node", "info": {"props": {
        "media.class": "Audio/Source", "node.name": "alsa_input.usb-Burr-Brown_USB_Audio_CODEC-00.analog-stereo",
        "node.description": "USB Audio CODEC Analog Stereo", "object.serial": 51}}},
    {"type": "PipeWire:Interface:Node", "info": {"props": {
        "media.class": "Audio/Sink", "node.name": "alsa_output.usb-Burr-Brown_USB_Audio_CODEC-00.analog-stereo",
        "node.description": "USB Audio CODEC Analog Stereo", "object.serial": 52}}},
    {"type": "PipeWire:Interface:Node", "info": {"props": {
        "media.class": "Stream/Output/Audio", "node.name": "firefox"}}},
    {"type": "PipeWire:Interface:Port", "info": {}},
]


def test_parse_dump():
    ins, outs = parse_dump(DUMP)
    assert [d.id for d in outs] == ["alsa_output.usb-Burr-Brown_USB_Audio_CODEC-00.analog-stereo"]
    assert ins[0].id.startswith("alsa_input.usb-Burr-Brown")
    assert ins[1].id == "monitor:" + outs[0].id
    assert ins[1].label.startswith("Monitor of")


def test_pipewire_commands():
    b = PipeWireBackend()
    ins, outs = parse_dump(DUMP)
    rec = b.capture_cmd(ins[0])
    assert rec[:2] == ["pw-cat", "--record"]
    assert rec[rec.index("--rate") + 1] == "16000"
    assert rec[rec.index("--channels") + 1] == "1"
    assert rec[rec.index("--format") + 1] == "f32"
    assert rec[rec.index("--target") + 1] == ins[0].id
    assert rec[-1] == "-"
    mon = b.capture_cmd(ins[1])
    assert mon[mon.index("--target") + 1] == outs[0].id
    assert "stream.capture.sink=true" in mon[mon.index("-P") + 1]
    play = b.play_cmd(outs[0])
    assert play[:2] == ["pw-cat", "--playback"]
    assert "--target" not in b.play_cmd(None)


@pytest.mark.parametrize("has_raw", [
    True,
    False,
])
def test_pw_cat_asked_for_bare_samples(tmp_path, has_raw):
    """PipeWire 1.4's pw-cat writes an AU file to "-" without --raw, and its header read as samples
    holds a NaN. Older ones don't know --raw and refuse it."""
    exe = tmp_path / "pw-cat"
    exe.write_text("#!/bin/sh\necho '  -a, --raw   RAW mode'\n" if has_raw else "#!/bin/sh\necho '  -r, --record'\n")
    exe.chmod(0o755)
    b = PipeWireBackend(pw_cat=str(exe))
    assert ("--raw" in b.capture_cmd(None)) is has_raw
    assert ("--raw" in b.play_cmd(None)) is has_raw


def test_bad_samples_never_reach_a_take():
    cap = Capture()
    cap.push(np.array([0.1, np.nan, np.inf, -0.2], np.float32))
    assert cap.bad_samples == 2
    assert np.allclose(cap.stop(), [0.1, 0, 0, -0.2])
    assert np.isfinite(Take(np.array([np.nan, 1.0])).pcm).all()


def test_wav_header_skipped():
    import struct
    body = np.arange(8, dtype="<f4").tobytes()
    hdr = b"RIFF" + struct.pack("<I", 36 + len(body)) + b"WAVE" + b"fmt " + struct.pack("<I", 16) + bytes(16)
    hdr += b"data" + struct.pack("<I", len(body))
    sk = _WavSkipper()
    out = b"".join(sk.feed(hdr[i:i + 5]) for i in range(0, len(hdr), 5)) + sk.feed(body)
    assert out == body
    sk = _WavSkipper()
    assert sk.feed(body) == body


@pytest.mark.skipif(shutil.which("pw-cat") is None or os.environ.get("NASCOSTO_PIPEWIRE_TEST") != "1",
                    reason="needs a running PipeWire (NASCOSTO_PIPEWIRE_TEST=1)")
def test_pipewire_live_round_trip():
    """Play a tone into the default sink while recording its monitor."""
    b = PipeWireBackend()
    outs = b.outputs()
    assert outs, "no PipeWire sink"
    mon = b.find("monitor:" + outs[0].id, "input")
    cap = b.capture(mon)
    time.sleep(0.3)
    pb = b.play(outs[0], tone(1.0), 0.0)
    pb.wait(5)
    time.sleep(0.3)
    x = cap.stop()
    assert pb.error is None and cap.error is None
    assert cap.bad_samples == 0
    assert len(x) > SR * 0.8
    assert np.max(np.abs(x)) > 0.1


# ---------------------------------------------------------------- session

def loop_session(**kw) -> Session:
    s = C.Settings()
    s.audio.backend = "loopback"
    s.audio.tx_out = "loopback:tx"
    s.audio.rx_in = "loopback:rx"
    for k, v in kw.items():
        obj, attr = k.split("__")
        setattr(getattr(s, obj), attr, v)
    sess = Session(s, codec=PassthroughCodec(), realtime=False)
    sess.set_backend(LoopbackBackend(None, realtime=False))
    return sess


def test_send_through_loopback_captures_received():
    sess = loop_session()
    sess.set_take("recorded", Take(tone(1.0)))
    sess.encode()
    rep = sess.send()
    assert rep.keyed and not rep.watchdog_fired
    rx = sess.takes["received"]
    assert rx is not None
    assert abs(rx.seconds - 1.5) < 0.05          # loopback pads 0.25 s each side
    assert abs(rep.rx_starts_at_s - 0.25) < 0.1
    assert sess.rx_starts_at_s == rep.rx_starts_at_s
    a = int(0.25 * SR)
    assert np.allclose(rx.pcm[a:a + SR], sess.takes["marked"].pcm * 10 ** (-6 / 20), atol=1e-4)


def test_new_recording_makes_encode_stale():
    sess = loop_session()
    sess.set_take("recorded", Take(tone(1.0)))
    sess.encode()
    assert sess.takes["marked"] is not None
    sess.set_take("recorded", Take(tone(0.5)))
    assert sess.takes["marked"] is None


def test_rigctl_send_needs_transmit_enabled(rig, tmp_path):
    sess = loop_session(ptt__kind="rigctl", ptt__port=rig.port)
    sess.txlog_path = str(tmp_path / "txlog.csv")
    sess.set_take("recorded", Take(tone(1.0)))
    sess.encode()
    with pytest.raises(SendRefused, match="switched off"):
        sess.send()
    assert "T 1" not in rig.log
    sess.settings.ptt.tx_enabled = True
    rep = sess.send()
    assert rep.keyed and rep.frequency_hz == 14_250_000
    assert rig.log.count("T 1") == 1
    assert rig.ptt == 0
    with open(sess.txlog_path) as f:
        rows = f.read().splitlines()
    assert rows[0].startswith("utc,frequency_hz")
    assert ",14250000," in rows[1]


def test_rigctl_send_refused_in_airband(rig):
    rig.freq = 121_500_000
    sess = loop_session(ptt__kind="rigctl", ptt__port=rig.port, ptt__tx_enabled=True,
                        ptt__allow_any_frequency=True)
    sess.set_take("recorded", Take(tone(1.0)))
    sess.encode()
    with pytest.raises(SendRefused, match="aviation"):
        sess.send()
    assert "T 1" not in rig.log


def test_send_refuses_take_longer_than_limit(rig):
    sess = loop_session(ptt__kind="rigctl", ptt__port=rig.port, ptt__tx_enabled=True, ptt__max_tx_s=5.0)
    sess.set_take("recorded", Take(tone(6.0)))
    sess.encode()
    with pytest.raises(SendRefused, match="longer"):
        sess.send()
    assert "T 1" not in rig.log


class _StuckPlayback(Playback):
    """A device that never finishes playing."""

    def __init__(self):
        super().__init__(1.0)
        self.stopped = False

    def _halt(self):
        self.stopped = True


class _StuckBackend(AudioBackend):
    name = "stuck"

    def __init__(self):
        self.pb = None

    def inputs(self):
        return [Device("in", "in", "input", "stuck")]

    def outputs(self):
        return [Device("out", "out", "output", "stuck")]

    def capture(self, device, on_block=None):
        return Capture(on_block)

    def play(self, device, pcm, gain_db=0.0):
        self.pb = _StuckPlayback()
        return self.pb


def test_watchdog_unkeys_a_stuck_send(rig):
    s = C.Settings()
    s.ptt.kind = "rigctl"
    s.ptt.port = rig.port
    s.ptt.tx_enabled = True
    s.ptt.max_tx_s = 5.0
    s.ptt.lead_in_ms = 0
    s.ptt.tail_ms = 0
    s.capture_rx_during_send = False
    sess = Session(s, backend=_StuckBackend(), codec=PassthroughCodec(), realtime=True,
                   txlog_path=os.devnull)
    sess.set_take("recorded", Take(tone(0.5)))
    sess.encode()
    s.ptt.max_tx_s = 0.6                          # shorter than the stuck playback, after preflight's length check
    t0 = time.monotonic()
    rep = sess.send()
    assert rep.watchdog_fired
    assert time.monotonic() - t0 < 3.0
    assert sess.backend.pb.stopped
    assert rig.ptt == 0


def test_stop_send_cuts_it_short(rig):
    s = C.Settings()
    s.ptt.kind = "rigctl"
    s.ptt.port = rig.port
    s.ptt.tx_enabled = True
    s.capture_rx_during_send = False
    sess = Session(s, backend=_StuckBackend(), codec=PassthroughCodec(), realtime=True,
                   txlog_path=os.devnull)
    sess.set_take("recorded", Take(tone(0.5)))
    sess.encode()
    threading.Timer(0.5, sess.stop_send).start()
    rep = sess.send()
    assert rep.stopped and not rep.watchdog_fired
    assert rig.ptt == 0


def test_loopback_clip_as_microphone():
    sess = loop_session(audio__mic="loopback:clip:libri_251_m")
    from nascosto.studio.audio import corpus_clips
    if "libri_251_m" not in dict(corpus_clips()):
        pytest.skip("corpus clip missing")
    cap = sess.start_recording()
    for _ in range(200):
        time.sleep(0.01)
        if cap.seconds > 11.0:
            break
    t = sess.stop_recording()
    assert t is not None and t.seconds > 11.0
