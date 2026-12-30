"""Waveform view: min/max envelope, seconds ruler, marked slots shaded, playhead.
SPDX-License-Identifier: MIT"""
from __future__ import annotations

from typing import Sequence

import numpy as np
from PySide6.QtCore import QRectF, Qt, Signal
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QSizePolicy, QWidget

from .. import SAMPLE_RATE_HZ
from ..take import envelope

SLOT_S = 512 / SAMPLE_RATE_HZ
HEIGHT = 48                                 # pixels: four of these are on screen at once


class WaveformView(QWidget):
    clicked = Signal(float)                 # seconds where the operator clicked

    def __init__(self, color: str = "#2b7bd6", parent=None):
        super().__init__(parent)
        self.setFixedHeight(HEIGHT)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.color = QColor(color)
        self.pcm = np.zeros(0, np.float32)
        self.marks: Sequence[bool] = ()
        self.playhead: float | None = None
        self.placeholder = "no take"
        self.span_s: float | None = None    # fixed width in seconds (live recording), else the take's length
        self.marker_s: float | None = None  # a vertical marker (where the message starts)

    def set_pcm(self, pcm: np.ndarray | None, marks: Sequence[bool] = ()) -> None:
        self.pcm = np.zeros(0, np.float32) if pcm is None else np.nan_to_num(
            np.asarray(pcm, np.float32), nan=0.0, posinf=0.0, neginf=0.0)
        self.marks = list(marks or ())
        self.update()

    def set_playhead(self, seconds: float | None) -> None:
        self.playhead = seconds
        self.update()

    def set_marker(self, seconds: float | None) -> None:
        self.marker_s = seconds
        self.update()

    def seconds(self) -> float:
        return len(self.pcm) / SAMPLE_RATE_HZ

    def _width_s(self) -> float:
        return max(self.span_s or 0.0, self.seconds(), 1e-3)

    def mousePressEvent(self, ev):
        if len(self.pcm):
            self.clicked.emit(ev.position().x() / max(self.width(), 1) * self._width_s())

    def paintEvent(self, _):
        p = QPainter(self)
        try:
            self._paint(p)
        finally:
            p.end()                          # a painter left open stops every later repaint

    def _paint(self, p: QPainter):
        w, h = self.width(), self.height()
        p.fillRect(0, 0, w, h, QColor("#101418"))
        mid = h / 2
        if not len(self.pcm):
            p.setPen(QColor("#7a8590"))
            p.drawText(QRectF(0, 0, w, h), Qt.AlignmentFlag.AlignCenter, self.placeholder)
            return
        total = self._width_s()
        px_per_s = w / total
        if self.marks:                       # slots that carry hidden bits
            p.setPen(Qt.PenStyle.NoPen)
            shade = QColor(self.color)
            shade.setAlpha(45)
            for k, m in enumerate(self.marks):
                if m:
                    p.fillRect(QRectF(k * SLOT_S * px_per_s, 0, max(SLOT_S * px_per_s, 1), h), shade)
        p.setPen(QPen(QColor("#2a323a"), 1))
        p.drawLine(0, int(mid), w, int(mid))
        for s in range(1, int(total) + 1):  # one tick a second
            x = int(s * px_per_s)
            p.drawLine(x, h - 6, x, h)
            if px_per_s > 25 or s % 5 == 0:
                p.drawText(x + 2, h - 2, f"{s}")
        cols = max(1, int(self.seconds() * px_per_s))
        lo, hi = envelope(self.pcm, cols)
        scale = mid * 0.95
        p.setPen(QPen(self.color, 1))
        step = len(lo)
        for x in range(step):
            xx = int(x * cols / step)
            p.drawLine(xx, int(mid - hi[x] * scale), xx, int(mid - lo[x] * scale))
        if self.marker_s is not None:
            p.setPen(QPen(QColor("#e0b030"), 1, Qt.PenStyle.DashLine))
            x = int(self.marker_s * px_per_s)
            p.drawLine(x, 0, x, h)
        if self.playhead is not None:
            p.setPen(QPen(QColor("#f04040"), 2))
            x = int(self.playhead * px_per_s)
            p.drawLine(x, 0, x, h)
        peak = float(np.max(np.abs(self.pcm)))
        p.setPen(QColor("#ff6060") if peak >= 0.99 else QColor("#9aa5b0"))
        p.drawText(6, 14, f"{self.seconds():.1f} s   peak {peak:.2f}" + ("  CLIPPED" if peak >= 0.99 else ""))
