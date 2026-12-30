"""Push to talk: none, or Hamlib's rigctld over TCP. SPDX-License-Identifier: MIT

rigctld speaks a line protocol. Set commands answer "RPRT 0" (or "RPRT -n" on error), get commands
answer their value lines. The commands used here:

    T <n>   key (n = 1, or 2/3 for mic/data PTT where the rig has them); T 0 unkeys
    t       read PTT state
    f       read frequency in Hz
    m       read mode and passband (two lines)

Safety, wherever push to talk is used:
- the band guard refuses to key outside the amateur bands (unless the operator allows any
  frequency) and always refuses the aviation band;
- unkey() is retried and checked, and close() unkeys first;
- the session's watchdog (session.py) unkeys after PttSettings.max_tx_s whatever else happens.
"""
from __future__ import annotations

import socket
import threading
import time
from typing import Protocol


class PttError(RuntimeError):
    pass


class BandRefused(PttError):
    pass


# US amateur allocations in Hz (FCC Part 97.301), edges inclusive. One band per line.
AMATEUR_BANDS_HZ = (
    (135_700, 137_800),            # 2200 m
    (472_000, 479_000),            # 630 m
    (1_800_000, 2_000_000),        # 160 m
    (3_500_000, 4_000_000),        # 80 m
    (5_330_500, 5_406_400),        # 60 m channels' span
    (7_000_000, 7_300_000),        # 40 m
    (10_100_000, 10_150_000),      # 30 m
    (14_000_000, 14_350_000),      # 20 m
    (18_068_000, 18_168_000),      # 17 m
    (21_000_000, 21_450_000),      # 15 m
    (24_890_000, 24_990_000),      # 12 m
    (28_000_000, 29_700_000),      # 10 m
    (50_000_000, 54_000_000),      # 6 m
    (144_000_000, 148_000_000),    # 2 m
    (219_000_000, 225_000_000),    # 1.25 m
    (420_000_000, 450_000_000),    # 70 cm
    (902_000_000, 928_000_000),    # 33 cm
    (1_240_000_000, 1_300_000_000),  # 23 cm
)
AIRBAND_HZ = (108_000_000, 137_000_000)


def in_amateur_band(hz: float) -> bool:
    return any(lo <= hz <= hi for lo, hi in AMATEUR_BANDS_HZ)


def check_frequency(hz: float | None, allow_any: bool = False) -> str | None:
    """Raise BandRefused where keying isn't allowed; return a warning string or None."""
    if hz is None:
        return "frequency unknown: the rig didn't say"
    if AIRBAND_HZ[0] <= hz <= AIRBAND_HZ[1]:
        raise BandRefused(f"{hz / 1e6:.4f} MHz is in the aviation band: never transmit there")
    if not in_amateur_band(hz):
        if allow_any:
            return f"{hz / 1e6:.4f} MHz is outside the amateur bands (allowed by setting)"
        raise BandRefused(f"{hz / 1e6:.4f} MHz is outside the amateur bands")
    return None


class Ptt(Protocol):
    name: str

    def key(self) -> None: ...

    def unkey(self) -> None: ...

    def is_keyed(self) -> bool | None: ...

    def frequency_hz(self) -> float | None: ...

    def mode(self) -> str | None: ...

    def close(self) -> None: ...


class NullPtt:
    """No radio control: the operator keys by hand (or VOX). Remembers state for the display."""
    name = "none"

    def __init__(self):
        self.keyed = False
        self.history: list[tuple[float, bool]] = []

    def key(self) -> None:
        self.keyed = True
        self.history.append((time.time(), True))

    def unkey(self) -> None:
        self.keyed = False
        self.history.append((time.time(), False))

    def is_keyed(self) -> bool | None:
        return self.keyed

    def frequency_hz(self) -> float | None:
        return None

    def mode(self) -> str | None:
        return None

    def close(self) -> None:
        if self.keyed:
            self.unkey()


