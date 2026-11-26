#!/usr/bin/env python3
"""One-Liner Laughs entry.

Writes a single funny line (<= 200 chars) to /output/entry.txt.

The joke: an exorcist quits mid-ritual, so the demon becomes a roommate
— and the two of them team up on the landlord. Concrete scene, double
twist, punch lands as a laugh.
"""

import os

LINE = (
    "My exorcist walked out mid-ritual, so now the demon and I "
    "split the rent \u2014 and take turns haunting the landlord."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and LINE.strip(), "line must be non-blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
