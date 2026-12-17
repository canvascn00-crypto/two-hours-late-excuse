#!/usr/bin/env python3
"""Two Hours Late — One Perfect Excuse — write the entry text to /output/entry.txt.

Deterministic, standard-library only, no network access. Single UTF-8
text within the 1-180 character gate.
"""

import os
from pathlib import Path

LINE = 'Boss, I overslept two hours dreaming I was already at work—and stayed because dream-you praised me.'


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    assert len(LINE.split()) < 25  # task requires under 25 words
    assert LINE.startswith("Boss") and "overslept" in LINE and "two hours" in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
