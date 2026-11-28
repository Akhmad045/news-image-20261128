"""Deliver the 28 November front page as /output/entry.png.

The picture ships in this repository as entry.png. This program copies
those bytes to the grading location and proves the copy is exact, using
only the Python standard library.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ORIGINAL = os.path.join(HERE, "entry.png")
DESTINATION = "/output/entry.png"
PNG_HEAD = b"\x89PNG\r\n\x1a\n"
ONE_MIB = 1024 * 1024


def sha_of(data):
    return hashlib.sha256(data).hexdigest()


def main():
    with open(ORIGINAL, "rb") as handle:
        picture = handle.read()
    if not picture.startswith(PNG_HEAD):
        sys.exit("entry.png is not a PNG file")
    if len(picture) > ONE_MIB:
        sys.exit("entry.png exceeds the 1 MiB limit")
    width = int.from_bytes(picture[16:20], "big")
    height = int.from_bytes(picture[20:24], "big")
    if width > 1024 or height > 1024:
        sys.exit("entry.png is larger than 1024 by 1024 pixels")
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "wb") as handle:
        handle.write(picture)
    with open(DESTINATION, "rb") as handle:
        written = handle.read()
    if sha_of(written) != sha_of(picture):
        sys.exit("the copy in /output differs from entry.png")
    print("delivered", DESTINATION, ":", len(picture), "bytes, sha256",
          sha_of(picture))


main()
