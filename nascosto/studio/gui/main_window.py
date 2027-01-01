"""Nascosto Studio's main window. SPDX-License-Identifier: MIT

Left: settings tabs (Audio, Radio, Codec, Channel). Right, top to bottom, the takes, each with
its waveform and the step that makes the next one:

    Recorded  [hold to record]  -> Encode
    Marked                      -> Send (keys the radio) / Simulate
    Received  [receive]         -> Decode
    Synthetic voice only, and Boosted

Space held anywhere outside a text box records too. Slow steps run in a worker thread; the log at
the bottom says what happened.
"""
from __future__ import annotations

import ctypes
import sys
import threading
import time
import traceback
from typing import Callable

from PySide6.QtCore import QEvent, QObject, QRunnable, Qt, QThreadPool, QTimer, Signal, Slot
from PySide6.QtGui import QFont, QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QAbstractSpinBox,
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPlainTextEdit,
    QProgressBar,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QSpinBox,
    QSplitter,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from .. import config as C
from .. import recognizer as R
from .. import voice as V
from ..audio import available_backends, make_backend
from ..codec import CODECS, CodecError
from ..ptt import NullPtt, PttError, make_ptt
from ..session import Session, SendRefused
from .progress_button import ProgressButton, expected_fraction
from .waveform import WaveformView

FILTERS = (
    "ssb_crystal8",
    "ssb_dsp",
    "none",
)
FADINGS = (
    "none",
    "watterson_good",
    "watterson_mod",
    "watterson_poor",
)
PHONEME_SOURCES = (
    ("text", "Typed words (what you said)"),
    ("c1", "C1's recognizer (hears the words)"),
    ("pattern", "Test pattern (link check, stand-in only)"),
)
STEP_ROW = {                             # where a step's failure shows
    "encode": "recorded",
    "decode": "received",
    "send": "marked",
    "recognizer": "recorded",
    "voice": "synth",
}
RESULT_ROW = {                           # where its result shows
    "encode": "marked",
    "send": "received",
    "decode": "boosted",
}
COLORS = {
    "recorded": "#3d8fe0",
    "marked": "#d08a2c",
    "received": "#4fb36a",
    "synth": "#d0609a",
    "boosted": "#b56be0",
}


class _Signals(QObject):
    done = Signal(object)
    failed = Signal(str)
    progress = Signal(str)
    stopped = Signal()


class Stopped(BaseException):
    """Raised inside a job that stop() ends. Not an Exception, so no handler on the way swallows it."""


class Job(QRunnable):
    """fn(progress) in the thread pool; done/failed come back on the GUI thread.

    With prepare, the job can be stopped: stop() raises Stopped in its thread, which takes hold at the
    next step of Python there, so fn needs no checks of its own. prepare() runs first and is never cut
    short: it is for imports, which can't be tried again once they've been cut in the middle."""

    def __init__(self, fn: Callable, on_done=None, on_fail=None, on_progress=None, prepare: Callable | None = None,
                 on_stopped=None):
        super().__init__()
        self.fn, self.prepare = fn, prepare
        self._lock = threading.Lock()
        self._thread: int | None = None          # while stop() may raise there
        self._stop = False
        self.sig = _Signals()
        if on_stopped:
            self.sig.stopped.connect(on_stopped)
        if on_done:
            self.sig.done.connect(on_done)
        if on_fail:
            self.sig.failed.connect(on_fail)
        if on_progress:
            self.sig.progress.connect(on_progress)

    def stop(self) -> None:
        with self._lock:
            if self._stop or self.prepare is None:
                return
            self._stop = True
            if self._thread is not None:
                ctypes.pythonapi.PyThreadState_SetAsyncExc(ctypes.c_ulong(self._thread), ctypes.py_object(Stopped))

    def _work(self):
        if self.prepare is None:
            return self.fn(self.sig.progress.emit)
        self.prepare()
        with self._lock:
            if self._stop:
                raise Stopped
            self._thread = threading.get_ident()
        try:
            return self.fn(self.sig.progress.emit)
        finally:
            with self._lock:
                self._thread = None
            if self._stop:                       # let it land here, whatever fn was doing or raising
                for _ in range(100):
                    time.sleep(0)
                raise Stopped

    @Slot()
    def run(self):
        try:
            r = self._work()
        except Stopped:
            self.sig.stopped.emit()
        except (CodecError, SendRefused, PttError, ValueError, RuntimeError, OSError) as e:
            self.sig.failed.emit(f"{type(e).__name__}: {e}")
        except Exception as e:  # anything else: keep the window alive, show the trace
            self.sig.failed.emit(f"{type(e).__name__}: {e}\n{traceback.format_exc(limit=4)}")
        else:
            self.sig.done.emit(r)


class TakeRow(QGroupBox):
    def __init__(self, key: str, title: str, parent=None):
        super().__init__(title, parent)
        self.key = key
        self.wave = WaveformView(COLORS[key])
        self.info = QLabel("")
        self.info.setWordWrap(True)
        self.info.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.play = QPushButton("Play")
        self.save = QPushButton("Save…")
        self.load = QPushButton("Load…")
        for b in (self.play, self.save, self.load):
            b.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.actions = QHBoxLayout()
        under = QHBoxLayout()
        under.addWidget(self.info, 1)
        for b in (self.play, self.save, self.load):
            under.addWidget(b, 0, Qt.AlignmentFlag.AlignTop)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(8, 4, 8, 6)
        lay.setSpacing(4)
        lay.addWidget(self.wave)
        lay.addLayout(under)
        lay.addLayout(self.actions)


class VScroll(QScrollArea):
    """Scrolls `inner` up and down. It asks for all of inner's height, and takes less when there is less."""

    def __init__(self, inner: QWidget, parent=None):
        super().__init__(parent)
        self.setFrameShape(QScrollArea.Shape.NoFrame)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setWidgetResizable(True)
        self.setWidget(inner)
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        self.setMinimumHeight(120)
        inner.installEventFilter(self)

    def _bar(self) -> int:
        return self.verticalScrollBar().sizeHint().width()

    def sizeHint(self):
        inner = self.widget()
        h = inner.minimumSizeHint()
        if inner.hasHeightForWidth():            # wrapped lines under a take make it taller
            h.setHeight(max(h.height(), inner.heightForWidth(self.viewport().width())))
        h.setWidth(h.width() + self._bar())
        return h

    def minimumSizeHint(self):
        h = super().minimumSizeHint()
        h.setWidth(self.widget().minimumSizeHint().width() + self._bar())
        return h

    def eventFilter(self, obj, ev):
        if ev.type() == QEvent.Type.LayoutRequest:
            self.updateGeometry()
        return super().eventFilter(obj, ev)

    def resizeEvent(self, ev):
        super().resizeEvent(ev)
        self.updateGeometry()


