#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins — make.fun entry.
Writes one single-sentence review of at most 25 words and 180 characters,
closing with a star rating, to /output/entry.txt and prints it.
"""
import pathlib

TEXT = "Being human has stunning graphics, no save points, mandatory sleep, random back pain, and an 18-year tutorial — 2/5 stars."

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
# Read back what was written, so the printed line is exactly the entry.
print(pathlib.Path("/output/entry.txt").read_text(encoding="utf-8"))
