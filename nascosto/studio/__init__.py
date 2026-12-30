"""Nascosto Studio: a desktop app to record, encode, send, receive and decode Nascosto takes.

The core (takes, codecs, audio backends, push to talk, the session) imports no Qt, so it runs and
is tested without a display. The window lives in nascosto.studio.gui and needs PySide6.
See README.md.

SPDX-License-Identifier: MIT
"""
SAMPLE_RATE_HZ = 16000
