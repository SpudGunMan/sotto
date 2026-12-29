"""The bit layout of MODULATION.md (layout version 1) as code. SPDX-License-Identifier: MIT"""
from __future__ import annotations

LAYOUT_VERSION = 1

# bits per slot -> data band in Hz: a carrier's own frequency k f0 lies inside it
BANDS = {4: (500.0, 2600.0),    # Mode A
         2: (900.0, 2000.0)}    # Mode B


def carriers(f0: float, n_bits: int) -> list[tuple[int, int]]:
    """(harmonic number, bit index) of every carrier in a slot whose median pitch is f0."""
    lo, hi = BANDS[n_bits]
    out = []
    k = 3
    while k * f0 <= hi:
        if k * f0 >= lo:
            out.append((k, ((k - 1) // 2) % n_bits))
        k += 2
    return out
