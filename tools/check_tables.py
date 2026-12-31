"""Compare the committed C tables with freshly generated ones (make check-tables).

  python3 tools/check_tables.py COMMITTED_DIR GENERATED_DIR FILE...

Everything must be the same text except floating-point numbers, which may differ in their last
digits: numpy, scipy and libm round some results differently on x86-64 and ARM (the half-band
FIR of c/sotto_hiss_tables.c comes out one unit in the last place apart). Integers, so all the
fixed-point tables, must match exactly.
SPDX-License-Identifier: MIT"""
import math
import os
import re
import sys

NUMBER = re.compile(r"((?<![\w.])[-+]?\d+(?:\.\d*)?(?:[eE][-+]?\d+)?(?![\w.]))")
REL = 1e-13             # some 500 units in the last place of a double; the tables of 32-bit floats have 9 digits
ABS = 1e-16             # the FIR's zero taps, which come out as rounding noise near 1e-17


def is_float(s):
    return any(c in s for c in ".eE")


def same_line(a, b):
    if a == b:
        return True
    a, b = NUMBER.split(a), NUMBER.split(b)         # text at even places, numbers at odd ones
    if len(a) != len(b) or a[::2] != b[::2]:
        return False
    return all(x == y or ((is_float(x) or is_float(y))
                          and math.isclose(float(x), float(y), rel_tol=REL, abs_tol=ABS))
               for x, y in zip(a[1::2], b[1::2]))


def differences(committed, generated):
    """(line number, committed line, generated line) of each line that differs"""
    a, b = committed.splitlines(), generated.splitlines()
    n = max(len(a), len(b))
    a += [None] * (n - len(a))
    b += [None] * (n - len(b))
    return [(i + 1, x, y) for i, (x, y) in enumerate(zip(a, b))
            if x is None or y is None or not same_line(x, y)]


def main(committed, generated, files):
    stale = []
    for name in files:
        with open(os.path.join(committed, name)) as f, open(os.path.join(generated, name)) as g:
            diff = differences(f.read(), g.read())
        if diff:
            stale.append(name)
            print(f"{name}: {len(diff)} lines differ")
            for i, x, y in diff[:5]:
                print(f"  line {i}\n    committed: {x}\n    generated: {y}")
    if stale:
        print("stale generated tables: " + " ".join(stale) + " (run make tables, commit them)")
        return 1
    print("generated tables match the generators")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2], sys.argv[3:]))
