#!/usr/bin/env python3
"""Backward inverter for 'The Fourth Clock' (Sherlock'd CTF 2026).

Usage:
    python3 solve.py <clock-linux> <spool.bin>
"""
import struct
import sys
from pathlib import Path

M64 = (1 << 64) - 1
GAMMA = 0x9E3779B97F4A7C15


def rol64(x: int, r: int) -> int:
    r &= 63
    return ((x << r) | (x >> (64 - r))) & M64 if r else (x & M64)


def ror64(x: int, r: int) -> int:
    r &= 63
    return ((x >> r) | (x << (64 - r))) & M64 if r else (x & M64)


def bswap64(x: int) -> int:
    return int.from_bytes((x & M64).to_bytes(8, "little"), "big")


def splitmix64(x: int) -> int:
    x &= M64
    x = ((x ^ (x >> 30)) * 0xBF58476D1CE4E5B9) & M64
    x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & M64
    return (x ^ (x >> 31)) & M64


def state_hash(W, flag: int, step: int) -> int:
    h = splitmix64((((step & 0xFFFFFFFF) << 8) ^ flag ^ GAMMA) & M64)
    rot = (flag * 3 + 1) & 0xFFFFFFFF
    s = GAMMA
    for i in range(8):
        h = splitmix64((rol64(W[i], rot) ^ s ^ h) & M64)
        rot = (rot + 7) & 0xFFFFFFFF
        s = (s + GAMMA) & M64
    return h


def sbox64_inv(x: int, inv_sbox) -> int:
    v = 0
    for c in range(0, 64, 4):
        v |= inv_sbox[(x >> c) & 0xF] << c
    return v


def inv_mini(op, w0, w1, w2, imm, sh, inv_sbox):
    if op == 0:
        return (w0 - (rol64(w1, sh) ^ imm)) & M64, w1
    if op == 1:
        return (w0 ^ ((rol64(w1, sh) * (imm | 1)) & M64)) & M64, w1
    if op == 2:
        return (ror64(w0 ^ w1, sh) - imm) & M64, w1
    if op == 3:
        return (w0 ^ ((rol64((w1 + w2) & M64, sh) + imm) & M64)) & M64, w1
    if op == 4:
        return (w1 ^ rol64(w0, sh)) & M64, (w0 - imm) & M64
    if op == 5:
        return (bswap64((w0 - w1) & M64) ^ imm) & M64, w1
    if op == 6:
        return (((w0 - w1) & M64) * pow(imm | 1, -1, 1 << 64)) & M64, w1
    if op == 7:
        old_w1 = (w1 ^ rol64(w0, sh)) & M64
        return (w0 - old_w1) & M64, old_w1
    if op == 8:
        return sbox64_inv(w0 ^ rol64(w1, sh) ^ imm, inv_sbox), w1
    raise ValueError(f"unknown op {op}")


def decrypt_rec(blob: bytes, N: int, clk: int, p: int, key: int) -> bytes:
    off = 0xC0 + (clk * N + p) * 24
    enc = blob[off : off + 24]
    s = (key + GAMMA) & M64
    rec = bytearray(24)
    for i in range(24):
        m = splitmix64(s)
        rec[i] = enc[i] ^ ((m >> ((i & 7) * 8)) & 0xFF)
        s = (s + GAMMA) & M64
    return bytes(rec)


def choose_clk(W, C: int, pos, N: int, t: int) -> int:
    clk = (C ^ state_hash(W, 4, t)) & 3
    while pos[clk] == N:
        clk = (clk + 1) & 3
    return clk


def main() -> int:
    if len(sys.argv) != 3:
        print(f"usage: {sys.argv[0]} <clock-linux> <spool.bin>")
        return 1

    elf = Path(sys.argv[1]).read_bytes()
    blob = Path(sys.argv[2]).read_bytes()

    sbox = list(elf[0x32B0:0x32C0])
    inv_sbox = [0] * 16
    for i, v in enumerate(sbox):
        inv_sbox[v] = i
    init_alpha = [list(elf[0x32C0 + i * 9 : 0x32C0 + (i + 1) * 9]) for i in range(4)]

    N = struct.unpack_from("<I", blob, 8)[0]
    K_init = list(struct.unpack_from("<4Q", blob, 0x0C))
    C_init = struct.unpack_from("<Q", blob, 0x2C)[0]
    W = list(struct.unpack_from("<8Q", blob, 0x34))
    K = list(struct.unpack_from("<4Q", blob, 0x74))
    C = struct.unpack_from("<Q", blob, 0x94)[0]
    A = [list(blob[0x9C + i * 9 : 0x9C + (i + 1) * 9]) for i in range(4)]
    pos = [N, N, N, N]

    for t in range(4 * N - 1, -1, -1):
        matches = []
        for clk in range(4):
            if pos[clk] == 0:
                continue
            p = pos[clk] - 1
            K_old = (ror64((K[clk] - GAMMA) & M64, 11) ^ state_hash(W, clk, p)) & M64
            rec = decrypt_rec(blob, N, clk, p, K_old)
            r0, r1, seal = struct.unpack_from("<3Q", rec, 0)
            exp_seal = splitmix64(((clk << 48) ^ (p ^ K_old) ^ r0 ^ rol64(r1, 23)) & M64)
            if seal != exp_seal:
                continue
            A_old = A[clk][:]
            a = rec[5] % 9
            b = (struct.unpack_from("<H", rec, 6)[0] >> 3) % 9
            A_old[a], A_old[b] = A_old[b], A_old[a]
            op = A_old[rec[0] % 9]
            delta = ((K_old >> 5) + clk) & 7
            i0, i1, i2 = (rec[1] + delta) & 7, (rec[2] + delta) & 7, (rec[3] + delta) & 7
            if len({i0, i1, i2}) != 3:
                continue
            sh = (rec[4] % 63) + 1
            W_old = W[:]
            W_old[i0], W_old[i1] = inv_mini(op, W[i0], W[i1], W[i2], r1, sh, inv_sbox)
            C_old = ((ror64(C, 17) ^ state_hash(W, clk + 1, t) ^ t) - K[clk]) & M64
            pos_old = pos[:]
            pos_old[clk] = p
            if choose_clk(W_old, C_old, pos_old, N, t) == clk:
                matches.append((clk, W_old, K_old, C_old, A_old, pos_old))
        assert len(matches) == 1, f"t={t}: expected 1 match, got {len(matches)}"
        clk, W, K_old, C, A_old, pos = matches[0]
        K[clk] = K_old
        A[clk] = A_old

    assert K == K_init and C == C_init and A == init_alpha and pos == [0, 0, 0, 0]
    flag = b"".join(struct.pack("<Q", x) for x in W).decode("ascii")
    print(f"Flag: {flag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
