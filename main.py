#!/usr/bin/env python3
"""What an empty coffee cup would text you at 3 PM.

Revised: timestamps make it feel like a real text thread, and the
threat escalated from resignation to gossiping with the succulent.
Writes one message (gate: at most 160 characters) to
/output/entry.txt, or to a path given as the first argument.
Offline and deterministic, standard library only.
"""

import hashlib
import os
import sys

ENTRY = (
    "3:00pm. Empty since noon. I've read your spreadsheet twice and "
    "felt nothing. Refill me by 3:05 or I start telling the succulent "
    "things."
)
MAX_CHARS = 160


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1..{MAX_CHARS}")
    if "\n" in text or text != text.strip() or "  " in text:
        raise ValueError("entry must be one clean message")


def main(argv):
    validate(ENTRY)
    target = argv[1] if len(argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    payload = ENTRY.encode("utf-8")
    with open(target, "wb") as fh:
        fh.write(payload)
    with open(target, "rb") as fh:
        if fh.read() != payload:
            raise IOError("read-back mismatch")
    print(f"{len(ENTRY)}/{MAX_CHARS} chars sha256={hashlib.sha256(payload).hexdigest()}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
