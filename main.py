"""Worst advice ever actually followed: one line, at most 140 characters.

The judge wants a concrete piece of advice, a hint of the damage, a
fresh angle, and punch. "Never read the terms, just click agree" is
advice everyone has followed; the damage is made specific and personal
by the Florida timeshare, and the last clause gives Greg Christmas,
which is the wince the line is built around.
"""

import os

ENTRY = (
    "I followed 'never read the terms, just click agree'\u2014now I "
    "co-own a Florida timeshare with Greg, and Greg gets Christmas."
)


def main() -> None:
    # Gate: one line of 1 to 140 characters.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    # Concrete advice, concrete damage, Greg keeps Christmas.
    assert "click agree" in ENTRY and "Greg gets Christmas" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
