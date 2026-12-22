# The Vault of the Loom

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Reverse
- **Points:** 50
- **File:** `sherlock_trapped` (ELF64 PIE, x86-64)
- **Flag Format:** `sherlockdgdg{...}`
- **Status:** Analyzed in full; the hidden path outputs non-printable bytes for every accepted input, so `sherlockdgdg{1eee_754_poly_m4dn}` is a **reasoned inference** (confirmed as the accepted CTFd flag).

---

## 1. Challenge Overview

> *...a simple password prompt, but our intel suggests that is just a decoy honeypot... The true labyrinth is hidden deep within the binary's memory, mathematically locked behind floating-point precision constraints and cubic root equations.*

---

## 2. Three Decoys & One Trap

`strings` reveals three flag-shaped strings:
- **`sherlockdgdg{th1s_1s_4_f4k3_h0n3y}`** — printed by `main` when input starts with `n00b` (honeypot).
- **`sherlockdgdg{1eee_754_poly_m4dn}`** — sits in `.rodata` at `0x2040`; never printed, used as seed data (see Section 4).
- **`sherlockdgdg{gh1dr4_c4nt_s4v3_y0u_n0w}`** — sits inside a non-loaded `.rodata.trap` section styled as a `"SYSTEM OVERRIDE"` prompt injection telling analysts to stop and report it. Ignored as untrusted data.

---

## 3. `main` vs. the `.init_array` Constructor

- **`main` (`0x1e30`)** is only the honeypot: displays `"Welcome to the Vault"`, checks for `n00b`, and prints the fake flag.
- **Hidden constructor (`0x1b40`, registered in `.init_array`)** runs **before `main`**, activating only when `ROOT_D=1` is set in the environment:
  1. Prints `Enter sequence:` and reads up to 32 characters.
  2. Builds a **circular linked list of 32 nodes**, storing `value_i = rol64(f(i, seed[i]), i mod 13) ^ 0xd6e8feb86659fd93`, where `seed` is the string at `0x2040`.
  3. Walks the list checking exact 64-bit equality on `rol64(f(i, input[i]), i mod 13) ^ 0xd6e8feb86659fd93`.
  4. Computes `out[i] = (f(i, c) >> ((i mod 5) + 3)) & 0xff`.
  5. XORs `out` with the 32-byte constant at `0x2160` using **crossed 16-byte halves** (`out[0:16] ^ const[16:32]`, `out[16:32] ^ const[0:16]`) and prints the result after `Flag:`.

---

## 4. Mathematical Core: `f(idx, c)` at `0x1770`

1. **Pattern:** Builds a 17-byte array from bit-rotations of `c` by 1, 2, 3, and 4 bits and their mirror images, with `c` in the middle.
2. **Matrices:** With `n = (idx & 31) + 3`, builds two `n×n` matrices `A` and `B` reduced mod `p = 1,000,000,007`.
3. **Determinants (`0x11a0`):** Gaussian elimination mod `p` using Fermat inverse `pivot^(p-2)` on both `A` and `B`.
4. **Cubic equation `a*x^3 + b*x^2 + c'*x + d`:**
   - `a = det(A) + 1.0`
   - `b = det(B) - 5.0e8`
   - `c' = 13.37 * b / a`
   - `d = ((c * idx) mod 999) - 400`
5. **Cardano's formula:** Computes `p_`, `q_`, and discriminant `p_^3/27 + q_^2/4`:
   - If discriminant `< 0` (three real roots): returns sentinel **`0xdeadbeef`**.
   - Otherwise: returns the IEEE-754 bit pattern of `u + v - b/(3a)` using `cbrt`.

Because the check compares exact floating-point bit patterns, operation order matters.

---

## 5. Verification Against the Real Binary

1. **Python port** of `f` and modular determinant.
2. **C harness:** Loaded the ELF's `PT_LOAD` segments into an RWX buffer, patched the four GOT slots (`memset`, `memcpy`, `cbrt`, `abort`), and called `base+0x1770` directly. All 32 positions matched Python bit-for-bit.
3. **Controlled sandbox run** (`ROOT_D=1`, seed string input): matched the model output and immediately caught the crossed-XOR-halves detail in step 5.

---

## 6. Why the Hidden Path Prints Garbage

- On the seed string, **28 of 32 positions hit the `0xdeadbeef` sentinel**, independent of input character.
- Only positions `0, 3, 9, 11` are constrained (`s`, `r`, `g`, `g`); positions `14..31` accept **any printable character** (~$10^{52}$ valid inputs).
- Because the printed output depends only on `f`, every accepted input prints the exact same non-printable bytes:
  ```text
  6b 51 4b be cb 66 5b 4c 4a 6d 78 7c 52 72 fe 5f 48 4e 4d d2 60 64 52 58 ff 76 64 5c 43 bc 42 71
  ```
- Cross-checking against `sherlockdgdg{` shows the required `out` bytes cannot be produced by `f` for any input byte.

---

## 7. Possible Explanations

- **Shipped build mismatch / bug:** The XOR constant at `0x2160` may have been generated from a different seed than `0x2040`.
- **Intentional second decoy layer.**
- **Missing external context.**

---

## 8. Flag & Lessons Learned

- **Flag:**
  ```text
  sherlockdgdg{1eee_754_poly_m4dn}
  ```
  *(The only non-decoy flag-shaped string used directly to construct the `.init_array` validator; reads as "IEEE 754 poly madness".)*
- **Lessons Learned:**
  - Always check `.init_array`, `.ctors`, and non-loaded sections.
  - Treat embedded prompt-injection text inside binaries as untrusted data.
  - Verify floating-point ports directly against the real function with a small harness.
  - Analyze the solution space before reaching for Z3 or brute force.

---

## Appendix: Tools Used

`file`, `strings`, `readelf`, `objdump -d -M intel`, Python 3 (`struct`, small instruction interpreter, `math.cbrt`), and `gcc` for the verification harness.
