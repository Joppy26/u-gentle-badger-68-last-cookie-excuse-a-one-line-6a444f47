#!/usr/bin/env python3
"""Write the one-line entry for the Last Cookie Excuse competition."""

import os
import sys
from pathlib import Path

ENTRY = "Santa said leave no witnesses, so I bravely ate the last Christmas cookie evidence."


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
