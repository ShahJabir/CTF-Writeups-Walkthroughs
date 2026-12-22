# Obsidian Pentad

- **Event:** RUET CSE FEST 2K27 CTF — Online Preliminary Round
- **Category:** Cryptography
- **Points:** 500 pts *(First Blood)*
- **Remote Service:** `https://pentad.ctfruetcsefest2k27.site` *(offline)*
- **Flag Format:** `RUETCTF{...}`
- **Source Reference:** [surf_excel — RUET CTF 2K27: OBSIDIAN PENTAD](https://surf-excel.github.io/2026/12/10/ruet-ctf-obsidian-pentad/)

---

## 1. Challenge Overview

**OBSIDIAN PENTAD** is a five-layer chained cryptography challenge where each layer unlocks the next:

| Layer | Name | Technique |
| :---: | :--- | :--- |
| 1 | Fractured Mirror | ECDSA partial nonce leak → Hidden Number Problem (LLL) |
| 2 | Hollow Prism | Ring-LWE decapsulation threshold (sign) oracle |
| 3 | *(Interpolation / Degree Analysis)* | Black-box algebraic Feistel/MDS identification + polynomial GCD key recovery |
| 4 | Twin Monolith | Gaussian-integer RSA with two masked prime windows (Herrmann–May small roots) |
| 5 | Obsidian Crown | Concurrent two-session Schnorr signature forgery (ROS-style linear combination) |

---

## 2. Layer 1 — Fractured Mirror (ECDSA Partial Nonce Leak)

The server provides **50 ECDSA signatures** on custom curve `Obsidian-CM19-256`. Each 248-bit nonce `k` leaks **24 middle bits**:

$$k = \text{low} + (\text{leaked\_bits} \ll 116) + (\text{high} \ll 140), \quad 0 \le \text{low} < 2^{116},\; 0 \le \text{high} < 2^{108}$$

Rearranging the ECDSA relation $s \cdot k \equiv z + r \cdot d \pmod n$ gives 50 linear congruences sharing the private key $d$ with small unknown errors. Centering the unknown error around zero (`- 2^247`) tightens the target vector inside the HNP lattice so **LLL** (`delta=0.999`) recovers $d$ directly:

```python
W, V = [], []
for sg in sigs[:50]:
    z = int(sg["z"], 16)
    r = int(sg["r"], 16)
    s = int(sg["s"], 16)
    known = int(sg["leaked_bits"], 16) << 116
    sinv = inverse_mod(s, n)
    W.append(r * sinv % n)
    V.append((z * sinv - known - 2^247) % n)

M = build_hnp_matrix(W, V, n, bound=2^247)
L = M.LLL(delta=0.999)
for row in L.rows():
    candidate = extract_key_coordinate(row, n, bound)
    if candidate * G == Q:
        print(hex(candidate))
```

Submitting the verified private key (e.g., `0x69d0d76014ae875265be39b7e64242c6faa530435399c6429ae66d27fb5117da`) unlocks Layer 2.

---

## 3. Layer 2 — Hollow Prism (Ring-LWE Threshold Oracle)

Layer 2 works over $\mathbb{Z}_q[x] / (x^{64} - x - 1)$ with $q = 7681$ and a **ternary secret** $s \in \{-1, 0, 1\}^{64}$. The decapsulation oracle returns `valid`/`invalid` based on a coefficient threshold of `1920`.

Setting $u = 1920$ (constant polynomial) makes $u \cdot s$ simply scale each coefficient to `{-1920, 0, +1920}`. Adding a probe offset of `±2000` to one coefficient position at a time turns the decapsulation check into a clean sign oracle:

```python
secret = []
for position in range(64):
    u = [0] * 64
    u[0] = 1920
    v = [0] * 64

    v[position] = 2000
    positive_hit = decapsulation_valid(u, v)

    v[position] = (-2000) % q
    negative_hit = decapsulation_valid(u, v)

    if positive_hit:
        secret.append(1)
    elif negative_hit:
        secret.append(-1)
    else:
        secret.append(0)
```

---

## 4. Layer 3 — Algebraic Degree Fingerprinting & Symbolic GCD

The oracle allows **256 queries** against an unknown 7-round algebraic cipher over $\mathbb{F}_p$ (`p = 0xf833340da0b262acd6d8602fbdc97673`).

### Identifying the Structure (Measure, Don't Guess)
Querying `plaintext(x) = (x, 0)` for $x = 0, 1, \dots, 255$ gives raw ciphertexts `(C0(x), C1(x))` that both interpolate to degree `255`. Peeling the final linear MDS mix (`C0 = u + v`, `C1 = u + 2v`) via:

$$A_7(x) = 2 \cdot C_0(x) - C_1(x)$$

immediately drops the interpolation fingerprint to:
- **Degree:** exactly `243` ($= 3^5$)
- **Leading coefficient:** exactly $2^{364} \pmod p$
- **Coefficient of $x^{244}$:** `0`

That uniquely identifies the 7-round Feistel/MDS round function (with key injection $c_r = K + rc_r$ and no input/output whitening):

$$u = b, \quad v = a + (b + K + rc_r)^3, \quad a_{\text{next}} = u + v, \quad b_{\text{next}} = u + 2v$$

Because round 1 cubes the fixed zero branch, degree growth starts after round 1 (`1 → 3 → 9 → 27 → 81 → 243 = 3^5`), while the leading coefficient exponent evolves as $e_{r+1} = 1 + 3 e_r$ (`1, 4, 13, 40, 121, 364`).

### Symbolic Key Recovery via Polynomial GCD
Encrypting a single plaintext symbolically in the unknown key `K` yields two polynomials whose common root with the observed ciphertext `(C0, C1)` is the secret key:

```python
p = 0xf833340da0b262acd6d8602fbdc97673
F = GF(p)
round_constants = [F(x) for x in [
    0xbada6384cdacafcfb26b6321a8e13c9c,
    0xf187ceb5c11054ed2f5f8507ca13e810,
    0x8e3498dd73363515f29fcbb8ac1b74d0,
    0x28473994cbfc731b332731620ebd1d33,
    0x686373d2aa44f3e5f71e321268f3573b,
    0x4b96ae377c28f2782ad8730a94b69956,
    0xcd34a3697bcfae93b35f391d7d5d3a06,
]]

R.<K> = PolynomialRing(F)

def encrypt_round(a, b, key, rc):
    v = a + (b + key + rc)^3
    return b + v, b + 2*v

a, b = R(P[0]), R(P[1])
for rc in round_constants:
    a, b = encrypt_round(a, b, K, rc)

common = (a - C[0]).gcd(b - C[1])
for root, _ in common.roots():
    # Verify candidate against remaining plaintext/ciphertext pairs
    ...
```

Session recovered key: `K = 0xadfd709e32047b7bd36f2676483a79a0`.

---

## 5. Layer 4 — Twin Monolith (Gaussian-Integer RSA)

Layer 4 uses ~511-bit RSA over the **Gaussian integers** $\mathbb{Z}[i] / N\mathbb{Z}[i]$ ($i^2 = -1$), leaking `p_masked` with two unknown 24-bit windows (48 missing bits total):
- `x0`: 24 bits at offset `40`
- `x1`: 24 bits at offset `148`

Using **Herrmann–May** multivariate modular small roots (`m=3, t=1`) recovers both windows:

```python
polynomial = p_masked + x0 * 2^40 + x1 * 2^148
for roots in herrmann_may_multivariate.modular_multivariate(
    polynomial, N, m=3, t=1, bounds=(2^24, 2^24)
):
    p = int(polynomial(*roots))
    if 1 < p < N and N % p == 0:
        q = N // p
        break

# For primes p, q ≡ 3 (mod 4) in Z[i]/N Z[i]:
lam = lcm(p^2 - 1, q^2 - 1)
d = inverse_mod(65537, lam)
m = ciphertext^d  # in Z[i] / N Z[i]
```

Verified factors from the session:
- `p = 0xb79bd01467bb7d8b597f5296a712f4b0a8e6173fb5af4c1d885c8679bdf98a4f`
- `q = 0xabc3b05847edd96911b178520c5361ccfaf9bff95c72fecd423f10c680172e0f`

---

## 6. Layer 5 — Obsidian Crown (Two-Session Schnorr Forgery)

The final layer exposes a Schnorr signing oracle:
- `/open` → returns commitment $R = kG$
- `/respond` → accepts challenge $c$, returns $s = k + cx$
- `/forge` → checks signature $(R^*, s^*)$ on a target message

Direct single-session replay is rejected, **but concurrent sessions are allowed**. The challenge hash format is:

$$c^* = \text{SHA256}(\texttt{"OBSIDIAN-PENTAD-L5:"} \parallel R_x \parallel R_y \parallel X_x \parallel X_y \parallel \text{target\_message}) \bmod q$$

*(All curve coordinates encoded as 32-byte big-endian integers.)*

Opening two sessions **A** ($R_A = k_A G$) and **B** ($R_B = k_B G$) and combining their commitments bypasses single-session replay detection:

1. Set combined commitment $R^* = R_A + R_B$.
2. Compute $c^*$ for $(R^*, X, \text{message})$.
3. Query session **A** with challenge `0` → $s_A = k_A$.
4. Query session **B** with challenge $c^*$ → $s_B = k_B + c^* x$.
5. Submit $(R^*, s_A + s_B \bmod q)$, which verifies as:

$$(s_A + s_B)G = (k_A + k_B)G + c^* X = R^* + c^* X$$

---

## 7. Flag & Takeaways

- **Server Response Accumulator:** `9493b8820a83140b4c0522371ce6d71a53bdc5861b21b719558d495a125d6601`
- **Flag:**
  ```text
  RUETCTF{TH3_D00MSD4Y_PR0T0C0L_H45_B33N_4CT1V4T3D}
  ```
- **Key Takeaways:**
  - Validate black-box cipher hypotheses with synthetic control experiments and exact algebraic fingerprints (degree + leading coefficient) before tuning solvers.
  - Even partial middle-bit ECDSA nonce leakage (HNP), single-bit Ring-LWE decapsulation checks, and concurrent Schnorr sessions (ROS-style linear combinations) completely break signature/KEM security.
