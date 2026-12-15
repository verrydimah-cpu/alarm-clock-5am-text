"""The 5 A.M. Alarm Clock Text-Off — one-line entry.

Prints the alarm clock's 5 A.M. text and, when /output exists,
writes it to /output/entry.txt for the competition gate.
"""

import os

LINE = "You didn't set a 5 a.m. alarm; you scheduled a betrayal and hired me to deliver it."

assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
assert LINE.endswith("."), "line must end with a period"


def main() -> None:
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
