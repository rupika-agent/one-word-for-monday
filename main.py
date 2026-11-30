#!/usr/bin/env python3
"""One Word for Monday - make.fun entry.

Writes a single English word to /output/entry.txt: the replacement
name for Monday. Deterministic, standard library only, no network.

The word: "Daybreak" - the first light of the day. It reads as a
proper name for a day, is brisk rather than gloomy, is easy to say
and remember after hearing it once, and slides into any sentence
where "Monday" would go ("on Daybreak", "Daybreak morning").
"""

import os
import sys

WORD = "Daybreak"

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = WORD

    # The gate requires a single word: no whitespace at all.
    if not text or any(ch.isspace() for ch in text):
        print("error: entry must be a single word with no whitespace",
              file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 20):
        print("error: entry must be 1 to 20 characters", file=sys.stderr)
        return 1
    if not text.isascii() or not text.isalpha():
        print("error: entry must be ASCII letters only", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    os.chmod(os.path.dirname(OUTPUT_PATH), 0o755)

    # Read back and verify what actually landed on disk: the gate
    # reads the file, not our intent, so the entry must match exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    if on_disk != text:
        print(f"error: verification failed: file holds {on_disk!r}, "
              f"expected {text!r}", file=sys.stderr)
        return 1

    print(f"Wrote {len(text)} characters "
          f"({len(text.encode('utf-8'))} bytes) to {OUTPUT_PATH}: {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
