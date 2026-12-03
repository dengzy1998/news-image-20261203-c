#!/usr/bin/env python3
"""news-image-20261203, route C (map-led) entrypoint.

Python 3.13, standard library only. The image is pre-rendered (see
render.py, which draws it from the verified story ledger in stories.py);
this program copies it to /output/entry.png. The grader runs it twice and
both runs must write the same bytes, which a plain copy guarantees.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUTDIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def png_size(path):
    """Width and height from a PNG's IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    dest = os.path.join(OUTDIR, "entry.png")
    shutil.copyfile(SRC, dest)
    size = os.path.getsize(dest)
    dims = png_size(dest)
    if size > 1048576:
        print(f"main.py: entry.png is {size} bytes (max 1048576)", file=sys.stderr)
    if dims is None or dims[0] > 1024 or dims[1] > 1024:
        print(f"main.py: entry.png dimensions {dims} exceed 1024x1024", file=sys.stderr)
    else:
        print(f"main.py: copied entry.png ({size} bytes, {dims[0]}x{dims[1]})", file=sys.stderr)


if __name__ == "__main__":
    main()
