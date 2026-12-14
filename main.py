#!/usr/bin/env python3
"""Proclamation check for Chair's Day Off.

Every home has the chair: not for sitting, but for holding clothes
in a soft geological layer.  The tiny holiday gives that chair one
night off, and the celebration is deliberately doable tonight --
thank the chair, and let one shirt spend the night on the floor in
its honor.  This validator keeps the name before the colon, the
thank-you before the shirt, and writes the holiday to
/output/entry.txt.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 140
NAME = "Chair's Day Off"
THANKS = "thank the chair that holds your clothes all year"
RITUAL = "let one shirt spend tonight on the floor in its honor"
GRANDIOSE = ("national", "international", "world", "parade", "fireworks",
             "buy", "sale", "discount")


def read_entry() -> str:
    raw = ENTRY.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("BOM detected; proclamations start clean")
    if raw.endswith((b"\n", b"\r")):
        raise SystemExit("no trailing newline; the holiday ends at the full stop")
    return raw.decode("utf-8")


def audit(line: str) -> list[str]:
    problems = []
    if "\n" in line or "\r" in line:
        problems.append("one line only; a tiny holiday needs no parade route")
    if not 1 <= len(line) <= CAP:
        problems.append(f"{len(line)} chars, cap is {CAP}")
    if not line.startswith(NAME + ":"):
        problems.append("the name comes first, then the colon, then the ritual")
    for beat in (THANKS, RITUAL):
        if beat not in line:
            problems.append(f"missing beat: {beat!r}")
    if THANKS in line and RITUAL in line:
        if line.index(THANKS) > line.index(RITUAL):
            problems.append("thank the chair before relocating the shirt")
    for word in GRANDIOSE:
        if word in line.lower():
            problems.append(f"too grand for a tiny holiday: {word}")
    if line.lower().count("chair") != 2:
        problems.append("the chair is named twice: once honored, once thanked")
    if not line.endswith("."):
        problems.append("end with a full stop; the chair is resting")
    if "tonight" not in line:
        problems.append("the ritual must be doable tonight, not someday")
    if not 20 <= len(line.split()) <= 28:
        problems.append("a name plus one breath of celebration, no filler")
    return problems


def main() -> int:
    line = read_entry()
    problems = audit(line)
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(line, encoding="utf-8")
    if (OUT / "entry.txt").read_bytes() != ENTRY.read_bytes():
        raise SystemExit("round-trip check failed: output bytes differ")
    print(f"OK: {len(line)} chars, chair officially off duty -> {OUT / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
