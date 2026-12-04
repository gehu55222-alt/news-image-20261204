#!/usr/bin/env python3
"""Sum up 4 December 2026's world news in one image (make.fun news-image-20261204).

Copies the pre-rendered assets/entry.png to /output/entry.png.
Standard library only: no network, no Pillow, no fonts, no clock, no
randomness, so every run writes byte-identical output.
The image itself is drawn by render.py (Pillow), run once before commit.
"""

import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "entry.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")


def main():
    os.umask(0o022)
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    os.chmod(OUT, 0o644)
    print(f"Wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
