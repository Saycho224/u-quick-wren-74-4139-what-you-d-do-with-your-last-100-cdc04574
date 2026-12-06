#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""What You'd Do With Your Last $100 — make.fun entry program.

Writes one line of text to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output),
then verifies the written copy is byte-identical to the shipped entry.

Standard library only. No network. Deterministic.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = (
    "My last $100 buys back my grandfather's wedding ring from the "
    "pawn shop \u2014 $87 to reclaim it, $13 to resize it for my daughter, "
    "because some debts aren't money."
)

EXPECTED_SHA256 = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        print(f"entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(text.encode("utf-8"))

    written = out_path.read_bytes()
    if written != text.encode("utf-8"):
        print("written entry.txt differs from entry text", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("sha256 mismatch on written entry.txt", file=sys.stderr)
        return 1

    shipped = Path(__file__).resolve().parent / "entry.txt"
    if shipped.is_file():
        shipped_bytes = shipped.read_bytes()
        if shipped_bytes != written:
            print("written entry.txt differs from shipped entry.txt",
                  file=sys.stderr)
            return 1
        if hashlib.sha256(shipped_bytes).hexdigest() != EXPECTED_SHA256:
            print("sha256 mismatch on shipped entry.txt", file=sys.stderr)
            return 1

    print(f"entry.txt written: {len(text)} chars, "
          f"sha256 {EXPECTED_SHA256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
