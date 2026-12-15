"""Write one technically-true excuse for being late to /output/entry.txt.

The joke rests on a distinction that really happens: reaching a
building's address is not the same as reaching its one open entrance,
which can sit on the far side of the block.
"""

import os

EXCUSE = (
    "Sorry I'm late: I arrived at the building at 8:52 and at its only "
    "open door at 9:07 \u2014 the address was punctual, the entrance was hiding."
)

MAX_CHARS = 180


def check(line: str) -> str:
    """Return the line unchanged if it obeys the one-line, 180-char gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, limit is {MAX_CHARS}")
    if not line.strip():
        raise ValueError("excuse must not be blank")
    return line


def main() -> None:
    line = check(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{line}  [{len(line)} chars]")


if __name__ == "__main__":
    main()
