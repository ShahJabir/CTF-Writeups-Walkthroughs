# The Seventh Bearing

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Steganography
- **Points:** 100
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/steganography/the-seventh-bearing)

---

## 1. Challenge Overview

> *Plate I is the reference. The second conservator swears his glass was never moved, but the Yard's catalog records that its bearing changed before Plate II was taken. The sleeve has a single VII written in the margin.*
> *"Neither plate holds the truth on its own, Watson," Holmes says. "It's in where they disagree."*

---

## 2. Structural Analysis

- Both Plate I and Plate II are `1224×1224` PNGs containing only `IHDR`, `IDAT`, and `IEND` chunks (no metadata or appended bytes).
- Each plate depicts a `45×45` grid (`22×22` px inner cells, cell `(r, c)` origin at `(73 + 24r, 73 + 24c)`).
- `45×45` is the exact module size of a **QR Code Version 7** (`VII`).
- Grid lines and labels match across both plates, while every cell's internal grain differs. Testing all 8 dihedral rotations/flips in-place gave correlation $\le 0.17$.

---

## 3. Recovering the Bit Matrix & Unrotating

Expanding the search to `±6` px sliding windows revealed:
- Each Plate II cell `(r, c)` is the **anti-transposed** grain of Plate I's mirrored cell **`(44 - c, 44 - r)`**, shifted horizontally by either **`+2` px** (`993` cells) or **`-2` px** (`1032` cells) with `dy = 0`.
- Mapping `+2 → 1` and `-2 → 0` produces `2,025` bits (`45×45`).
- Raw decoding matched only 57% of QR functional patterns, until one column matched a circularly shifted timing pattern — revealing a **cumulative circular shift of 7 modules per column** (`VII` encodes both QR version and shift step!).

```python
M = np.zeros((45, 45), np.uint8)
for (r, c), (s, dy, dx) in res.items():
    M[r, c] = 1 if dx == 2 else 0

X = 1 - M
Q = np.zeros((45, 45), np.uint8)
for j in range(45):
    s = (-7 * (44 - j)) % 45
    Q[44 - j] = np.roll(X[:, j], -s)
```

Passing the inverted, transposed, unrotated `Q` image to `zxing-cpp`, `pyzbar`, and OpenCV all decoded the exact same flag.

---

## 4. Flag

```text
sherlockdgdg{tw0_pl4t3s_0n3_s1gn4l_7c91}
```
