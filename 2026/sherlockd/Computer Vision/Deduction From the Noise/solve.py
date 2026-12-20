#!/usr/bin/env python3
"""Pure-Python frame-averaging solver for 'Deduction From the Noise' (Sherlock'd CTF 2026).

Usage:
    python3 solve.py <frames-dir> <output.png>
"""
import struct
import sys
import zlib
from pathlib import Path


def read_gray_png(path: Path):
    data = path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    pos = 8
    idat = bytearray()
    w = h = ct = 0
    while pos < len(data):
        length = struct.unpack_from(">I", data, pos)[0]
        ctype = data[pos + 4 : pos + 8]
        chunk = data[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            w, h, bd, ct, _, _, inter = struct.unpack(">IIBBBBB", chunk)
            assert bd == 8 and ct == 0 and inter == 0
        elif ctype == b"IDAT":
            idat.extend(chunk)
        elif ctype == b"IEND":
            break
    raw = zlib.decompress(bytes(idat))
    out = bytearray(w * h)
    rp = 0
    for y in range(h):
        ft = raw[rp]
        rp += 1
        rs, ps = y * w, (y - 1) * w
        if ft == 0:
            out[rs : rs + w] = raw[rp : rp + w]
        elif ft == 1:
            for x in range(w):
                out[rs + x] = (raw[rp + x] + (out[rs + x - 1] if x > 0 else 0)) & 0xFF
        elif ft == 2:
            for x in range(w):
                out[rs + x] = (raw[rp + x] + (out[ps + x] if y > 0 else 0)) & 0xFF
        elif ft == 3:
            for x in range(w):
                a = out[rs + x - 1] if x > 0 else 0
                b = out[ps + x] if y > 0 else 0
                out[rs + x] = (raw[rp + x] + ((a + b) >> 1)) & 0xFF
        elif ft == 4:
            for x in range(w):
                a = out[rs + x - 1] if x > 0 else 0
                b = out[ps + x] if y > 0 else 0
                c = out[ps + x - 1] if (x > 0 and y > 0) else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                out[rs + x] = (raw[rp + x] + pr) & 0xFF
        rp += w
    return w, h, out


def write_gray_png(path: Path, w: int, h: int, pixels: bytes) -> None:
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        raw.extend(pixels[y * w : (y + 1) * w])

    def chunk(ctype: bytes, body: bytes) -> bytes:
        crc = zlib.crc32(ctype + body) & 0xFFFFFFFF
        return struct.pack(">I", len(body)) + ctype + body + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0)
    idat = zlib.compress(bytes(raw), 6)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b""))


def main() -> int:
    if len(sys.argv) != 3:
        print(f"usage: {sys.argv[0]} <frames-dir> <output.png>")
        return 1

    frames = sorted(Path(sys.argv[1]).glob("frame_*.png"))
    w, h, first = read_gray_png(frames[0])
    acc = [0] * len(first)
    for f in frames:
        _, _, px = read_gray_png(f)
        for i, v in enumerate(px):
            acc[i] += v

    n = len(frames)
    means = [v / n for v in acc]
    lo, hi = min(means), max(means)
    norm = bytes(int((v - lo) / (hi - lo) * 255.0) for v in means)
    write_gray_png(Path(sys.argv[2]), w, h, norm)
    print(f"Stacked {n} frames ({w}x{h}), mean range {lo:.2f}..{hi:.2f} -> {sys.argv[2]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
