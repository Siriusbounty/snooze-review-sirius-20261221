#!/usr/bin/env python3
"""Write the snooze excuse to /output/entry.txt.

The joke treats the extra nine minutes not as laziness but as a
workplace ritual: the sleeper was reviewing the dreams' performance,
and the dreams themselves requested more time.
"""

import os

LINE = (
    "I wasn't hitting snooze, I was giving my dreams a nine-minute "
    "performance review and they asked for an extension."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1 to 200 UTF-8 characters.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError("entry must be one line of 1 to 200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
