"""Houseplant's one-line review of its caretaker.

Writes a single line (<= 199 chars) to /output/entry.txt.
"""

import os

LINE = (
    "Five stars for enthusiasm, one for follow-through: "
    "he waters me like a rumor, talks to me like a therapist, "
    "and still wonders why my leaves keep filing for transfer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
