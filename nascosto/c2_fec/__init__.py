"""C2: erasure-tolerant streaming FEC over watermark slots (SlotFec: Mode A and B) and over the hiss with Mode H
(HissFec). See README.md in this folder. SPDX-License-Identifier: MIT"""
from .framing import FecConfig
from .hiss_fec import DEFAULT_ADAPTIVE_SPANS, HissConfig, HissDecoder, HissFec, plan_spans, slot_weights
from .transport import PayloadTooLong, SlotFec, StreamDecoder

__all__ = [
    "DEFAULT_ADAPTIVE_SPANS",
    "FecConfig",
    "HissConfig",
    "HissDecoder",
    "HissFec",
    "PayloadTooLong",
    "SlotFec",
    "StreamDecoder",
    "plan_spans",
    "slot_weights",
]
