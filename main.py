"""Christmas Day Bitcoin Call — write the entry to /output/entry.txt.

Reads entry.txt sitting next to this script and copies it unchanged to
the output path the make.fun harness grades. Nothing else is written.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
DEST = "/output/entry.txt"


def main():
    """Copy entry.txt to /output/entry.txt and report its length."""
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    with open(DEST, encoding="utf-8") as handle:
        text = handle.read()
    print("wrote %s (%d chars)" % (DEST, len(text)))


if __name__ == "__main__":
    main()


