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


def main() -> None:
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