class Bridge(QObject):
    """Session log lines from any thread to the GUI thread."""
    line = Signal(str)


class MainWindow(QMainWindow):
    def __init__(self, settings: C.Settings | None = None, settings_path: str | None = None,
                 session: Session | None = None):
        super().__init__()
        self.setWindowTitle("Nascosto Studio")
        self.settings_path = settings_path
        self.s = settings or C.load(settings_path)
        self.bridge = Bridge()
        self.bridge.line.connect(self._append_log)
        self.session = session or Session(self.s, on_log=self.bridge.line.emit)
        if session is not None:
            self.s = session.settings
            session.on_log = self.bridge.line.emit
        self.pool = QThreadPool.globalInstance()
        self.busy: set[str] = set()
        self._jobs: list[Job] = []
        self._decode_job: Job | None = None
        self._cancel_box: QMessageBox | None = None
        self._decode_t0 = 0.0
        self._decode_guess_s = 1.0               # how long decoding this take should take at pace 1
        self._cancel_get = threading.Event()
        self._have_recognizer = False
        self._cancel_voice = threading.Event()
        self._have_voice = False
        self._rec_cap = None
        self._rx_cap = None
        self._play_key: str | None = None
        self._play_obj = None
        self._loading = True
        self._build()
        for box in self.findChildren(QAbstractSpinBox) + self.findChildren(QComboBox):
            box.setFocusPolicy(Qt.FocusPolicy.StrongFocus)      # not by the wheel: see QApplicationFilter
        self._load_settings_into_widgets()
        self._loading = False
        self._check_recognizer()
        self._apply_backend()
        self._apply_ptt()
        self._refresh_buttons()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._tick)
        self.timer.start(50)
        self.rig_timer = QTimer(self)
        self.rig_timer.timeout.connect(self._poll_rig)
        self.rig_timer.start(3000)
        QApplicationFilter.install(self)

    # ================================================================ layout
    def _build(self):
        root = QSplitter(Qt.Orientation.Horizontal)
        self.setCentralWidget(root)
        root.addWidget(self._build_settings())
        right = QWidget()
        rl = QVBoxLayout(right)
        rl.addLayout(self._build_record_bar())
        stack = QWidget()
        sl = QVBoxLayout(stack)
        sl.setContentsMargins(0, 0, 0, 0)
        self.rows = {
            "recorded": TakeRow("recorded", "1. Recorded voice"),
            "marked": TakeRow("marked", "2. Encoded (marked) audio: what goes to the transmitter"),
            "received": TakeRow("received", "3. Received audio"),
            "synth": TakeRow("synth", "4a. Synthetic voice only: rebuilt from the hidden words"),
            "boosted": TakeRow("boosted", "4b. Boosted: the final result"),
        }
        for key, row in self.rows.items():
            row.play.clicked.connect(lambda _=False, k=key: self.toggle_play(k))
            row.save.clicked.connect(lambda _=False, k=key: self.save_take(k))
            row.load.clicked.connect(lambda _=False, k=key: self.load_take(k))
            sl.addWidget(row)
        self.scroll = VScroll(stack)
        rl.addWidget(self.scroll)
        self.rows["marked"].load.setEnabled(False)
        self.rows["synth"].load.setEnabled(False)
        self.rows["boosted"].load.setEnabled(False)

        self.encode_btn = QPushButton("Encode ▸")
        self.encode_btn.clicked.connect(self.encode)
        self.text_edit = QLineEdit()
        self.text_edit.setPlaceholderText("Type what you said, then press Encode")
        self.text_edit.setFocusPolicy(Qt.FocusPolicy.ClickFocus)    # so Space records until it's clicked
        self.text_edit.textChanged.connect(self._text_changed)
        self.text_edit.returnPressed.connect(self.encode)
        self.said_label = QLabel("What you said")
        self.rows["recorded"].actions.addWidget(self.said_label)
        self.rows["recorded"].actions.addWidget(self.text_edit, 1)
        self.rows["recorded"].actions.addWidget(self.encode_btn)
        self.get_btn = QPushButton()
        self.get_btn.setToolTip("Downloads C1's recognizer, which hears the words so you needn't type them: a 132 MB "
                                "model and, if this Python lacks it, sherpa-onnx to run it, all into "
                                + C.data_dir())
        self.get_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.get_btn.clicked.connect(self.get_recognizer)
        self.rows["recorded"].actions.addWidget(self.get_btn)
        self.voice_btn = QPushButton()
        self.voice_btn.setToolTip("Downloads the neural voice, which sounds much more like the talker: 105 MB and, if this "
                                  "Python lacks it, onnxruntime to run it, all into " + C.data_dir())
        self.voice_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.voice_btn.clicked.connect(self.get_voice)
        self.rows["synth"].actions.addStretch(1)
        self.rows["synth"].actions.addWidget(self.voice_btn)

        self.send_btn = QPushButton("Send")
        self.send_btn.clicked.connect(self.send)
        self.stop_send_btn = QPushButton("Stop sending")
        self.stop_send_btn.clicked.connect(self.session.stop_send)
        self.sim_btn = QPushButton("Simulate channel ▸")
        self.sim_btn.setToolTip("Marked audio through the HF channel simulator (Channel tab), straight to Received")
        self.sim_btn.clicked.connect(self.simulate)
        a = self.rows["marked"].actions
        a.addStretch(1)
        a.addWidget(self.sim_btn)
        a.addWidget(self.stop_send_btn)
        a.addWidget(self.send_btn)

        self.rx_btn = QPushButton("Receive")
        self.rx_btn.setCheckable(True)
        self.rx_btn.toggled.connect(self.toggle_rx)
        self.starts_at = QDoubleSpinBox()
        self.starts_at.setRange(0.0, 600.0)
        self.starts_at.setDecimals(2)
        self.starts_at.setSuffix(" s")
        self.starts_at.setToolTip("Where the message starts in the received audio, to within 1 s. "
                                  "Filled in when the take was captured during Send.")
        self.starts_at.valueChanged.connect(lambda v: setattr(self.session, "rx_starts_at_s", float(v)))
        self.starts_at.valueChanged.connect(lambda v: self.rows["received"].wave.set_marker(v))
        self.decode_btn = ProgressButton("Decoding… 99%", COLORS["received"])
        self.decode_btn.setFixedWidth(self.decode_btn.sizeHint().width())      # steady while the percentage counts
        self.decode_btn.setToolTip("Fills as decoding goes on: an estimate from the take's length and the last decode here. "
                                   "Click it while it's decoding to cancel.")
        self.decode_btn.clicked.connect(self.decode)
        a = self.rows["received"].actions
        a.addWidget(self.rx_btn)
        a.addWidget(QLabel("message starts at"))
        a.addWidget(self.starts_at)
        a.addStretch(1)
        a.addWidget(self.decode_btn)

        self.words = QLabel("")
        self.words.setWordWrap(True)
        self.words.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.rows["boosted"].actions.addWidget(self.words, 1)

        self.log = QPlainTextEdit()
        self.log.setReadOnly(True)
        self.log.setMaximumBlockCount(2000)
        self.log.setMinimumHeight(70)
        self.log.setFont(QFont("monospace", 9))
        rl.addWidget(self.log, 1)
        root.addWidget(right)
        root.setStretchFactor(1, 1)
        self.state_label = QLabel("idle")
        self.rig_label = QLabel("")
        self.statusBar().addWidget(self.state_label)
        self.statusBar().addPermanentWidget(self.rig_label)
        QShortcut(QKeySequence("Ctrl+E"), self, activated=self.encode)
        QShortcut(QKeySequence("Ctrl+D"), self, activated=self.decode)
        QShortcut(QKeySequence("Escape"), self, activated=self.escape)

    def _build_record_bar(self):
        lay = QHBoxLayout()
        self.rec_btn = QPushButton("● Hold to record (or hold Space)")
        self.rec_btn.setMinimumHeight(44)
        self.rec_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.rec_btn.pressed.connect(self._rec_pressed)
        self.rec_btn.released.connect(self._rec_released)
        self.level = QProgressBar()
        self.level.setRange(0, 100)
        self.level.setTextVisible(False)
        self.level.setMaximumWidth(220)
        self.level.setToolTip("Input level")
        self.hold_box = QCheckBox("hold")
        self.hold_box.setToolTip("Checked: record while held. Unchecked: click to start, click to stop.")
        self.hold_box.toggled.connect(lambda v: self._set("hold_to_record", v))
        lay.addWidget(self.rec_btn, 1)
        lay.addWidget(self.hold_box)
        lay.addWidget(QLabel("level"))
        lay.addWidget(self.level)
        return lay

    def _build_settings(self):
        tabs = QTabWidget()
        tabs.setMinimumWidth(330)
        for page, name in (
            (self._tab_audio(), "Audio"),
            (self._tab_radio(), "Radio"),
            (self._tab_codec(), "Codec"),
            (self._tab_channel(), "Channel"),
        ):
            tabs.addTab(VScroll(page), name)     # so a tall tab doesn't keep the window tall
        return tabs

    def _tab_audio(self):
        w = QWidget()
        f = QFormLayout(w)
        self.backend_box = QComboBox()
        for b in available_backends():
            self.backend_box.addItem(b, b)
        self.backend_box.currentIndexChanged.connect(self._backend_changed)
        self.mic_box = QComboBox()
        self.tx_box = QComboBox()
        self.rx_box = QComboBox()
        self.mon_box = QComboBox()
        for box, key in ((self.mic_box, "mic"), (self.tx_box, "tx_out"), (self.rx_box, "rx_in"),
                         (self.mon_box, "monitor_out")):
            box.currentIndexChanged.connect(lambda _=0, b=box, k=key: self._device_changed(b, k))
        refresh = QPushButton("Refresh devices")
        refresh.clicked.connect(self._refresh_devices)
        self.tx_gain = QDoubleSpinBox()
        self.tx_gain.setRange(-40.0, 12.0)
        self.tx_gain.setSuffix(" dB")
        self.tx_gain.valueChanged.connect(lambda v: self._set("audio.tx_gain_db", v))
        self.mon_gain = QDoubleSpinBox()
        self.mon_gain.setRange(-40.0, 12.0)
        self.mon_gain.setSuffix(" dB")
        self.mon_gain.valueChanged.connect(lambda v: self._set("audio.monitor_gain_db", v))
        self.capture_box = QCheckBox("Record the receiver while sending")
        self.capture_box.toggled.connect(lambda v: self._set("capture_rx_during_send", v))
        f.addRow("Backend", self.backend_box)
        f.addRow("Microphone", self.mic_box)
        f.addRow("To transmitter", self.tx_box)
        f.addRow("From receiver", self.rx_box)
        f.addRow("Review speakers", self.mon_box)
        f.addRow(refresh)
        f.addRow("Transmit level", self.tx_gain)
        f.addRow("Review level", self.mon_gain)
        f.addRow(self.capture_box)
        note = QLabel("IC-7100: pick its USB audio codec for both transmitter and receiver. "
                      "Loopback: the transmitter goes through the Channel tab's HF channel to the "
                      "loopback receiver; 'Test speech' inputs stand in for a mic.")
        note.setWordWrap(True)
        f.addRow(note)
        return w

    def _tab_radio(self):
        w = QWidget()
        f = QFormLayout(w)
        self.ptt_kind = QComboBox()
        self.ptt_kind.addItem("None (key by hand or VOX)", "none")
        self.ptt_kind.addItem("rigctld over the network", "rigctl")
        self.ptt_kind.currentIndexChanged.connect(self._ptt_changed)
        self.ptt_host = QLineEdit()
        self.ptt_host.editingFinished.connect(self._ptt_changed)
        self.ptt_port = QSpinBox()
        self.ptt_port.setRange(1, 65535)
        self.ptt_port.valueChanged.connect(self._ptt_changed)
        self.ptt_value = QComboBox()
        self.ptt_value.addItem("T 1 (PTT)", 1)
        self.ptt_value.addItem("T 2 (mic PTT)", 2)
        self.ptt_value.addItem("T 3 (data PTT)", 3)
        self.ptt_value.currentIndexChanged.connect(self._ptt_changed)
        self.lead_in = QSpinBox()
        self.lead_in.setRange(0, 3000)
        self.lead_in.setSuffix(" ms")
        self.lead_in.valueChanged.connect(lambda v: self._set("ptt.lead_in_ms", v))
        self.tail = QSpinBox()
        self.tail.setRange(0, 3000)
        self.tail.setSuffix(" ms")
        self.tail.valueChanged.connect(lambda v: self._set("ptt.tail_ms", v))
        self.max_tx = QDoubleSpinBox()
        self.max_tx.setRange(5.0, 600.0)
        self.max_tx.setSuffix(" s")
        self.max_tx.valueChanged.connect(lambda v: self._set("ptt.max_tx_s", v))
        self.any_freq = QCheckBox("Allow keying outside the amateur bands")
        self.any_freq.toggled.connect(lambda v: self._set("ptt.allow_any_frequency", v))
        self.tx_enabled = QCheckBox("Transmit enabled")
        self.tx_enabled.setStyleSheet("QCheckBox { font-weight: bold; }")
        self.tx_enabled.setToolTip("Off at every start. Send keys the radio only while this is ticked.")
        self.tx_enabled.toggled.connect(self._tx_enabled_changed)
        test = QPushButton("Test connection")
        test.clicked.connect(self._test_rig)
        self.ptt_light = QLabel("RX")
        self.ptt_light.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.ptt_light.setMinimumHeight(28)
        self._set_light(False)
        f.addRow("Push to talk", self.ptt_kind)
        f.addRow("rigctld host", self.ptt_host)
        f.addRow("rigctld port", self.ptt_port)
        f.addRow("PTT command", self.ptt_value)
        f.addRow("Lead-in", self.lead_in)
        f.addRow("Tail", self.tail)
        f.addRow("Transmit limit", self.max_tx)
        f.addRow(self.any_freq)
        f.addRow(test)
        f.addRow(self.tx_enabled)
        f.addRow(self.ptt_light)
        note = QLabel("rigctld must already run, e.g. `rigctld -m 3070 -r /dev/ttyUSB0 -s 19200` for an "
                      "IC-7100, or `rigctld -m 1` (dummy rig) to try it out. The watchdog unkeys at the "
                      "transmit limit whatever happens.")
        note.setWordWrap(True)
        f.addRow(note)
        return w

    def _tab_codec(self):
        w = QWidget()
        f = QFormLayout(w)
        self.codec_kind = QComboBox()
        for k in CODECS:
            self.codec_kind.addItem(k, k)
        self.codec_kind.currentIndexChanged.connect(self._codec_changed)
        self.phon_box = QComboBox()
        for k, label in PHONEME_SOURCES:
            self.phon_box.addItem(label, k)
        self.phon_box.currentIndexChanged.connect(self._codec_changed)
        self.model_dir = QLineEdit()
        self.model_dir.setPlaceholderText("folder of C1's model")
        self.model_dir.editingFinished.connect(self._codec_changed)
        browse = QPushButton("Browse…")
        browse.clicked.connect(self._browse_model)
        mrow = QHBoxLayout()
        mrow.addWidget(self.model_dir, 1)
        mrow.addWidget(browse)
        self.prep_box = QCheckBox("Compress and level the voice before marking")
        self.prep_box.setToolTip("Evens out loud and quiet speech, so the transmitter's peaks carry more of the voice "
                                 "and of the hidden message. The recognizer still hears the recording as it is.")
        self.prep_box.toggled.connect(self._codec_changed)
        self.neural_box = QCheckBox("Decode with the neural voice, once it's here")
        self.neural_box.setToolTip("Off, or before 'Get the voice' beside step 4a: C6's own synthesizer.")
        self.neural_box.toggled.connect(self._codec_changed)
        self.synth_box = QCheckBox("Rebuild the voice with C6 on decode")
        self.synth_box.toggled.connect(self._codec_changed)
        self.codec_label = QLabel("")
        self.codec_label.setWordWrap(True)
        f.addRow("Codec", self.codec_kind)
        f.addRow("Phonemes from", self.phon_box)
        f.addRow("C1 model", mrow)
        f.addRow(self.prep_box)
        f.addRow(self.neural_box)
        f.addRow(self.synth_box)
        f.addRow(self.codec_label)
        return w

    def _tab_channel(self):
        w = QWidget()
        f = QFormLayout(w)
        self.snr = QDoubleSpinBox()
        self.snr.setRange(-20.0, 100.0)
        self.snr.setSuffix(" dB")
        self.snr.valueChanged.connect(lambda v: self._set("channel.snr_db", v))
        self.cfo = QDoubleSpinBox()
        self.cfo.setRange(-100.0, 100.0)
        self.cfo.setSuffix(" Hz")
        self.cfo.valueChanged.connect(lambda v: self._set("channel.cfo_hz", v))
        self.flt = QComboBox()
        for x in FILTERS:
            self.flt.addItem(x, x)
        self.flt.currentIndexChanged.connect(lambda _=0: self._set("channel.filter_preset", self.flt.currentData()))
        self.fad = QComboBox()
        for x in FADINGS:
            self.fad.addItem(x, x)
        self.fad.currentIndexChanged.connect(lambda _=0: self._set("channel.fading_profile", self.fad.currentData()))
        self.seed = QSpinBox()
        self.seed.setRange(0, 1_000_000)
        self.seed.valueChanged.connect(lambda v: self._set("channel.seed", v))
        f.addRow("SNR (2.4 kHz)", self.snr)
        f.addRow("Off tune", self.cfo)
        f.addRow("Filter", self.flt)
        f.addRow("Fading", self.fad)
        f.addRow("Seed", self.seed)
        note = QLabel("Used by the loopback backend and by Simulate. Keep some noise: a nearly "
                      "noiseless take can fail to decode (a known receiver weakness).")
        note.setWordWrap(True)
        f.addRow(note)
        return w

    # ================================================================ settings <-> widgets
    def _load_settings_into_widgets(self):
        s = self.s
        _select(self.backend_box, s.audio.backend)
        self.tx_gain.setValue(s.audio.tx_gain_db)
        self.mon_gain.setValue(s.audio.monitor_gain_db)
        self.capture_box.setChecked(s.capture_rx_during_send)
        self.hold_box.setChecked(s.hold_to_record)
        _select(self.ptt_kind, s.ptt.kind)
        self.ptt_host.setText(s.ptt.host)
        self.ptt_port.setValue(s.ptt.port)
        _select(self.ptt_value, s.ptt.ptt_value)
        self.lead_in.setValue(s.ptt.lead_in_ms)
        self.tail.setValue(s.ptt.tail_ms)
        self.max_tx.setValue(s.ptt.max_tx_s)
        self.any_freq.setChecked(s.ptt.allow_any_frequency)
        self.tx_enabled.setChecked(False)
        _select(self.codec_kind, s.codec.kind)
        _select(self.phon_box, s.codec.phonemes)
        self.text_edit.setText(" ".join(s.codec.text.split()))
        self.model_dir.setText(s.codec.c1_model_dir)
        self.prep_box.setChecked(s.codec.prep)
        self.neural_box.setChecked(s.codec.neural)
        self.synth_box.setChecked(s.codec.synth)
        self.snr.setValue(s.channel.snr_db)
        self.cfo.setValue(s.channel.cfo_hz)
        _select(self.flt, s.channel.filter_preset)
        _select(self.fad, s.channel.fading_profile)
        self.seed.setValue(s.channel.seed)

    def _set(self, dotted: str, value):
        if self._loading:
            return
        obj = self.s
        parts = dotted.split(".")
        for p in parts[:-1]:
            obj = getattr(obj, p)
        setattr(obj, parts[-1], value)
        self._save()

    def _save(self):
        if self._loading:
            return
        try:
            C.save(self.s, self.settings_path)
        except OSError as e:
            self._append_log(f"settings not saved: {e}")

    # ================================================================ audio devices
    def _backend_changed(self, _=0):
        if self._loading:
            return
        self.s.audio.backend = self.backend_box.currentData()
        self._save()
        self._apply_backend()

    def _apply_backend(self):
        try:
            if self.session._backend is None or self.session.backend.name != self.s.audio.backend:
                self.session.set_backend(make_backend(self.s.audio.backend, self.session.channel_config))
        except Exception as e:
            self._append_log(f"audio backend {self.s.audio.backend}: {e}")
            self.session.set_backend(make_backend("loopback", self.session.channel_config))
            self.s.audio.backend = "loopback"
            _select(self.backend_box, "loopback")
        self._refresh_devices()

    def _refresh_devices(self):
        b = self.session.backend
        try:
            if hasattr(b, "refresh"):
                b.refresh()
            ins, outs = b.inputs(), b.outputs()
        except Exception as e:
            self._append_log(f"listing devices: {e}")
            ins, outs = [], []
        was = self._loading
        self._loading = True
        for box, devs, key in ((self.mic_box, ins, "mic"), (self.rx_box, ins, "rx_in"),
                               (self.tx_box, outs, "tx_out"), (self.mon_box, outs, "monitor_out")):
            box.clear()
            box.addItem("(default)", "")
            for d in devs:
                box.addItem(d.label, d.id)
            cur = getattr(self.s.audio, key)
            if cur and box.findData(cur) < 0:
                box.addItem(f"{cur} (not found)", cur)
            _select(box, cur)
        self._loading = was

    def _device_changed(self, box: QComboBox, key: str):
        if self._loading:
            return
        setattr(self.s.audio, key, box.currentData() or "")
        self._save()

    # ================================================================ radio
    def _ptt_changed(self, _=0):
        if self._loading:
            return
        p = self.s.ptt
        p.kind = self.ptt_kind.currentData()
        p.host = self.ptt_host.text().strip() or "127.0.0.1"
        p.port = int(self.ptt_port.value())
        p.ptt_value = int(self.ptt_value.currentData())
        self._save()
        self._apply_ptt()

    def _apply_ptt(self):
        self.session.set_ptt(make_ptt(self.s.ptt))
        self._refresh_buttons()

    def _tx_enabled_changed(self, v: bool):
        self.s.ptt.tx_enabled = bool(v)          # never saved (config.py)
        self._refresh_buttons()

    def _test_rig(self):
        ptt = self.session.ptt

        def work(_progress):
            if isinstance(ptt, NullPtt):
                return "no radio control set"
            f = ptt.frequency_hz()
            if f is None:
                raise PttError("no answer to 'f'")
            return f"{f / 1e6:.6f} MHz, {ptt.mode() or '?'}, PTT {'on' if ptt.is_keyed() else 'off'}"
        self._run("rig", work, lambda r: self._append_log(f"rig: {r}"))

    def _poll_rig(self):
        ptt = self.session.ptt
        if isinstance(ptt, NullPtt) or "rig" in self.busy or "send" in self.busy:
            if isinstance(ptt, NullPtt):
                self.rig_label.setText("no radio control")
            return

        def work(_progress):
            return ptt.frequency_hz(), ptt.mode(), ptt.is_keyed()

        def show(r):
            f, m, k = r
            if f is None:
                self.rig_label.setText(f"rigctld {self.s.ptt.host}:{self.s.ptt.port}: no answer")
            else:
                self.rig_label.setText(f"{f / 1e6:.4f} MHz {m or ''}")
            self._set_light(bool(k))
        self._run("rig", work, show, quiet=True)

    def _set_light(self, keyed: bool):
        self.ptt_light.setText("TX" if keyed else "RX")
        self.ptt_light.setStyleSheet(
            "background:#c02020; color:white; font-weight:bold;" if keyed
            else "background:#204020; color:#a0d0a0;")

    # ================================================================ codec
    def _codec_changed(self, _=0):
        if self._loading:
            return
        c = self.s.codec
        c.kind = self.codec_kind.currentData()
        c.phonemes = self.phon_box.currentData()
        c.c1_model_dir = self.model_dir.text().strip()
        c.prep = self.prep_box.isChecked()
        c.neural = self.neural_box.isChecked()
        c.synth = self.synth_box.isChecked()
        self._save()
        self.session.set_codec(None)            # rebuilt on the next encode or decode
        self.codec_label.setText("")
        self._check_recognizer()
        self._refresh_buttons()

    def _text_changed(self):
        if self._loading:
            return
        self.s.codec.text = self.text_edit.text()
        cod = self.session._codec
        if cod is not None and hasattr(cod, "text"):
            cod.text = self.s.codec.text
        self._save()

    def _browse_model(self):
        d = QFileDialog.getExistingDirectory(self, "C1's model folder", self.model_dir.text())
        if d:
            self.model_dir.setText(d)
            self._codec_changed()

    def _check_recognizer(self):
        self._have_recognizer = R.ready(self.s.codec.c1_model_dir)
        self._have_voice = V.ready()

    def get_recognizer(self):
        """Fetch C1's recognizer and switch to it; pressed again while it runs, cancel."""
        if "recognizer" in self.busy:
            self._cancel_get.set()
            return
        self._cancel_get.clear()
        folder = self.s.codec.c1_model_dir

        def done(path):
            self.model_dir.setText(path)
            _select(self.phon_box, "c1")
            self._codec_changed()
            self._append_log(f"C1's recognizer is ready in {path}: press Encode, no typing needed")
            self.rows["recorded"].info.setText("The recognizer is ready: press Encode, no typing needed.")
        self._run("recognizer", lambda progress: R.get_recognizer(folder, progress, self._cancel_get), done,
                  on_progress=lambda m: self.rows["recorded"].info.setText(f"Recognizer: {m}"))

    def get_voice(self):
        """Fetch the neural voice and switch to it; pressed again while it runs, cancel."""
        if "voice" in self.busy:
            self._cancel_voice.set()
            return
        self._cancel_voice.clear()

        def done(path):
            self.neural_box.setChecked(True)
            self._codec_changed()
            self._append_log(f"the neural voice is ready in {path}: press Decode")
            self.rows["synth"].info.setText("The neural voice is ready: press Decode to hear it.")
        self._run("voice", lambda progress: V.get_voice(progress, self._cancel_voice), done,
                  on_progress=lambda m: self.rows["synth"].info.setText(f"Voice: {m}"))

    # ================================================================ record
    def _rec_pressed(self):
        if self.s.hold_to_record:
            self.start_recording()
        elif self.session.recording:
            self.stop_recording()
        else:
            self.start_recording()

    def _rec_released(self):
        if self.s.hold_to_record:
            self.stop_recording()

    def start_recording(self):
        if self.session.recording or "send" in self.busy:
            return
        self.stop_play()
        try:
            self._rec_cap = self.session.start_recording()
        except Exception as e:
            self._append_log(f"can't record: {e}")
            return
        self.rows["recorded"].wave.span_s = 5.0
        self.rec_btn.setText("■ Recording… release to stop" if self.s.hold_to_record else "■ Recording… click to stop")
        self.rec_btn.setStyleSheet("background:#a02020; color:white;")

    def stop_recording(self):
        if not self.session.recording:
            return
        t = self.session.stop_recording()
        self._rec_cap = None
        self.rows["recorded"].wave.span_s = None
        self.rec_btn.setText("● Hold to record (or hold Space)" if self.s.hold_to_record else "● Click to record")
        self.rec_btn.setStyleSheet("")
        self.level.setValue(0)
        if t is not None:
            self._show_take("recorded")
            self._show_take("marked")

    # ================================================================ steps
    def encode(self):
        if "encode" in self.busy or not self.encode_btn.isEnabled():
            return
        if self.s.codec.phonemes == "text" and self.s.codec.kind != "passthrough" and not self.s.codec.text.strip():
            self._show_problem("recorded", "Encode needs the words: type what you said in the box below, "
                               + ("or pick C1's recognizer in the Codec tab." if self._have_recognizer
                                  else "or press 'Get the recognizer' and skip typing."))
            self.text_edit.setFocus()
            return
        if self.s.codec.phonemes == "c1" and self.s.codec.kind != "passthrough" and not self._have_recognizer:
            self._show_problem("recorded", "C1's recognizer isn't here yet: press 'Get the recognizer' below, "
                                           "or pick typed words in the Codec tab.")
            return
        self._run("encode", self.session.encode, lambda r: (self._show_take("marked"), self._show_codec()))

    def decode(self):
        if "decode" in self.busy:
            self._ask_cancel_decode()
            return
        if not self.decode_btn.isEnabled():
            return
        rx = self.session.takes["received"]
        self._decode_t0 = time.monotonic()
        self._decode_guess_s = C.decode_guess_s(rx.seconds if rx is not None else 0.0)

        def done(r):
            if r.info.get("blocks_ok"):          # one that found nothing searches longer: no guide to the next
                pace = (time.monotonic() - self._decode_t0) / self._decode_guess_s
                self._set("decode_pace", round(min(20.0, max(0.05, pace)), 3))
            self._show_take("synth")
            self._show_take("boosted")
            if r.synth is None:
                self.rows["synth"].info.setText("nothing to say: " + _why_no_synth(r))
            if r.boosted is None:
                self.rows["boosted"].info.setText(_info_line("boosted", _InfoOnly(r.info)))
            self.words.setText(("Words: " + r.words) if r.words else (r.phonemes or ""))
            self._show_codec()
        se = self.session
        before = se.takes["synth"], se.takes["boosted"], se.last_decode

        def stopped():
            se.takes["synth"], se.takes["boosted"], se.last_decode = before      # not half of a new result
            self._append_log("decoding cancelled")
        self._decode_job = self._run("decode", se.decode, done, prepare=lambda: se.codec, on_stopped=stopped)

    def _ask_cancel_decode(self):
        """Decoding goes on while the question is up; the box closes by itself if it finishes first."""
        if self._cancel_box is not None:
            return
        box = QMessageBox(QMessageBox.Icon.Question, "Cancel decoding?", "Cancel decoding this take?", parent=self)
        yes = box.addButton("Cancel decoding", QMessageBox.ButtonRole.DestructiveRole)
        no = box.addButton("Keep decoding", QMessageBox.ButtonRole.RejectRole)
        box.setDefaultButton(no)
        box.setEscapeButton(no)
        yes.clicked.connect(self._cancel_decode)
        box.finished.connect(self._forget_cancel_box)
        self._cancel_box = box
        box.open()

    def _forget_cancel_box(self, _=0):
        box, self._cancel_box = self._cancel_box, None
        if box is not None:
            box.deleteLater()

    def _cancel_decode(self):
        if self._decode_job is not None:
            self._decode_job.stop()

    def simulate(self):
        try:
            self.session.simulate()
        except Exception as e:
            self._append_log(f"simulate: {e}")
            return
        self._loading = True
        self.starts_at.setValue(0.0)
        self._loading = False
        self._show_take("received")
        self._show_take("synth")
        self._show_take("boosted")
        QTimer.singleShot(0, lambda: self._reveal("received"))

    def send(self):
        if "send" in self.busy:
            return
        self.stop_play()
        if self.session.receiving:
            self.rx_btn.setChecked(False)

        def work(progress):
            return self.session.send(on_state=progress)

        def done(rep):
            if rep.rx_starts_at_s is not None:
                self.starts_at.setValue(round(rep.rx_starts_at_s, 2))
            self._show_take("received")
            self._show_take("synth")
            self._show_take("boosted")
        self._run("send", work, done, on_progress=self._send_state)

    def _send_state(self, st: str):
        self.state_label.setText(st)
        if st in ("keying", "sending"):
            self._set_light(True)
        elif st == "idle":
            self._set_light(False)

    def toggle_rx(self, on: bool):
        if on:
            try:
                self._rx_cap = self.session.start_rx()
            except Exception as e:
                self._append_log(f"can't receive: {e}")
                self.rx_btn.setChecked(False)
                return
            self.rows["received"].wave.span_s = 10.0
            self.rx_btn.setText("■ Stop receiving")
        else:
            if self.session.receiving:
                self.session.stop_rx(self.starts_at.value())
            self._rx_cap = None
            self.rows["received"].wave.span_s = None
            self.rx_btn.setText("Receive")
            self._show_take("received")
            self._show_take("synth")
            self._show_take("boosted")
        self._refresh_buttons()

    def escape(self):
        self.session.stop_send()
        self.stop_play()

    # ================================================================ playback and files
    def toggle_play(self, key: str):
        if self._play_key == key:
            self.stop_play()
            return
        try:
            self._play_obj = self.session.play(key)
        except Exception as e:
            self._append_log(f"play: {e}")
            return
        self._play_key = key
        self.rows[key].play.setText("Stop")

    def stop_play(self):
        if self._play_key is not None:
            self.session.stop_playback()
            self.rows[self._play_key].play.setText("Play")
            self.rows[self._play_key].wave.set_playhead(None)
        self._play_key = None
        self._play_obj = None

    def save_take(self, key: str):
        if self.session.takes[key] is None:
            return
        path, _ = QFileDialog.getSaveFileName(self, f"Save {key}", f"{key}.wav", "WAV (*.wav)")
        if path:
            try:
                self.session.save_take(key, path)
            except Exception as e:
                self._append_log(f"save: {e}")

    def load_take(self, key: str):
        path, _ = QFileDialog.getOpenFileName(self, f"Load {key}", "", "Audio (*.wav *.flac *.ogg)")
        if path:
            try:
                self.session.load_take(key, path)
            except Exception as e:
                self._append_log(f"load: {e}")
                return
            if key == "received":
                self.starts_at.setValue(0.0)
            for k in self.rows:
                self._show_take(k)

    # ================================================================ display
    def _show_take(self, key: str):
        t = self.session.takes[key]
        row = self.rows[key]
        row.info.setStyleSheet("")
        if t is None:
            row.wave.set_pcm(None)
            row.info.setText("")
        else:
            marks = t.info.get("marked_slots", ()) if key == "marked" else ()
            row.wave.set_pcm(t.pcm, marks)
            row.info.setText(_info_line(key, t))
        if key == "received":
            row.wave.set_marker(self.starts_at.value() if t is not None else None)
        self._refresh_buttons()

    def _reveal(self, key: str):
        """Scroll to a take that has something new."""
        self.scroll.ensureWidgetVisible(self.rows[key], 0, 0)

    def _show_codec(self):
        cod = self.session._codec
        if cod is not None:
            self.codec_label.setText(f"Active codec: {cod.name}")

    def _refresh_buttons(self):
        t = self.session.takes
        sending = "send" in self.busy
        self.encode_btn.setText("Encoding…" if "encode" in self.busy else "Encode ▸")
        self._show_decode_progress()
        typed = self.s.codec.phonemes == "text"
        self.said_label.setEnabled(typed)
        self.text_edit.setEnabled(typed)
        self.text_edit.setPlaceholderText("Type what you said, then press Encode" if typed
                                          else "Not needed: see 'Phonemes from' in the Codec tab")
        getting = "recognizer" in self.busy
        old = self._have_recognizer and R.outdated(self.s.codec.c1_model_dir)
        self.get_btn.setVisible(getting or old or not self._have_recognizer)
        self.get_btn.setText("Cancel download" if getting else "Get the better recognizer" if old else "Get the recognizer")
        getting = "voice" in self.busy
        self.voice_btn.setVisible(getting or not self._have_voice)
        self.voice_btn.setText("Cancel download" if getting else "Get the voice")
        self.encode_btn.setEnabled(t["recorded"] is not None and "encode" not in self.busy and not sending)
        self.sim_btn.setEnabled(t["marked"] is not None and not sending)
        self.decode_btn.setEnabled("decode" in self.busy or (t["received"] is not None and not self.session.receiving))
        self.stop_send_btn.setEnabled(sending)
        rig = not isinstance(self.session.ptt, NullPtt)
        can_send = t["marked"] is not None and not sending and (not rig or self.s.ptt.tx_enabled)
        self.send_btn.setEnabled(can_send)
        if rig:
            self.send_btn.setText("Send (keys the radio)" if self.s.ptt.tx_enabled else "Send (transmit is off)")
            self.send_btn.setStyleSheet("background:#a02020; color:white;" if can_send else "")
        else:
            self.send_btn.setText("Send (play to transmitter)")
            self.send_btn.setStyleSheet("")
        self.rec_btn.setEnabled(not sending)
        self.rx_btn.setEnabled(not sending)

    def _show_decode_progress(self):
        if "decode" not in self.busy:
            self.decode_btn.setText("Decode ▸")
            self.decode_btn.set_fraction(None)
            return
        f = expected_fraction(time.monotonic() - self._decode_t0, self._decode_guess_s * self.s.decode_pace)
        self.decode_btn.setText(f"Decoding… {int(100 * f)}%")
        self.decode_btn.set_fraction(f)

    def _tick(self):
        """Live waveforms, level meter, playheads and decode progress, 20 times a second."""
        if "decode" in self.busy:
            self._show_decode_progress()
        if self._rec_cap is not None:
            self.level.setValue(int(min(1.0, self._rec_cap.peak) * 100))
            pcm = self._rec_cap.samples()
            w = self.rows["recorded"].wave
            w.span_s = max(5.0, len(pcm) / 16000 + 1.0)
            w.set_pcm(pcm)
        if self._rx_cap is not None and self.session.receiving:
            pcm = self._rx_cap.samples()
            w = self.rows["received"].wave
            w.span_s = max(10.0, len(pcm) / 16000 + 1.0)
            w.set_pcm(pcm)
        if self._play_key is not None and self._play_obj is not None:
            if self._play_obj.done.is_set():
                if self._play_obj.error:
                    self._append_log(f"play: {self._play_obj.error}")
                self.stop_play()
            else:
                self.rows[self._play_key].wave.set_playhead(self._play_obj.position_s)

    def _append_log(self, line: str):
        self.log.appendPlainText(line)
        print(line, file=sys.stderr, flush=True)      # and in the terminal it was started from

    def _show_problem(self, key: str, text: str):
        """Beside the step that failed, as well as in the log."""
        QTimer.singleShot(0, lambda: self._reveal(key))
        info = self.rows[key].info
        info.setText("⚠ " + text.splitlines()[0])
        info.setStyleSheet("color:#c02020; font-weight:bold;")
        self._append_log(text)

    def _run(self, tag: str, fn, on_done=None, on_progress=None, quiet=False, prepare=None,
             on_stopped=None) -> Job | None:
        if tag in self.busy:
            return None
        self.busy.add(tag)
        if tag in STEP_ROW:
            self._show_take(STEP_ROW[tag])        # clears what the last try left there
        if not quiet:
            self.state_label.setText(f"{tag}…")
        self._refresh_buttons()

        def finish(result=None, error=None, stopped=False):
            self.busy.discard(tag)
            self._jobs.remove(job)
            if tag == "decode":
                self._decode_job = None
                if self._cancel_box is not None:
                    self._cancel_box.reject()    # nothing left to cancel
            if stopped:
                on_stopped()
            elif error is not None:
                if tag in STEP_ROW:
                    self._show_problem(STEP_ROW[tag], f"{tag} failed: {error}")
                elif not quiet:
                    self._append_log(f"{tag} failed: {error}")
            elif on_done is not None:
                on_done(result)
                if tag in RESULT_ROW:
                    QTimer.singleShot(0, lambda: self._reveal(RESULT_ROW[tag]))   # once it's laid out
            if not quiet:
                self.state_label.setText("idle")
            self._refresh_buttons()

        job = Job(fn, lambda r: finish(r), lambda e: finish(error=e),
                  on_progress or (None if quiet else (lambda m: self.state_label.setText(m))),
                  prepare, lambda: finish(stopped=True))
        self._jobs.append(job)                    # keeps its signals alive until it has finished
        self.pool.start(job)
        return job

    def closeEvent(self, ev):
        self._cancel_voice.set()
        self.timer.stop()
        self.rig_timer.stop()
        self.session.stop_send()
        self._cancel_get.set()
        self._cancel_decode()
        self.pool.waitForDone(3000)
        self.session.close()
        super().closeEvent(ev)


