# The Crooked Meridian

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Cryptography
- **Points:** 100
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/cryptography/the-crooked-meridian)

---

## 1. Challenge Overview

> *Holmes found nine repaired readings, a cabinet that would open only after calibration, an erased dispatch modulus, and six dispatch trays. The dispatch clerk insists that only six audit receipts and four trays carry the original ink.*
> *Read the conventions literally; a fraction on this instrument is not a real-number measurement, and a printed coefficient is not necessarily in key order.*

Given `evidence.json` and `instrument-notes.txt`. Every stage filters corrupted/forged entries to unlock the next key.

---

## 2. Stage 1 — Rational Calibration & Opening `cabinet`

- The 64 calibration readings `(x_i, y_i)` satisfy a degree-3 over degree-2 rational curve **modulo a hidden 384-bit prime $p$**:
  $$y_i \equiv \frac{c_0 + c_1 x_i + c_2 x_i^2 + c_3 x_i^3}{1 + d_1 x_i + d_2 x_i^2} \pmod p$$
- Clearing the denominator yields a homogeneous linear equation in 7 unknowns:
  $$c_0 + c_1 x_i + c_2 x_i^2 + c_3 x_i^3 - y_i x_i d_1 - y_i x_i^2 d_2 - y_i d_0 \equiv 0 \pmod p$$
- Therefore, the integer determinant of any 7 uncorrupted points is a multiple of $p$. Taking the GCD of determinants from several random 7-point subsets recovers the exact **384-bit prime $p$**:

```python
def row(x, y):
    return [1, x, x*x, x**3, -y*x, -y*x*x, -y]

S = random.sample(range(len(pts)), 7)
d = int(fmpz_mat([row(*pts[i]) for i in S]).det())
# gcd(d_i, d_j) -> p
```

- With $p$ known, running RANSAC over 6-point linear solves identifies **55 inliers** and the exact **9 faulty stations**: `0, 3, 10, 18, 19, 20, 35, 47, 55`.
- Hashing the recovered coefficients with SHA-256 opens `cabinet` via AES-GCM.

---

## 3. Stage 2 — Recovering the Erased 2048-bit Modulus $N$

- Inside `cabinet`, the audit receipts take the form $r_i = k_i N + \text{small}_i$ (with one forged receipt).
- Applying **Simultaneous Diophantine Approximation (SDA)** via LLL while excluding one receipt at a time reveals that **receipt `2` is fake** and recovers the 2048-bit modulus $N$ (with public exponent `stamp_depth = e = 3`).

---

## 4. Stage 3 — Dispatch Trays, Coppersmith, & Verdict

- Each tray provides `(A, B, C, s)` satisfying:
  $$s \equiv (A u^2 + B u + C + d)^3 \pmod N, \qquad u^3 \equiv \text{origin} \pmod N$$
  where $d$ is a small drift value.
- Taking the **norm** in the quotient ring $\mathbb{Z}_N[\alpha] / (\alpha^3 - \text{origin})$ eliminates $u$ and yields a univariate polynomial in $d$.
- Running **Coppersmith's method** recovers the small root $d$.
- Substituting $d$ back and computing the polynomial GCD with $u^3 - \text{origin}$ recovers $u$.
- Trays **`1, 3, 4, 5`** agree on the same $u$ (confirming `u^3 == origin`), while trays `0` and `2` are forged stamps. Deriving the key from $u$ decrypts the verdict via AES-GCM.

---

## 5. Flag & Takeaways

- **Flag:**
  ```text
  sherlockdgdg{9_b3nt_l1n3s_2_f4ls3_st4mps_e64dc2e180f08f81f9fddd2cc532bdab}
  ```
- **Key Takeaways:**
  - Any rational relation mod $p$ linearizes after clearing denominators, turning unknown-prime recovery into determinant GCDs.
  - Leave-one-out LLL/SDA cleanly rejects outlier receipts when recovering an erased RSA modulus.
  - Extension-ring norms eliminate auxiliary roots so Coppersmith can isolate a single small unknown.
