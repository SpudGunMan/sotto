"""C2: erasure-tolerant streaming FEC over watermark slots (SlotFec: Mode A and B) and over the hiss with Mode H
(HissFec). See README.md in this folder. SPDX-License-Identifier: MIT"""
from .framing import FecConfig
from .hiss_fec import DEFAULT_ADAPTIVE_SPANS, HissConfig, HissDecoder, HissFec, plan_spans, slot_weights
from .interleave import Found, Group, InterleaveConfig, InterleavedFec, cut, group_spans
from .transport import PayloadTooLong, SlotFec, StreamDecoder

__all__ = [
    "DEFAULT_ADAPTIVE_SPANS",
    "FecConfig",
    "Found",
    "Group",
    "HissConfig",
    "HissDecoder",
    "HissFec",
    "InterleaveConfig",
    "InterleavedFec",
    "PayloadTooLong",
    "SlotFec",
    "StreamDecoder",
    "cut",
    "group_spans",
    "plan_spans",
    "slot_weights",
]
