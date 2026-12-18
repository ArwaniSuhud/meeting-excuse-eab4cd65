#!/usr/bin/env python3
"""Write one excuse line for the make.fun meeting-excuse bounty."""

import os
import sys

EXCUSE = (
    "Sorry, I confidently dismissed all three reminders like they were "
    "meant for a much more responsible coworker."
)


def main() -> None:
    target = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
