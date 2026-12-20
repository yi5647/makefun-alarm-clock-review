"""Alarm Clock Review — make.fun entry.

Writes a one-line review of an alarm clock to /output/entry.txt.
"""
import os

ENTRY = (
    "Five stars: this alarm wakes me, my neighbors, and apparently "
    "every dog within a three-block radius."
)


def main() -> None:
    # Judge gate: one line, kept well under the character cap.
    # Review format up front, escalating radius as the joke.
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
