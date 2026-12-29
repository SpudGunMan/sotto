"""C2: erasure-tolerant streaming FEC over watermark slots (SlotFec: Mode A and B) and over the hiss with Mode H
(HissFec). See README.md in this folder. SPDX-License-Identifier: MIT"""
from .framing import FecConfig
from .hiss_fec import HissConfig, HissDecoder, HissFec
from .transport import PayloadTooLong, SlotFec, StreamDecoder

__all__ = ["FecConfig", "HissConfig", "HissDecoder", "HissFec", "PayloadTooLong", "SlotFec", "StreamDecoder"]
