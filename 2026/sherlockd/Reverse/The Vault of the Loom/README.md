# The Vault of the Loom

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Reverse
- **Points:** 50
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/reverse-engineering/the-vault-of-the-loom)

---

## 1. Challenge Overview

> *We intercepted a strange authentication binary protecting a high-value vault.*
> *The true labyrinth is hidden deep within the binary's memory, mathematically locked behind floating-point precision constraints and cubic root equations.*

---

## 2. Binary Analysis

A stripped ELF64 PIE importing `cbrt` and `getenv`. `strings` exposes three flag-shaped candidates:
- `th1s_1s_4_f4k3_h0n3y` — fake output from `main`'s passcode path
- `gh1dr4_c4nt_s4v3_y0u_n0w` — decoy inside `.rodata.trap` with anti-analyst instructions
- `1eee_754_poly_m4dn` — plaintext reference string in `.rodata`

### Real Check (`.init_array` Constructor)
When `getenv("ROOT_D") == "1"`, an `.init_array` constructor builds a 32-node linked list:
- `node[i].val = rol(f(i, S[i]), i % 13) ^ 0xd6e8feb86659fd93`, where `S` is the `.rodata` reference string.
- Each of the 32 input bytes is checked against `rol(f(i, in[i]), i % 13) ^ K == node[i].val`.
- `f(i, c)` constructs two `n×n` matrices `A, B` (`n = (i & 31) + 3`) from a rotated 17-byte table, evaluates `det(A), det(B) mod (1e9 + 7)`, and solves a cubic equation via Cardano's formula (returning `0xdeadbeef` when the discriminant is negative):

```python
def coeffs(i, c):
    n, A, B = mats(i, c)
    a = float(det(A, n)) + 1.0
    b = float(det(B, n)) - 5e8
    d = float((c * i) % 999) - 400.0
    return a, b, d

disc = p * p * p / 27.0 + q * q * 0.25
if 0.0 > disc:
    return DEAD
```

---

## 3. Solution

Because `node[i].val` is derived directly from `S`, passing `S` (`sherlockdgdg{1eee_754_poly_m4dn}`) satisfies every node check. Running with `ROOT_D=1` prints `"Validation successful. Stitching memory fragments..."` followed by corrupted bytes because negative discriminants mix `0xdeadbeef` into the output buffer.

---

## 4. Flag

```text
sherlockdgdg{1eee_754_poly_m4dn}
```
