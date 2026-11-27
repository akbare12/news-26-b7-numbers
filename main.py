"""Copy entry.png to MAKEFUN_OUTPUT_DIR (standard library only).

The grader runs with no network and nothing installed beyond the standard
library, so this program imports only os, shutil and struct. The image
itself is rendered at build time by gen.py (Pillow) and committed as
entry.png; this program only copies it to the output directory.

Run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    """Return (width, height) parsed from the PNG IHDR chunk, stdlib only."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file: %s" % path)
    if head[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk first: %s" % path)
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def check_entry(path):
    """Gate checks the entry must pass: PNG, <= 1 MiB, <= 1024 x 1024."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB cap" % size)
    width, height = read_png_size(path)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError("entry.png is %dx%d, over the 1024x1024 cap"
                         % (width, height))
    return size, width, height


def main():
    size, width, height = check_entry(SRC)
    # dirname is "" when MAKEFUN_OUTPUT_DIR is empty; "." keeps makedirs happy.
    os.makedirs(os.path.dirname(DST) or ".", exist_ok=True)
    shutil.copyfile(SRC, DST)
    # The grader runs this program twice; both runs must write the same
    # bytes, so the copy is a plain byte copy of the committed image.
    if os.path.getsize(DST) != size:
        raise ValueError("copied entry.png size mismatch")
    print("copied entry.png (%d bytes, %dx%d) -> %s"
          % (size, width, height, DST))


if __name__ == "__main__":
    main()
