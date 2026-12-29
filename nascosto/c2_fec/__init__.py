"""C2: erasure-tolerant streaming FEC over voiced watermark slots. See README.md in this folder.
SPDX-License-Identifier: MIT"""
from .framing import FecConfig
from .transport import PayloadTooLong, SlotFec, StreamDecoder

__all__ = ["FecConfig", "PayloadTooLong", "SlotFec", "StreamDecoder"]
