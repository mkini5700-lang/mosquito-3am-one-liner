#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

The entry is a single line, at most 100 characters, spoken by the
mosquito that found its target at 3 a.m. It names all three details
the bounty requires -- the time, the place in the room, and where on
the body it bit -- and stops there: no explanation, no second line,
no quotation marks wrapped around the whole line.

The three details live as separate constants so the validator can
prove each one survived into the composed line, in order, before
anything is written to /output/entry.txt.
"""

import re
from pathlib import Path

# Mandatory details, in the order they appear in the line.
TIME = "3:07 a.m."
ROOM_PLACE = "behind the curtain"
BITE_SPOT = "left ankle bone"

# The sommelier tasting note is the punchline; it only works because
# the bite spot and the 2 a.m. noodles make the "vintage" specific.
TASTING_NOTE = "Notes of 2 a.m. instant noodles."

LINE = f"{TIME}, {ROOM_PLACE}: I bit your {BITE_SPOT}. {TASTING_NOTE}"

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 100
TIME_PATTERN = re.compile(r"^3:\d{2} a\.m\.")


def validate(line: str) -> None:
    """Fail loudly rather than write an invalid or incomplete line."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1..{MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if line != line.strip():
        raise ValueError("line must not carry leading or trailing whitespace")
    if line[:1] in "\"'" or line[-1:] in "\"'":
        raise ValueError("line must not be wrapped in quotation marks")
    if not TIME_PATTERN.match(line):
        raise ValueError("line must open with the 3 a.m. time")
    positions = []
    for label, detail in (
        ("time", TIME),
        ("room place", ROOM_PLACE),
        ("bite spot", BITE_SPOT),
    ):
        index = line.find(detail)
        if index < 0:
            raise ValueError(f"missing required {label}: {detail!r}")
        positions.append(index)
    if positions != sorted(positions):
        raise ValueError("time, room place and bite spot must appear in order")
    if not line.endswith(TASTING_NOTE):
        raise ValueError("line must end on the tasting-note punchline")


def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