class RigctlNetPtt:
    """rigctld over TCP (Hamlib's NET rigctl, model 2 on the client side)."""
    name = "rigctl"

    def __init__(self, host: str = "127.0.0.1", port: int = 4532, ptt_value: int = 1,
                 timeout_s: float = 2.0):
        if ptt_value not in (1, 2, 3):
            raise ValueError("ptt_value must be 1, 2 or 3")
        self.host, self.port, self.ptt_value, self.timeout_s = host, int(port), int(ptt_value), timeout_s
        self._sock: socket.socket | None = None
        self._buf = b""
        self._lock = threading.Lock()
        self.keyed = False

    # ------------------------------------------------------------ wire
    def _connect(self) -> socket.socket:
        if self._sock is None:
            try:
                self._sock = socket.create_connection((self.host, self.port), timeout=self.timeout_s)
            except OSError as e:
                raise PttError(f"can't reach rigctld at {self.host}:{self.port}: {e}") from e
            self._sock.settimeout(self.timeout_s)
            self._buf = b""
        return self._sock

    def _drop(self) -> None:
        if self._sock is not None:
            try:
                self._sock.close()
            except OSError:
                pass
        self._sock = None
        self._buf = b""

    def _line(self, s: socket.socket) -> str:
        while b"\n" not in self._buf:
            chunk = s.recv(4096)
            if not chunk:
                raise PttError("rigctld closed the connection")
            self._buf += chunk
        line, self._buf = self._buf.split(b"\n", 1)
        return line.decode("ascii", "replace").strip()

    def command(self, cmd: str, n_lines: int = 1) -> list[str]:
        """Send one command; return its reply lines. An "RPRT -n" reply raises PttError. One
        retry on a dropped connection."""
        with self._lock:
            out: list[str] = []
            for attempt in (0, 1):
                try:
                    s = self._connect()
                    s.sendall((cmd + "\n").encode("ascii"))
                    out = [self._line(s)]
                    if not out[0].startswith("RPRT"):
                        while len(out) < n_lines:
                            out.append(self._line(s))
                    break
                except (OSError, PttError) as e:
                    self._drop()
                    if attempt:
                        raise PttError(f"rigctld '{cmd}': {e}") from e
            if out[0].startswith("RPRT"):
                parts = out[0].split()
                code = int(parts[1]) if len(parts) > 1 and parts[1].lstrip("-").isdigit() else -1
                if code != 0:
                    raise PttError(f"rigctld refused '{cmd}': {out[0]}")
            return out

    # ------------------------------------------------------------ Ptt
    def key(self) -> None:
        self.command(f"T {self.ptt_value}")
        self.keyed = True

    def unkey(self, tries: int = 3) -> None:
        err: Exception | None = None
        for _ in range(tries):
            try:
                self.command("T 0")
                st = self.is_keyed()
                if st is False or st is None:
                    self.keyed = False
                    return
            except PttError as e:
                err = e
            time.sleep(0.1)
        raise PttError(f"could not confirm unkey: {err or 'radio still reports PTT on'}")

    def is_keyed(self) -> bool | None:
        try:
            v = self.command("t")[0]
            return bool(int(v))
        except (PttError, ValueError):
            return None

    def frequency_hz(self) -> float | None:
        try:
            return float(self.command("f")[0])
        except (PttError, ValueError):
            return None

    def mode(self) -> str | None:
        try:
            m = self.command("m", 2)
            return f"{m[0]} {m[1]} Hz" if len(m) > 1 else m[0]
        except PttError:
            return None

    def close(self) -> None:
        try:
            if self.keyed:
                self.unkey()
        finally:
            self._drop()


def make_ptt(settings) -> Ptt:
    """From config.PttSettings."""
    if settings.kind == "rigctl":
        return RigctlNetPtt(settings.host, settings.port, settings.ptt_value)
    return NullPtt()
