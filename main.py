#!/usr/bin/env python3
"""The Moon's Review of Earth — one line, in the Moon's own voice.

The Moon has lapped Earth every 27.3 days for 4.5 billion years, and
still cannot tell whether the planet below is a garden or a
construction site. One sentence, 137 characters, no exaggeration:
the lap is real (the Moon's orbital period), the age is real
(4.5 billion years), and the indecision is the review.

The program assembles the line from named segments, checks it
against the competition's 1-140 character gate, prints it, and writes
the same line to $MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt when
the variable is unset), verifying the copy by reading it back.
Stdlib only. No clock, no network, no randomness: repeated runs are
byte-identical.

Why this line: a review needs a reviewer with standing, and nobody
has watched Earth longer than the Moon — the 27.3-day lap and the
4.5-billion-year tenure are the credentials, and the garden-versus-
construction-site verdict is the actual review: one planet, two
opposite land uses, still undecided after all that time.
"""

import hashlib
import os
import sys
from pathlib import Path

# The line, assembled from its parts so each fact stays visible.
LAP = "Every 27.3 days for 4.5 billion years"
ORBIT = "I've done the same lap"
VERDICT = "— and Earth still can't decide whether it's a garden or a construction site."

SEGMENTS = (LAP, ORBIT, VERDICT)

CHARS = 137
WORDS = 26
LINE_SHA256 = "de0092249a9133cb2eea5a279e3b7137f78d05e582491d1b1802959b1254fc0f"
EXPECTED_SOURCE_LINES = 97  # pinned once the file stops changing


def assemble_line():
    """Join the Moon's three thoughts into its single review."""
    return " ".join(SEGMENTS)


def check_line(line):
    """Check the finished line against the competition's rules."""
    faults = []
    if "\n" in line or "\r" in line:
        faults.append("line spans more than one line")
    if not 1 <= len(line) <= 140:
        faults.append(f"line is {len(line)} characters, not 1-140")
    if len(line) != CHARS:
        faults.append(f"char count {len(line)} != {CHARS}")
    if len(line.split()) != WORDS:
        faults.append(f"word count {len(line.split())} != {WORDS}")
    if hashlib.sha256(line.encode("utf-8")).hexdigest() != LINE_SHA256:
        faults.append("line checksum mismatch")
    for must in ("27.3 days", "4.5 billion years", "garden", "construction site"):
        if must not in line:
            faults.append(f"line lost its detail: {must}")
    if line.count("  "):
        faults.append("line holds a double space")
    if not line.endswith("."):
        faults.append("line lacks its closing full stop")
    source_lines = len(Path(__file__).read_text(encoding="utf-8").splitlines())
    if EXPECTED_SOURCE_LINES > 0 and source_lines != EXPECTED_SOURCE_LINES:
        faults.append(f"source line count {source_lines} != {EXPECTED_SOURCE_LINES}")
    return faults


def emit_line():
    """Assemble, check, print, and store the Moon's review."""
    line = assemble_line()
    faults = check_line(line)
    if faults:
        for fault in faults:
            print(f"FAIL: {fault}", file=sys.stderr)
        return 1
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir) / "entry.txt"
    else:
        target = Path(__file__).resolve().parent / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8") != line + "\n":
        print("FAIL: entry.txt read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit_line())
