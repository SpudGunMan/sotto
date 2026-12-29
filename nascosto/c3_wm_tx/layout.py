"""The bit layouts of MODULATION.md as code. The number of bits in a slot says which one it is:
2 or 4 is layout version 1, 48 is version 2. SPDX-License-Identifier: MIT"""
from __future__ import annotations

from typing import Sequence

import numpy as np

LAYOUT_VERSION = 2

# ---- version 1: a few bits, each on every so many odd harmonics ----

# bits per slot -> data band in Hz: a carrier's own frequency k f0 lies inside it
BANDS = {4: (500.0, 2600.0),    # Mode A
         2: (900.0, 2000.0)}    # Mode B


def carriers(f0: float, n_bits: int) -> list[tuple[int, int]]:
    """Version 1: (harmonic number, bit index) of every carrier in a slot whose median pitch is f0."""
    lo, hi = BANDS[n_bits]
    out = []
    k = 3
    while k * f0 <= hi:
        if k * f0 >= lo:
            out.append((k, ((k - 1) // 2) % n_bits))
        k += 2
    return out


# ---- version 2: two bits on every harmonic, read against the harmonic below ----

BITS_V2 = 48                    # Mode H: room for 24 harmonics
BAND_V2 = (600.0, 2700.0)       # nothing below is touched
_QUARTERS = {(1, 1): 0, (0, 1): 1, (0, 0): 2, (1, 0): 3}


def harmonics_v2(f0: float) -> tuple[list[int], list[int]]:
    """Version 2: (the two reference harmonics, the data harmonics) of a slot whose median pitch is f0."""
    lo, hi = BAND_V2
    ks = [k for k in range(1, int(hi / f0) + 1) if k * f0 >= lo]
    return ks[:2], ks[2:]


def bits_v2(k: int) -> tuple[int, int]:
    """Version 2: the places in the slot's 48 bits of harmonic k's two."""
    i = 2 * (k % (BITS_V2 // 2))
    return i, i + 1


def angles_v2(f0: float, bits: Sequence[int]) -> dict[int, float]:
    """Version 2: harmonic number -> its phase against the pitch phase at the slot's middle."""
    refs, data = harmonics_v2(f0)
    out = dict.fromkeys(refs, 0.0)
    a = np.pi / 4
    for k in data:
        i, q = bits_v2(k)
        a += np.pi / 2 * _QUARTERS[bits[i], bits[q]]
        out[k] = a % (2 * np.pi)
    return out if data else {}


def soft_v2(ks: Sequence[int], z: np.ndarray, refs: Sequence[int]) -> dict[int, complex]:
    """Version 2: data harmonic -> z_k conj(z_{k-1}), turned so that the real part favours 1 in its
    first bit and the imaginary part 1 in its second. z has the pitch phase taken off."""
    at = dict(zip(ks, z))
    return {k: at[k] * np.conj(at[k - 1]) * (1.0 if k - 1 in refs else np.exp(0.25j * np.pi))
            for k in ks if k - 1 in at and k not in refs}
