#!/usr/bin/env python3
"""Solve script for 'The Engineer's Last Testament' (Sherlock'd CTF 2026).

Usage:
    python3 solve.py <path-to-testament-binary>
"""
import sys
from pathlib import Path


def rol8(x: int, r: int) -> int:
    x &= 0xFF
    return ((x << r) | (x >> (8 - r))) & 0xFF


def ror8(x: int, r: int) -> int:
    x &= 0xFF
    return ((x >> r) | (x << (8 - r))) & 0xFF


def main() -> int:
    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} <testament>")
        return 1

    data = Path(sys.argv[1]).read_bytes()
    enc1 = data[0x2280:0x22A0]
    # Overlapping 16-byte chunks at 0x22a0..0x22af and 0x22b0..0x22bf (overlap on 0x53)
    buf = data[0x22A0:0x22B0] + data[0x22B1:0x22C0]

    for key in range(256):
        out = bytes(b ^ key ^ ((i * 0x11) & 0xFF) for i, b in enumerate(buf))
        if out.startswith(b"sherlockdgdg{") and out.endswith(b"}"):
            print(f"Final key: 0x{key:02x}")
            for bl0 in range(256):
                dec1 = bytes(ror8(b ^ bl0, 3) for b in enc1)
                bl = bl0
                for idx in (7, 3, 19, 4):
                    bl = rol8(bl ^ dec1[idx - 1], 1)
                if bl == key:
                    print(f"Matching Stage 1 key (bl0): 0x{bl0:02x}")
            print(f"Flag: {out.decode('ascii')}")
            return 0

    print("Flag not found")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
