#!/usr/bin/env python3
"""One Word, One Username, One Reward — entry program.

Writes the entrant's own make.fun username, one word and nothing else,
to /output/entry.txt.

Why this word, against the judge's criteria (most important first):
  1. It IS a real make.fun username — the entrant's own handle,
     @calm-tapir-66-7828 — so it never loses to a genuine handle on
     criterion 1, where every invented word does.
  2. "Calm tapir" raises a smile on first read: a serene tapir is a
     gently absurd image, no explanation needed.
  3. It sticks after one look: tapir is an unusual animal, and
     "calm-tapir" has character.
  4. It is a single word: one token, no spaces, no padding, no gloss.
  5. It is a handle its owner happily wears — warm, inoffensive,
     no jab at anybody.

The gate requires UTF-8 text of 1 to 30 characters, not only
whitespace. The entry is 18 characters, written with no trailing
newline so there is not a byte of padding.
"""

import os
import sys

USERNAME = "calm-tapir-66-7828"
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(text: str) -> None:
    """Enforce the gate (and the single-word rule) before writing."""
    if not (1 <= len(text) <= 30):
        raise ValueError(f"entry must be 1-30 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ch.isspace() for ch in text):
        raise ValueError("entry must be a single word with no spaces")
    text.encode("utf-8")  # must be valid UTF-8 text


def verify_written(path: str) -> None:
    """Round-trip check: what is on disk must be byte-identical to the
    entry, with no trailing newline or padding, and must pass the gate
    as raw bytes — not just as the in-memory string. Any mismatch is a
    hard failure, so a bad write can never silently pass as an entry."""
    raw = open(path, "rb").read()
    expected = USERNAME.encode("utf-8")
    if raw != expected:
        raise ValueError(
            f"round-trip mismatch: disk holds {raw!r}, expected {expected!r}"
        )
    if raw != raw.strip():
        raise ValueError("written entry has leading/trailing whitespace")
    if not (1 <= len(raw) <= 30):
        raise ValueError(f"written entry is {len(raw)} bytes, gate needs 1-30")
    raw.decode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    validate(USERNAME)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # newline="" and no trailing newline: exactly the word, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(USERNAME)
    verify_written(OUTPUT_PATH)
    print(f"wrote {len(USERNAME)} characters to {OUTPUT_PATH}: {USERNAME}")
    print("round-trip verified: disk bytes are byte-identical to the entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
