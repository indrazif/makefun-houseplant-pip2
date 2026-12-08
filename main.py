#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You: the one-line performance review
a houseplant writes about its caretaker, in the plant's own voice — honest
about the watering, the light and the neglect.

Writes the line (1..199 characters, one line) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 199

# Facts the review is built on — kept as constants so the line and the
# checks below can never drift apart silently.
COLA_WATERINGS = 11          # Gary watered the fern with flat cola
WINDOWLESS_MONTHS = 1        # ...then parked it in a windowless bathroom
PLANT_NAME = "Bartholomew"   # the fern signs the review with his own name
LAWYER = "the cactus"        # counsel for the plaintiffs, already retained
NUM_WORDS = {1: "one", 11: "eleven"}

LINE = (
    "Gary watered me with flat cola eleven times, kept me in a windowless "
    "bathroom for a month, and wonders why I gossip. I am Bartholomew the "
    "fern. The cactus has already hired a lawyer."
)


def _facts_match_line() -> bool:
    """The constants above must be the facts the line actually states."""
    return (
        NUM_WORDS[COLA_WATERINGS] in LINE
        and NUM_WORDS[WINDOWLESS_MONTHS] in LINE.replace("a month", "one month")
        and "windowless" in LINE
        and "cola" in LINE
        and PLANT_NAME in LINE
        and LAWYER in LINE.lower()
    )


def main() -> None:
    if not _facts_match_line():
        sys.exit("entry line no longer matches the stated facts")
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
