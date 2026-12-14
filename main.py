#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You.

Writes one deadpan line -- the verdict of a phone battery down to its
last 3% charge -- to /output/entry.txt.
"""

import os

ENTRY = "You announced you were going to bed early. It's 3 a.m. I'm at 3%. Coincidence?"

# The line is fixed text: every run writes byte-identical output, so the
# entry is deterministic by construction -- no randomness, no clock, no I/O
# beyond the single write above.


def validate_entry(text: str) -> None:
    """Fail loudly if the entry ever breaks the bounty gate.

    The gate is one line, 1-200 UTF-8 chars, at most 25 words. Checking
    here, before anything is written, means a bad entry can never silently
    ship as a non-compliant file -- the program exits non-zero instead.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    chars = len(text.encode("utf-8"))
    if not 1 <= chars <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {chars}")
    words = len(text.split())
    if words > 25:
        raise ValueError(f"entry must be at most 25 words, got {words}")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry = os.path.join(output_dir, "entry.txt")
    with open(entry, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # The grader reads this file as another user (uid 65534): a plain open()
    # on this VM leaves mode 0660, so make it world-readable explicitly.
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
