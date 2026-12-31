"""Nascosto Studio's PySide6 window. SPDX-License-Identifier: MIT"""
from __future__ import annotations


def run(settings_path: str | None = None, backend: str | None = None) -> int:
    import sys

    from PySide6.QtWidgets import QApplication

    from .. import config as C
    from .main_window import MainWindow
    app = QApplication.instance() or QApplication(sys.argv[:1])
    app.setApplicationName("Nascosto Studio")
    s = C.load(settings_path)
    if backend:
        s.audio.backend = backend
    win = MainWindow(s, settings_path)
    room = win.screen().availableSize()
    win.resize(min(1280, room.width()), min(760, room.height() - 40))      # 40: the title bar
    win.show()
    return app.exec()
