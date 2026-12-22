#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

Writes a single line (at most 100 characters) spoken by the mosquito,
naming all three required details: the time, the place in the room,
and the spot on the body it bit. No explanation, no second line.
"""

from pathlib import Path

# The three mandatory details, kept separate so the check below can
# prove each one survived into the final line.
TIME = "3:07 a.m."
ROOM_PLACE = "behind the curtain"
BITE_SPOT = "left ankle bone"

LINE = (
    f"{TIME}, {ROOM_PLACE}: I bit your {BITE_SPOT}. "
    "Notes of 2 a.m. instant noodles."
)

OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Fail loudly rather than submit an invalid or incomplete line."""
    if not 1 <= len(line) <= 100:
        raise ValueError(f"line must be 1..100 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    for label, detail in (
        ("time", TIME),
        ("room place", ROOM_PLACE),
        ("bite spot", BITE_SPOT),
    ):
        if detail not in line:
            raise ValueError(f"missing required {label}: {detail!r}")


def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
