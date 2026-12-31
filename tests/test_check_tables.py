"""tools/check_tables.py: last-digit float differences pass, everything else fails."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from check_tables import differences  # noqa: E402


@pytest.mark.parametrize("committed, generated", [
    ("  -0.10093019739773386, 0.5,", "  -0.10093019739773382, 0.5,"),       # x86-64, ARM
    ("  1.8542998243319006e-18,", "  -3.2e-18,"),                           # a zero tap's noise
    ("  0,", "  1.1e-17,"),
])
def test_rounding_passes(committed, generated):
    assert differences(committed, generated) == []


@pytest.mark.parametrize("committed, generated", [
    ("  0.10093019739773386,", "  0.10093019740,"),
    ("  0.123456789,", "  0.123456788,"),                                   # a 32-bit float's last digit
    ("  1000000, 2,", "  1000001, 2,"),
    ("const double a1[2] = {", "const double a2[2] = {"),
    ("#define N 4", "#define N 5"),
    ("  1.5, 2.5,", "  1.5,"),
    ("  1.5,", "  1.5,\n  2.5,"),
    ("  1.5,", "  nan,"),
])
def test_changes_fail(committed, generated):
    assert differences(committed, generated)
    assert differences(generated, committed)
