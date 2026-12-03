#!/usr/bin/env python3
"""Entry point for news-image-20261203: copy the pre-rendered entry image
to the output directory. Stdlib only; no network.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Byte-for-byte copy: repeat runs must produce an identical file.
    shutil.copyfile(src, dst)
    print(f"entry.png copied -> {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
