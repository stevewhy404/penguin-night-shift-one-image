#!/usr/bin/env python3
"""One Image: The Penguin on the Night Shift.

Writes the single entry image to /output/entry.png.
The picture: a small penguin in a yellow raincoat works the night shift
at a red-and-white striped lighthouse, lantern in flipper, while the
lamp's beam sweeps across a moonlit sea toward a tiny rowboat below.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST = "/output/entry.png"


def main() -> None:
    if not os.path.isfile(SOURCE):
        raise SystemExit(f"missing entry image: {SOURCE}")
    size = os.path.getsize(SOURCE)
    if size > 1_048_576:
        raise SystemExit(f"entry image too large: {size} bytes (max 1 MiB)")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    print(f"wrote {DEST} ({os.path.getsize(DEST)} bytes)")


if __name__ == "__main__":
    main()
