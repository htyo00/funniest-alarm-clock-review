"""Funniest One-Line Alarm Clock Review entry (QC rechecked).

Writes one line (111 characters, under the 140-character gate) to
/output/entry.txt: a five-star review in which the reviewer's dreams
take out a restraining order after the clock's 6:30 shriek, and the
snooze button breaks it nine minutes later.
"""

import os

ENTRY = (
    "Five stars: my dreams took out a restraining order after its "
    "6:30 shriek, and snooze breaks it in nine minutes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
