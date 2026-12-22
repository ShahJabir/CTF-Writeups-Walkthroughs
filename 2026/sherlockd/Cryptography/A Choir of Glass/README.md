# A Choir of Glass

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Cryptography
- **Points:** 100
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/cryptography/a-choir-of-glass)

---

## 1. Challenge Overview

> *Ninety-six plates survived the fire. Each carries four voices... Holmes found that every scratch had copied the same false note into all four voices.*
> *Inside the rack, two winders exchange four secret registers. Its paired mirrors refuse to reflect in the ordinary field.*

`evidence.json` provides **96 plates** over a prime field $\mathbb{F}_p$. Each plate consists of a contact point $x_i$ and four register readings $y_{i,j}$ ($j \in \{0,1,2,3\}$) following:

$$y_{i,j} = F(x_i) + G_j(x_i) + e_i$$

Crucially, each corrupted plate injects the **exact same error** $e_i$ into all four voices. The challenge has two stages: recovering `rack.bin` using error-correcting list decoding, then solving a matrix problem over $\mathbb{F}_{p^2}$ to decrypt the final verdict.

---

## 2. Stage 1 — Canceling Shared Errors & Guruswami–Sudan List Decoding

1. **Isolating $G_j(x)$:** Subtracting lane `0` from lanes `1, 2, 3` eliminates both $F(x_i)$ and the shared error $e_i$:
   $$y_{i,j} - y_{i,0} = G_j(x_i) - G_0(x_i)$$
   Lagrange interpolation across the 96 points recovers $G_1, G_2, G_3$ exactly (all of degree $\le 5$).

2. **Decoding $F(x)$ Beyond Unique Decoding Radius:**
   Lane `0` behaves as a length-`96`, dimension-`29` Generalized Reed–Solomon codeword with **40 errors**.
   - The unique decoding radius is $\lfloor (96 - 29) / 2 \rfloor = 33$, so standard Berlekamp–Welch fails.
   - Using SageMath's **Guruswami–Sudan list decoder** with $\tau = 40$ returns a unique candidate polynomial $F(x)$:

```python
# SageMath
G = [R(0)] + [
    R.lagrange_polynomial([(xs[i], ys[i][j] - ys[i][0]) for i in range(n)])
    for j in range(1, 4)
]
C = codes.GeneralizedReedSolomonCode(xs, 29)
D = codes.decoders.GRSGuruswamiSudanDecoder(C, tau=40)
cands = D.decode_to_message(vector(K, [ys[i][0] for i in range(n)]))

vals = [Integer((Fp + G[j])(0)) for j in range(4)]
key = hashlib.sha256(
    b'CHOIR/12:rack' + b'\x00' + b''.join(int(v).to_bytes(16, 'big') for v in vals)
).digest()
```

3. **Decrypting `rack.bin`:** Using `key` with AES-GCM decrypts `rack.bin`, revealing four `12×12` matrices `G, H, left, right` defined over $\mathbb{F}_p$ with $p = 2^{31} - 1$.

---

## 3. Stage 2 — Generalized Eigenspaces & $\mathbb{F}_{p^2}$ Discrete Logs

- The characteristic polynomial of `G` splits completely into **quadratic irreducible factors** over $\mathbb{F}_p$ — explaining the clue *"paired mirrors refuse to reflect in the ordinary field"* (the eigenvalues live in $\mathbb{F}_{p^2}$, not $\mathbb{F}_p$).
- Decomposing the matrices onto each **3-dimensional generalized eigenspace** (one per resonator) separates the relation into two solvable pieces:
  1. **Unipotent part:** Taking matrix logarithms recovers secrets $a, b \pmod p$.
  2. **Semisimple (eigenvalue) part:** Solving discrete logarithms in $\mathbb{F}_{p^2}^\times$ is fast because $p^2 - 1 = (2^{31}-1)^2 - 1$ is smooth.
- Combining both constraints in a lattice uniquely recovers the four 64-bit values `(a, b, c, d)`, verified against the rack relations, which decrypt the final verdict.

---

## 4. Flag & Takeaways

- **Flag:**
  ```text
  sherlockdgdg{40_br0k3n_v01c3s_4_h1dd3n_cl0cks_8f4123ee97b1f9c989001abee4d4aa2b}
  ```
- **Key Takeaways:**
  - Correlated errors across parallel channels cancel immediately under linear differences.
  - Guruswami–Sudan extends Reed–Solomon recovery well past $\lfloor (n - k)/2 \rfloor$ when errors remain below the Johnson bound.
  - Jordan/generalized-eigenspace decomposition turns coupled matrix discrete-log problems into independent unipotent (linear/log) and extension-field ($\mathbb{F}_{p^2}$) components.
