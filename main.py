"""Write the two-hours-late excuse to /output/entry.txt.

The entry is one perfect excuse to a boss for arriving two hours
late, in under 25 words. It must stay within the 180-character
gate for this bounty.
"""

import os
from pathlib import Path

TEXT = (
    "Boss, I overslept two hours dreaming I was already at work—and "
    "stayed because dream-you praised me."
)
MAX_CHARS = 180  # platform gate for this bounty
MAX_WORDS = 25


def main() -> None:
    assert len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars, gate is {MAX_CHARS}"
    assert len(TEXT.split()) < MAX_WORDS, "entry must be under 25 words"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
