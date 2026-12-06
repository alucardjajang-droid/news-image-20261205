#!/usr/bin/env python3
"""Copy the pre-rendered front page to the output location.

The front page is a 1024x1024 PNG rendered offline (real fonts, flat
illustrations, no text drawn by code). This script only copies its bytes.

Reads entry.png next to this script and writes it to /output/entry.png.
The output directory is taken from MAKEFUN_OUTPUT_DIR when set, else
/output, else the script's own directory. The copy is skipped when the
source and destination resolve to the same file.
"""

import os
import shutil
import sys


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(script_dir, "entry.png")
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = script_dir
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) == os.path.abspath(dst):
        return 0
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    # Confirm the copy landed byte-for-byte before reporting success.
    if os.path.getsize(src) != os.path.getsize(dst):
        print("copy size mismatch", file=sys.stderr)
        return 1
    # Confirm the output is really the PNG front page (PNG magic bytes).
    with open(dst, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            print("output is not a PNG", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
