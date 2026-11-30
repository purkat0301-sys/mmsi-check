"""MMSI format, station kind and ITU MID check."""
from __future__ import annotations

import re
from dataclasses import dataclass

from .mids import MIDS


@dataclass(frozen=True)
class Result:
    raw: str
    compact: str
    ok: bool
    reason: str  # ok, empty, bad-length, bad-format, unknown-mid
    kind: str = ""  # ship, group, coast, sar-aircraft, sar-ais, associated, aton, handheld
    mid: str = ""


def compact(s: str) -> str:
    return re.sub(r"[\s\-]", "", s)


def _kind_and_mid(c: str) -> tuple[str, str] | None:
    """Return (kind, mid) or None if the pattern is not a documented MMSI form."""
    if c.startswith("00"):
        return "coast", c[2:5]
    if c.startswith("0"):
        return "group", c[1:4]
    if c.startswith("111"):
        return "sar-aircraft", c[3:6]
    if c.startswith("97"):
        return "sar-ais", c[2:5]
    if c.startswith("98"):
        return "associated", c[2:5]
    if c.startswith("99"):
        return "aton", c[2:5]
    if c.startswith("8"):
        return "handheld", c[1:4]
    if c[0] in "234567":
        return "ship", c[:3]
    return None


def check(s: str) -> Result:
    raw = s
    c = compact(s)
    if c == "":
        return Result(raw, c, False, "empty")
    if not c.isdigit():
        return Result(raw, c, False, "bad-format")
    if len(c) != 9:
        return Result(raw, c, False, "bad-length")
    parsed = _kind_and_mid(c)
    if parsed is None:
        return Result(raw, c, False, "bad-format")
    kind, mid = parsed
    if mid not in MIDS:
        return Result(raw, c, False, "unknown-mid", kind, mid)
    return Result(raw, c, True, "ok", kind, mid)
