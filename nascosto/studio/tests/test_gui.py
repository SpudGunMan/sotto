"""The window, offscreen: it builds, push to record records, Send stays off until transmit is
enabled, and the takes show. Skipped without PySide6. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import threading
import time

import numpy as np
import pytest

pytest.importorskip("PySide6")

from PySide6.QtWidgets import QApplication  # noqa: E402

from nascosto.studio import config as C  # noqa: E402
from nascosto.studio.audio import LoopbackBackend, corpus_clips  # noqa: E402
from nascosto.studio.codec import PassthroughCodec  # noqa: E402
from nascosto.studio.session import Session  # noqa: E402
from nascosto.studio.take import Take  # noqa: E402


@pytest.fixture(scope="module")
def app():
    return QApplication.instance() or QApplication([])


@pytest.fixture
def win(app, tmp_path):
    from nascosto.studio.gui.main_window import MainWindow
    s = C.Settings()
    s.audio.backend = "loopback"
    s.audio.tx_out = "loopback:tx"
    s.audio.rx_in = "loopback:rx"
    s.audio.mic = "loopback:clip:libri_251_m"
    sess = Session(s, codec=PassthroughCodec(), realtime=True)
    sess.set_backend(LoopbackBackend(None, realtime=True))
    w = MainWindow(s, str(tmp_path / "s.json"), session=sess)
    w.show()
    yield w
    w.close()


def pump(app, seconds):
    t = time.monotonic() + seconds
    while time.monotonic() < t:
        app.processEvents()
        time.sleep(0.01)


def wait_for(app, cond, seconds=10.0):
    t = time.monotonic() + seconds
    while time.monotonic() < t:
        app.processEvents()
        if cond():
            return True
        time.sleep(0.01)
    return False


def test_window_builds_with_loopback_devices(win):
    assert win.backend_box.currentData() == "loopback"
    assert win.tx_box.findData("loopback:tx") >= 0
    assert win.rx_box.findData("loopback:rx") >= 0
    assert not win.tx_enabled.isChecked()
    assert not win.encode_btn.isEnabled()


@pytest.mark.skipif("libri_251_m" not in dict(corpus_clips()), reason="corpus clip missing")
def test_hold_to_record(app, win):
    win.rec_btn.pressed.emit()
    pump(app, 0.6)
    assert win.session.recording
    win.rec_btn.released.emit()
    assert not win.session.recording
    t = win.session.takes["recorded"]
    assert t is not None and 0.3 < t.seconds < 2.0
    assert win.encode_btn.isEnabled()


def test_encode_send_loopback_and_decode(app, win):
    win.session.set_take("recorded", Take(0.3 * np.sin(np.arange(16000) / 16000 * 2 * np.pi * 300)))
    win._show_take("recorded")
    win.text_edit.setText("testing one two")
    win.encode_btn.click()
    assert wait_for(app, lambda: win.session.takes["marked"] is not None and "encode" not in win.busy)
    assert win.send_btn.isEnabled()                      # no radio control: Send plays to the transmitter
    win.send()
    assert wait_for(app, lambda: "send" not in win.busy and win.session.takes["received"] is not None, 15)
    heard = win.session.takes["received"].pcm
    onset = int(np.argmax(np.abs(heard) > 0.05)) / 16000
    assert onset > 0.6                                   # 0.2 s capture lead + 0.3 s lead-in + 0.25 s pad
    assert abs(win.starts_at.value() - onset) < 0.15     # wherever it landed, that's where it says
    win.decode()
    assert wait_for(app, lambda: win.session.takes["boosted"] is not None and "decode" not in win.busy)


def test_send_needs_transmit_enabled_with_rigctl(app, win):
    win.session.set_take("recorded", Take(np.zeros(16000, np.float32)))
    win.session.encode()
    win._show_take("marked")
    win.ptt_kind.setCurrentIndex(win.ptt_kind.findData("rigctl"))
    assert not win.send_btn.isEnabled()
    assert "off" in win.send_btn.text()
    win.tx_enabled.setChecked(True)
    assert win.send_btn.isEnabled()
    assert "keys the radio" in win.send_btn.text()


def test_encode_without_words_says_so(app, win, capsys):
    win.session.set_take("recorded", Take(np.full(16000, 0.1, np.float32)))
    win._show_take("recorded")
    win.encode_btn.click()
    assert "type what you said" in win.rows["recorded"].info.text()
    assert "type what you said" in capsys.readouterr().err
    assert win.session.takes["marked"] is None


def test_failed_encode_shows_beside_the_take(app, win, monkeypatch):
    def broken(*_, **__):
        raise ImportError("no module named something")
    monkeypatch.setattr(win.session.codec, "encode", broken)
    win.session.set_take("recorded", Take(np.full(16000, 0.1, np.float32)))
    win._show_take("recorded")
    win.text_edit.setText("hello")
    win.encode_btn.click()
    assert win.encode_btn.text() == "Encoding…"
    assert wait_for(app, lambda: "encode" not in win.busy)
    assert "no module named something" in win.rows["recorded"].info.text()
    assert win.encode_btn.isEnabled()


def test_get_recognizer_switches_to_it(app, win, monkeypatch, tmp_path):
    from nascosto.studio import recognizer as R
    folder = tmp_path / "zipa"

    def fetch(_folder, progress, _cancel):
        progress("downloading the model, 40%")
        folder.mkdir()
        (folder / "model.int8.onnx").touch()
        (folder / "tokens.txt").touch()
        return str(folder)
    monkeypatch.setattr(R, "PHONE_PACKAGES", {})
    monkeypatch.setattr(R, "get_recognizer", fetch)
    assert win.get_btn.isVisible()
    win.phon_box.setCurrentIndex(win.phon_box.findData("c1"))
    win.session.set_take("recorded", Take(np.full(16000, 0.1, np.float32)))
    win._show_take("recorded")
    win.encode_btn.click()
    assert "Get the recognizer" in win.rows["recorded"].info.text()
    win.phon_box.setCurrentIndex(win.phon_box.findData("text"))
    win.get_btn.click()
    assert wait_for(app, lambda: "recognizer" not in win.busy)
    assert win.s.codec.phonemes == "c1" and win.s.codec.c1_model_dir == str(folder)
    assert not win.get_btn.isVisible() and not win.text_edit.isEnabled()


def test_get_recognizer_cancels(app, win, monkeypatch):
    from nascosto.studio import recognizer as R

    def fetch(_folder, _progress, cancel):
        assert cancel.wait(10)
        raise R.Cancelled
    monkeypatch.setattr(R, "get_recognizer", fetch)
    win.get_btn.click()
    win.get_btn.click()
    assert wait_for(app, lambda: "recognizer" not in win.busy)
    assert "cancelled" in win.rows["recorded"].info.text()
    assert win.get_btn.text() == "Get the recognizer" and win.s.codec.phonemes == "text"


def test_decode_button_fills_left_to_right(app, win, monkeypatch):
    go = threading.Event()
    real = win.session.codec.decode

    def slow(*a, **k):
        assert go.wait(10)
        r = real(*a, **k)
        r.info["blocks_ok"] = 1
        return r
    monkeypatch.setattr(win.session.codec, "decode", slow)
    win.session.set_take("received", Take(np.full(16000, 0.1, np.float32)))
    win._show_take("received")
    win.s.decode_pace = 0.2                              # expects 0.86 s
    width = win.decode_btn.width()
    win.decode_btn.click()
    seen = []
    for _ in range(4):
        pump(app, 0.12)
        seen.append(win.decode_btn.fraction)
    assert seen == sorted(seen) and 0 < seen[0] < seen[-1] < 1
    assert win.decode_btn.text().startswith("Decoding…") and win.decode_btn.width() == width
    img = win.decode_btn.grab().toImage()
    full = win.decode_btn.color
    y = img.height() // 4                                # above the text

    def filled(x):
        return img.pixelColor(int(x * img.width()), y) == full
    assert filled(0.1) and not filled(0.95)
    go.set()
    assert wait_for(app, lambda: "decode" not in win.busy)
    assert win.decode_btn.fraction is None and win.decode_btn.text() == "Decode ▸"
    assert 0.05 < win.s.decode_pace < 1.0 and win.s.decode_pace != 0.2      # learned for next time


def decoding(app, win, monkeypatch, go):
    """A decode under way that finishes when go is set."""
    from nascosto.studio.codec import DecodeResult

    def slow(*_, **__):
        while not go.is_set():
            try:
                time.sleep(0.01)
            except Exception:                            # what a careless handler in the decoder would do
                pass
        return DecodeResult(np.full(16000, 0.4, np.float32), info={"blocks_ok": 1})
    monkeypatch.setattr(win.session.codec, "decode", slow)
    win.session.set_take("received", Take(np.full(16000, 0.1, np.float32)))
    win.session.takes["boosted"] = Take(np.full(16000, 0.2, np.float32))
    win._show_take("received")
    win.decode_btn.click()
    pump(app, 0.1)
    assert win._cancel_box is None and win.decode_btn.isEnabled()
    win.decode_btn.click()
    assert win._cancel_box.isVisible()


def test_cancel_decoding(app, win, monkeypatch):
    go = threading.Event()
    decoding(app, win, monkeypatch, go)
    pace = win.s.decode_pace
    box = win._cancel_box
    assert box.defaultButton().text() == "Keep decoding"
    box.defaultButton().click()
    pump(app, 0.1)
    assert win._cancel_box is None and "decode" in win.busy          # said no: still going
    win.decode_btn.click()
    next(b for b in win._cancel_box.buttons() if b.text() == "Cancel decoding").click()
    assert wait_for(app, lambda: "decode" not in win.busy, 2)        # go was never set: it really stopped
    assert win.decode_btn.text() == "Decode ▸" and win.decode_btn.isEnabled()
    assert "decoding cancelled" in win.log.toPlainText() and "failed" not in win.log.toPlainText()
    assert win.session.takes["boosted"].peak == pytest.approx(0.2) and win.s.decode_pace == pace
    go.set()
    win.decode_btn.click()                                           # and it can go again
    assert wait_for(app, lambda: "decode" not in win.busy)
    assert win.session.takes["boosted"].peak == pytest.approx(0.4)


def test_question_closes_when_decoding_finishes_first(app, win, monkeypatch):
    go = threading.Event()
    decoding(app, win, monkeypatch, go)
    go.set()
    assert wait_for(app, lambda: "decode" not in win.busy)
    assert win._cancel_box is None
    assert win.session.takes["boosted"].peak == pytest.approx(0.4)


def test_closing_the_window_stops_decoding(app, win, monkeypatch):
    decoding(app, win, monkeypatch, threading.Event())
    t = time.monotonic()
    win.close()
    assert time.monotonic() - t < 2


def test_expected_fraction_never_claims_done():
    from nascosto.studio.gui.progress_button import expected_fraction
    f = [expected_fraction(t, 10.0) for t in range(0, 200)]
    assert f[0] == 0 and abs(f[5] - 0.45) < 1e-9 and f == sorted(f) and f[-1] < 1


def test_takes_scroll_on_a_short_window(app, win):
    win.resize(1000, 420)
    pump(app, 0.1)
    assert win.height() == 420                           # nothing keeps it taller
    bar = win.scroll.verticalScrollBar()
    assert bar.maximum() > 0 and bar.value() == 0
    assert win.scroll.horizontalScrollBar().maximum() == 0
    assert win.rec_btn.visibleRegion().boundingRect().height() == win.rec_btn.height()
    win._show_problem("boosted", "look here")
    pump(app, 0.1)
    assert bar.value() == bar.maximum()
    win.resize(1000, 1200)
    pump(app, 0.1)
    assert bar.maximum() == 0                            # they all fit, the log takes the rest


def test_wheel_scrolls_past_number_boxes(app, win):
    from PySide6.QtCore import QPoint
    from PySide6.QtTest import QTest
    win.resize(1000, 420)
    pump(app, 0.1)
    win.scroll.ensureWidgetVisible(win.starts_at)
    win.starts_at.setValue(3.0)
    win.starts_at.clearFocus()
    before = win.scroll.verticalScrollBar().value()
    at = win.starts_at.mapTo(win, QPoint(5, 5))
    QTest.wheelEvent(win.windowHandle(), at, QPoint(0, -120))     # through the window, as a mouse's would come
    pump(app, 0.1)
    assert win.starts_at.value() == 3.0
    assert win.scroll.verticalScrollBar().value() > before


def test_compression_switch(win):
    assert win.prep_box.isChecked()
    win.prep_box.setChecked(False)
    assert win.session.settings.codec.prep is False
    win.prep_box.setChecked(True)
    assert win.session.settings.codec.prep is True


def test_get_the_voice(app, win, monkeypatch):
    from nascosto.studio import voice as V
    assert win.voice_btn.isVisibleTo(win) and win.voice_btn.text() == "Get the voice"
    stopped, here = [], []

    def slow(progress, cancel):
        progress("downloading the voice, 5%")
        cancel.wait(5)
        stopped.append(True)
        raise V.R.Cancelled
    monkeypatch.setattr(V, "get_voice", slow)
    win.voice_btn.click()
    assert wait_for(app, lambda: "5%" in win.rows["synth"].info.text())
    assert win.voice_btn.text() == "Cancel download"
    win.voice_btn.click()
    assert wait_for(app, lambda: "voice" not in win.busy) and stopped
    assert "cancelled" in win.rows["synth"].info.text()

    monkeypatch.setattr(V, "get_voice", lambda progress, cancel: here.append(1) or "/voice")
    monkeypatch.setattr(V, "ready", lambda: bool(here))
    win.neural_box.setChecked(False)
    win.voice_btn.click()
    assert wait_for(app, lambda: "voice" not in win.busy)
    assert not win.voice_btn.isVisibleTo(win) and win.session.settings.codec.neural
    assert "ready" in win.rows["synth"].info.text()


def test_synthesizer_and_boosted_are_separate_takes(app, win, monkeypatch):
    from nascosto.studio.codec import DecodeResult
    got = [
        DecodeResult(np.full(16000, 0.2, np.float32), info={"spoken": False, "whole": True}, synth=np.full(16000, 0.4, np.float32)),
        DecodeResult(np.full(16000, 0.2, np.float32), info={"spoken": False, "whole": False}),
    ]
    monkeypatch.setattr(win.session.codec, "decode", lambda *_, **__: got.pop(0))
    win.session.set_take("received", Take(np.full(16000, 0.2, np.float32)))
    win._show_take("received")
    win.decode_btn.click()
    assert wait_for(app, lambda: "decode" not in win.busy)
    assert win.session.takes["synth"].peak == pytest.approx(0.4) and win.session.takes["boosted"].peak == pytest.approx(0.2)
    assert len(win.rows["synth"].wave.pcm) == 16000
    assert "strong enough" in win.rows["boosted"].info.text()
    win.decode_btn.click()                               # a second decode with nothing to say clears the first's
    assert wait_for(app, lambda: "decode" not in win.busy)
    assert win.session.takes["synth"] is None and not len(win.rows["synth"].wave.pcm)
    assert "didn't arrive" in win.rows["synth"].info.text()


def test_waveform_survives_bad_samples(app):
    from nascosto.studio.gui.waveform import WaveformView
    w = WaveformView()
    w.resize(200, 80)
    w.set_pcm(np.array([0.1, np.nan, np.inf, -0.2] * 100, np.float32))
    assert not w.grab().isNull()
    assert np.isfinite(w.pcm).all()


def test_settings_saved_without_transmit(app, win, tmp_path):
    win.tx_enabled.setChecked(True)
    win.snr.setValue(-2.0)
    back = C.load(str(tmp_path / "s.json"))
    assert back.channel.snr_db == -2.0
    assert back.ptt.tx_enabled is False
