#!/usr/bin/env python3
"""Write one excuse note in the alarm clock's own voice.

Drafts considered (all clock-voiced, snooze-blaming, smug):
- I rang, he snoozed nine times, I became furniture.
- I set a tiny alarm for myself and snoozed it too.
- Nine snoozes in, I stopped alarming and started enabling.
The union/strike twist below landed sharpest: the clock owns the
blame, the snooze count escalates, and the payoff is its smug strike.
"""

import os
import sys

ENTRY = (
    "Dear boss, I rang at 6:00, he snoozed me nine times, so I "
    "unionized, went silent, and watched him oversleep. He's late. "
    "I'm on strike. \u2014 His alarm clock"
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(output))
    os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
