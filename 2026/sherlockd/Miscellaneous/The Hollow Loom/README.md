# The Hollow Loom

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Miscellaneous
- **Points:** 392 *(First Blood)*
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/miscellaneous/the-hollow-loom)

---

## 1. Challenge Overview

> *Spitalfields, 1898. A silk weaver is dead, and four woven leaves lie on his loom. Only one is real.*
> *"Every weaver signs his cloth somewhere, Watson. We need only learn how this one counted his threads."*

Handout files: `loom-linux`, `loom-win64.exe`, four 56-byte trace candidates, `receipt.bin` (`HLR1`), `stimulus.bin`, `flag.seal`, and a `calibration.*` set.

---

## 2. Format & Spec Clues

- The README encodes standard primitives as riddles:
  - *"The seed's written word is wider than its live teeth"* → 16-hex field, **41 live bits** (`0..2^41 - 1`).
  - `1952` → CRC-32; `FIPS 180-4` → SHA-256; *"split"/"shuffle"* → SplitMix64; `Durstenfeld` → Fisher–Yates shuffle.
- `sub_405940` checks seed range → trace binding → fabric digest → route → seal.
- Binding `receipt.bin` (offset `16`, 8 bytes `c1 44 ea bf ac 76 dc bd`) matches `sha256sum weave.trace | cut -c1-16`, uniquely identifying **`weave.trace`**.
- The calibration seed `0x17C5A91D3E2` converts as a Unix millisecond timestamp to **`2021-10-07 11:44:38.882 UTC`**.

---

## 3. Reimplementing `fabric` & `route`

The `fabric` state has 64 `u32` lanes. Over 52 epochs, three hands `k ∈ {0, 1, 2}` update lanes `i ≡ k (mod 3)` using the snapshot from the *start of that hand* (while the next hand sees the prior hand's updates). The digest records lanes `[0, 7, 23, 41]` after epoch 26 (`fold`) and `[58, 63, 29, 11]` after epoch 52 (`hem`):

```python
OFFS = [(1, 7, 13), (3, 11, 23), (5, 17, 29)]
ROT = [5, 11, 17]

def hand(st, seed, nonce, r, k):
    slo, shi = seed & M, (seed >> 32) & M
    nlo = nonce & M
    v84 = r - 1; v81 = 3 * (r - 1); v85 = v81 + 7 * k
    old, new = st, list(st)
    v91 = lb(slo ^ ((0x9E3779B9 * r) & M) ^ ((0x85EBCA6B * (k + 1)) & M)
             ^ ror(shi, ((v84 + k) % 31) ^ 31))
    a, b, c = OFFS[k]
    for i in range(k, 64, 3):
        r1 = ror(v91 ^ old[(i + a) & 63], ((v85 + i) % 31) ^ 31)
        B = (old[(b + i) & 63] - 1028477387 * (i + 1)) & M
        r2 = ror(old[(i + c) & 63] ^ ((222755087 * v81) & M) ^ nlo,
                 ((v84 + 11 * k + 3 * i) % 31) ^ 31)
        inner = ((((old[i] + r1) & M) ^ (B & r2)) + v91 + 374761393 * i) & M
        new[i] = ((v91 >> (8 * (i & 3))) ^ rol(inner, ROT[k])) & M
    return new
```

The `route` is a Durstenfeld shuffle of `0..63` driven by SplitMix64 seeded with `salt ^ seed ^ 0x484C4D2D524F5554` (`"HLM-ROUT"`).

---

## 4. OpenCL Search & Unsealing

- An OpenCL kernel evaluates only through **epoch 26** and filters on the 128-bit `fold` digest (confirming matches in Python against all 8 words).
- Local throughput: `~157 Mseed/s` (`~3.9 hours` full `2^41` sweep).
- Splitting the range with a rented GPU server found **`seed = 0x17DCB18DBE0`** (`2021-12-18 01:12:23.776 UTC`, just 71.6 days after the calibration seed!) within 5 minutes.
- Decrypting `flag.seal` with SHA-256 counter mode (including trailing NUL bytes on domain separators):

```python
key = sha(b"HLM/flag-key/v1\0" + struct.pack('<QQ', seed, salt) + bytes(r) + stb)
pt = bytearray(); ctr = 0
while len(pt) < n:
    ks = sha(b"HLM/flag-stream/v1\0" + key + struct.pack('<I', ctr))
    for x in ks:
        if len(pt) < n:
            pt.append(x ^ ct[len(pt)])
    ctr += 1
assert sha(b"HLM/flag-tag/v1\0" + key + pt) == seal[8 + n:8 + n + 32]
```

Verified directly with `./loom-linux --check real.circuit`.

---

## 5. Flag

```text
sherlockd{ordered_phases_leave_no_shadow_7d9a5}gdg
```
