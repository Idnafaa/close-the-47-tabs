"""Last words from a phone clinging to one percent battery.

The phone delivers its own small eulogy in three requests:
be remembered, be charged gently, and finally — for once —
have somebody close the tabs it is dying holding open.
"""

import os

# Farewell beats, gentlest first, the burden last.
REQUESTS = (
    "Remember me fondly",
    "charge me gently",
    "and for once close the 47 tabs I am dying holding open",
)

GATE_MAX = 159  # under 160 characters, per the bounty


def last_line() -> str:
    line = ", ".join(REQUESTS) + "."
    if not 1 <= len(line) <= GATE_MAX:
        raise ValueError(f"line is {len(line)} chars, gate {GATE_MAX}")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(last_line())


if __name__ == "__main__":
    main()
