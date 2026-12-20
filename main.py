"""World's Worst Guard Dog: The Snack Heist — make.fun entry.

Renders one original, completely wordless comedic image (1024x1024 PNG)
to /output/entry.png: a dopey, proud guard dog boosting a smug
raccoon's overflowing snack sack on the kitchen counter.

Standard library only (own rasterizer + PNG encoder), no network, no
randomness, no clock: two runs are byte-identical.
"""

import os
import struct
import zlib

from canvas import Canvas
from scene import WALL, draw

OUTPUT_PATH = "/output/entry.png"
SIZE = 1024          # gate: exactly 1024x1024 here, at most 1 MiB
SUPERSAMPLE = 2      # draw at 2048, box-downsample for clean edges


def _chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


def encode_png(width, height, rgb):
    """Encode 8-bit RGB pixels as a PNG (filter 0 rows, zlib)."""
    stride = width * 3
    raw = b"".join(b"\x00" + rgb[y * stride:(y + 1) * stride]
                   for y in range(height))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n"
            + _chunk(b"IHDR", ihdr)
            # flat shapes compress far under the 1 MiB gate
            + _chunk(b"IDAT", zlib.compress(raw, 9))
            + _chunk(b"IEND", b""))


def render_png():
    canvas = Canvas(SIZE * SUPERSAMPLE, SIZE * SUPERSAMPLE, WALL)
    draw(canvas)
    width, height, rgb = canvas.downsample2()
    assert (width, height) == (SIZE, SIZE)
    return encode_png(width, height, rgb)


def main():
    png = render_png()
    assert len(png) <= 1024 * 1024, len(png)  # gate: at most 1 MiB
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(png)
    print(f"wrote {OUTPUT_PATH}: {SIZE}x{SIZE} PNG, {len(png)} bytes")


if __name__ == "__main__":
    main()
