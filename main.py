"""The Christmas tree's complaint on Christmas morning, in one line.

Writes the single line to /output/entry.txt for the sealed gate
(UTF-8, 1-200 characters, not only white space).
"""

import os

LINE = (
    "It's 6 a.m. and since Dec 1 I've held 87 ornaments, blinking lights "
    "and a star leaning like it's drunk, my water bowl dry since Tuesday, "
    "the cat asleep in me — next year, decorate the cat."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
