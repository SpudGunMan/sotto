"""A push button that fills from left to right while its step runs. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import math

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QPushButton, QStyle, QStyleOptionButton, QStylePainter


def expected_fraction(elapsed_s: float, expected_s: float) -> float:
    """How full to draw a step whose length is only an estimate: steady to 90% at the expected
    time, then ever slower, and never full before the step has really finished."""
    r = max(0.0, elapsed_s) / max(expected_s, 1e-3)
    return 0.9 * r if r < 1 else 0.9 + 0.09 * (1 - math.exp(1 - r))


class ProgressButton(QPushButton):
    def __init__(self, text: str = "", color: str = "#4fb36a", parent=None):
        super().__init__(text, parent)
        self.color = QColor(color)
        self.fraction: float | None = None      # None: an ordinary button

    def set_fraction(self, fraction: float | None) -> None:
        self.fraction = None if fraction is None else min(1.0, max(0.0, fraction))
        self.update()

    def paintEvent(self, ev):
        if self.fraction is None:
            super().paintEvent(ev)
            return
        opt = QStyleOptionButton()
        self.initStyleOption(opt)
        text, opt.text = opt.text, ""
        p = QStylePainter(self)
        try:
            p.drawControl(QStyle.ControlElement.CE_PushButton, opt)
            r = QRectF(self.rect()).adjusted(2, 2, -2, -2)
            p.setRenderHint(QPainter.RenderHint.Antialiasing)
            p.setPen(Qt.PenStyle.NoPen)
            p.setClipRect(QRectF(r.x(), r.y(), r.width() * self.fraction, r.height()))
            p.setBrush(self.color)
            p.drawRoundedRect(r, 3, 3)
            p.setClipping(False)
            p.setPen(self.palette().color(self.palette().ColorGroup.Active, self.palette().ColorRole.ButtonText))
            p.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, text)
        finally:
            p.end()