class QApplicationFilter(QObject):
    """Space held anywhere outside a text box: push to record. And the wheel scrolls past number
    boxes and drop-downs, instead of changing whichever one the pointer lands on."""

    def __init__(self, win: MainWindow):
        super().__init__(win)
        self.win = win

    @classmethod
    def install(cls, win: MainWindow):
        from PySide6.QtWidgets import QApplication
        app = QApplication.instance()
        if app is not None:
            f = cls(win)
            app.installEventFilter(f)
            win._space_filter = f

    def eventFilter(self, obj, ev):
        t = ev.type()
        if t == QEvent.Type.Wheel:
            w = obj if isinstance(obj, (QAbstractSpinBox, QComboBox)) else obj.parent()
            if isinstance(w, (QAbstractSpinBox, QComboBox)) and w.window() is self.win and not w.hasFocus():
                ev.ignore()                      # goes on to the scrolling area around it
                return True
            return False
        if t in (QEvent.Type.KeyPress, QEvent.Type.KeyRelease) and ev.key() == Qt.Key.Key_Space:
            from PySide6.QtWidgets import QApplication
            focus = QApplication.focusWidget()
            if isinstance(focus, (QLineEdit, QPlainTextEdit, QAbstractSpinBox, QComboBox)):
                return False
            if not self.win.isActiveWindow() or ev.isAutoRepeat():
                return ev.isAutoRepeat() and self.win.isActiveWindow()
            if t == QEvent.Type.KeyPress:
                self.win._rec_pressed()
            else:
                self.win._rec_released()
            return True
        return False


