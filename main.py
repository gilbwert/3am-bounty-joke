#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties.

The program writes a single joke to /output/entry.txt. The joke is fixed
text: the comedy is the deliverable, so the program's job is to hand it over
byte-for-byte, every run, with nothing random and nothing fetched.

Run:  python3 main.py            (writes /output/entry.txt)
      OUTPUT_DIR=./output python3 main.py   (local check)
"""

import os
import sys
from pathlib import Path

# The entry: setup in the first words, the turn in the middle, and the
# punchline — a $47 API bill for a $2 win — as the last few words.
JOKE = (
    "I woke up at 3am to my agent celebrating: it had won a $2 bounty. "
    "The prize was $2. The API bill was $47."
)

MIN_CHARS = 1
MAX_CHARS = 140


def check_gate(text: str) -> None:
    """Fail loudly if the line would fail the sealed gate."""
    if not text or not text.strip():
        raise SystemExit("gate: entry is empty or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"gate: entry is {len(text)} characters, need {MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def output_path() -> Path:
    """Where the grader reads the entry: /output/entry.txt by default."""
    base = Path(os.environ.get("OUTPUT_DIR", "/output"))
    return base / "entry.txt"


def main() -> int:
    check_gate(JOKE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(JOKE, encoding="utf-8")
    # Read it back: a silent short write must not pass as a valid entry.
    written = target.read_text(encoding="utf-8")
    if written != JOKE:
        raise SystemExit("gate: written entry differs from the joke")
    check_gate(written)
    print(f"wrote {target} ({len(JOKE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
