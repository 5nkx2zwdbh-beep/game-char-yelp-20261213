#!/usr/bin/env python3
"""A game character reviews the player holding the controller.

One star. The elixirs are hoarded for a final boss who is
apparently never final enough, the health bar is a rumour,
and a tragic backstory gets skipped like a pre-roll ad.
Standard library only, deterministic, no network.
Revised after gate check: 134 chars, rating asserted.
"""

import os
from pathlib import Path

LINE = (
    "1/5 stars: hoards 94 mega-elixirs 'for the final boss', makes me "
    "fight him at 12% HP, and skips my tragic backstory like a YouTube ad."
)
MAX_CHARS = 199
ANCHORS = ("stars", "elixir", "final boss")


def validate(line):
    """Gate: single trimmed line, cap held, star rating present."""
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars over the {MAX_CHARS} gate")
    lowered = line.lower()
    missing = [word for word in ANCHORS if word not in lowered]
    if missing:
        raise ValueError(f"anchors missing: {missing}")
    if "1/5" not in line:
        raise ValueError("the review lost its star rating")
    return line


def main():
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"review posted, {len(line)} chars, would not respawn")


if __name__ == "__main__":
    main()