class _InfoOnly:
    def __init__(self, info):
        self.info = info


def _select(box: QComboBox, data) -> None:
    i = box.findData(data)
    if i >= 0:
        box.setCurrentIndex(i)


def _why_no_synth(r) -> str:
    if r.info.get("codec") == "passthrough":
        return "the passthrough codec sends no words"
    if r.boosted is None:
        return "rebuilding the voice is off in the Codec tab"
    return "the whole message didn't arrive" if r.info.get("whole") is False else "no words arrived"


def _info_line(key: str, t) -> str:
    i = t.info
    if key == "marked":
        bits = []
        for k, label in (("codec", "codec"), ("bit_rate", "bit/s"), ("bit_rate_bps", "bit/s"),
                         ("blocks", "blocks"), ("packets_sent", "packets"), ("payload_bytes", "bytes")):
            if k in i:
                v = i[k]
                bits.append(f"{v:.1f} {label}" if isinstance(v, float) else f"{v} {label}")
        s = ", ".join(bits)
        if i.get("words_sent"):
            s += f"\nSent: {i['words_sent']}"
        if i.get("warning"):
            s += f"\n⚠ {i['warning']}"
        return s
    if key == "boosted":
        bits = []
        for k, label in (("blocks_ok", "blocks ok"), ("pattern_ok", "pattern blocks right"),
                         ("df_hz", "Hz off tune"), ("snr_db", "dB SNR"), ("snr_db_median", "dB SNR (hiss)"),
                         ("decode_s", "s to decode")):
            if k in i and i[k] is not None:
                v = i[k]
                bits.append(f"{v:.1f} {label}" if isinstance(v, float) else f"{v} {label}")
        if i.get("spoken"):
            bits.append(("the neural voice" if i.get("voice") == "neural" else "the synthesizer's voice") + ", as in 4a")
        elif i.get("spoken") is False:
            bits.append("the received audio as it came: " + ("the signal is strong enough without the synthesizer"
                                                             if i.get("whole") else "the whole message didn't arrive"))
        return ", ".join(bits)
    if key == "received" and i.get("simulated"):
        return (f"simulated: {i.get('snr_db')} dB, {i.get('cfo_hz')} Hz, {i.get('filter')}, "
                f"{i.get('fading')}")
    return f"{t.seconds:.1f} s, {t.rms_dbfs:.0f} dBFS RMS"

