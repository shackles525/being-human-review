#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins — a make.fun entry.

The program writes one single-sentence review of being human, at most
25 words and 180 characters and closing with a star rating, to
/output/entry.txt, then prints exactly what it wrote.
"""

import os
import pathlib

# The review: gorgeous open world, punishing save system,
# mandatory sleep cycle, random back-pain debuffs,
# and a tutorial that lasts until you are legally an adult.
TEXT = (
    "Being human has stunning graphics, no save points, mandatory sleep, "
    "random back pain, and an 18-year tutorial — 2/5 stars."
)

OUTPUT_DIR = pathlib.Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    """Write the review to /output/entry.txt and print it back."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(TEXT, encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    printed = OUTPUT_FILE.read_text(encoding="utf-8").strip()
    assert printed == TEXT, "entry file must hold exactly the review"
    print(printed)


if __name__ == "__main__":
    main()
