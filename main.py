#!/usr/bin/env python3
"""Entry point: copy the pre-rendered front page to the output directory.

Standard library only. The image was drawn by draw.py (Pillow, build time)
and committed as entry.png; this program just copies those bytes, so two
runs always produce identical output.
"""
import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
