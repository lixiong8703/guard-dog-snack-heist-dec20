"""Gate + determinism checks. Run: python3 test_entry.py"""

import hashlib
import os
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    hashes = []
    for _ in range(2):
        subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                       capture_output=True, check=True)
        with open("/output/entry.png", "rb") as fh:
            data = fh.read()
        assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
        width, height = struct.unpack(">II", data[16:24])
        assert (width, height) == (1024, 1024), (width, height)
        assert len(data) <= 1024 * 1024, f"{len(data)} bytes over 1 MiB"
        hashes.append(hashlib.sha256(data).hexdigest())
    assert hashes[0] == hashes[1], "two runs differ"
    print(f"OK 1024x1024 {len(data)} bytes sha256={hashes[0]}")


if __name__ == "__main__":
    main()
