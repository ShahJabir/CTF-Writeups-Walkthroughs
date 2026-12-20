# The Fourth Clock

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Reverse
- **Files:** `clock-linux`, `clock-windows.exe`, `spool.bin`, `bench-0/1/2.bin`, `bench-cards.json`, `watchmaker-note.txt`
- **Flag Format:** `sherlockdgdg{}`

---

## 1. Challenge Overview

> *In the clockmaker's workshop, four clocks turn a single spool. Each clock reads its own strip and renames its instructions as it goes. The verdict wheels wind the clocks' keys and decide which clock moves next. Before he fled, the clerk kept the final wheels and the last register readings, then erased the verdict.*
>
> *"The machine remembers how it ended, Watson," Holmes says. "Run it backwards and it will tell us how it began."*

We need to recover the original 64-byte ASCII `sherlockdgdg{...}` verdict accepted by `clock-linux spool.bin` / `clock-windows.exe spool.bin`.

---

## 2. Spool Format & State Machine

Disassembling `clock-linux` (`.text` `0x1200..0x2057`, `.rodata` `0x3000..0x32e3`) yields the full machine specification:

### Spool Layout (`CLK5SPL\x00`)
| Offset | Size | Description |
| :--- | :---: | :--- |
| `0x00` | 8 | Magic `CLK5SPL\x00` |
| `0x08` | 4 | `N` (uint32 LE) — turns per clock (`256` in `spool.bin`, `1024` total steps) |
| `0x0c` | 32 | Initial keys `K[0..3]` (4 × uint64 LE) |
| `0x2c` | 8 | Initial chooser `C` (uint64 LE) |
| `0x34` | 64 | Final 8 wheels `W_final[0..7]` |
| `0x74` | 32 | Final 4 keys `K_final[0..3]` |
| `0x94` | 8 | Final chooser `C_final` |
| `0x9c` | 36 | Final 4 instruction alphabets `A_final[0..3]` (4 × 9 bytes) |
| `0xc0` | `96 * N` | `4 × N` encrypted 24-byte records at `0xc0 + (clk * N + pos) * 24` |
| End | 8 | FNV-1a 64-bit checksum of all preceding bytes |

### Forward Step (`t = 0 .. 4N - 1`)
1. **Clock selection:** `clk = (C ^ state_hash(W, 4, t)) & 3`, incrementing mod 4 while `pos[clk] == N`.
2. **Record decryption:** 24-byte stream XOR using `splitmix64(K[clk] + (i + 1) * GAMMA)` (`GAMMA = 0x9e3779b97f4a7c15`).
3. **Seal verification:** `seal == splitmix64((clk << 48) ^ (p ^ K[clk]) ^ r0 ^ rol64(r1, 23))`.
4. **Operand decoding:**
   - `op = A[clk][rec[0] % 9]`
   - `delta = ((K[clk] >> 5) + clk) & 7`
   - `i0, i1, i2 = (rec[1..3] + delta) & 7` (all distinct)
   - `sh = (rec[4] % 63) + 1`, `imm = r1`
5. **Inner Mini-VM execution:** Runs the decrypted microprogram for `op` (from `.rodata:0x3100..0x32bf`) updating only `(W[i0], W[i1])`, with `W[i2]` read-only.
6. **Alphabet swap & position bump:** Swaps `A[clk][rec[5] % 9]` and `A[clk][(u16(rec[6:8]) >> 3) % 9]`; `pos[clk] += 1`.
7. **Key & chooser winding:**
   - `K[clk] = rol64(K[clk] ^ state_hash(W, clk, p), 11) + GAMMA` *(uses per-clock `p`)*
   - `C = rol64(state_hash(W, clk + 1, t) ^ t ^ (C + K[clk]), 17)` *(uses global `t`)*

---

## 3. Inverting the 9 Mini-VM Operations

Decrypting all 9 microprograms shows every operation is an exact bijection on `(w0, w1)` mod $2^{64}$:

| `op` | Forward | Inverse |
| :---: | :--- | :--- |
| 0 | `w0 = w0 + (rol(w1, sh) ^ imm)` | `w0 = w0 - (rol(w1, sh) ^ imm)` |
| 1 | `w0 = w0 ^ (rol(w1, sh) * (imm \| 1))` | Self-inverse |
| 2 | `w0 = rol(w0 + imm, sh) ^ w1` | `w0 = ror(w0 ^ w1, sh) - imm` |
| 3 | `w0 = w0 ^ (rol(w1 + w2, sh) + imm)` | Self-inverse |
| 4 | `t = w1 + imm; w1 = w0 ^ rol(t, sh); w0 = t` | `old_w0 = w1 ^ rol(w0, sh); old_w1 = w0 - imm` |
| 5 | `w0 = bswap64(w0 ^ imm) + w1` | `w0 = bswap64(w0 - w1) ^ imm` |
| 6 | `w0 = w0 * (imm \| 1) + w1` | `w0 = (w0 - w1) * (imm \| 1)^(-1) mod 2^64` |
| 7 | `w0 = w0 + w1; w1 = w1 ^ rol(w0, sh)` | `old_w1 = w1 ^ rol(w0, sh); old_w0 = w0 - old_w1` |
| 8 | `w0 = sbox(w0) ^ rol(w1, sh) ^ imm` | `w0 = inv_sbox(w0 ^ rol(w1, sh) ^ imm)` |

---

## 4. Backward Inversion & Verification

1. The forward simulator matched the full terminal state `(W, K, C, A)` of all 3 calibration spools (`bench-0.bin`, `bench-1.bin`, `bench-2.bin`).
2. Starting from `(W_final, K_final, C_final, A_final, pos=[256,256,256,256])`, stepping `t = 1023 → 0`:
   - Try each `clk ∈ {0..3}` with `pos[clk] > 0`.
   - Unwind `K_old = ror64(K[clk] - GAMMA, 11) ^ state_hash(W, clk, p)`.
   - Decrypt record `(clk, p)` and verify its 64-bit seal.
   - Restore `A[clk]`, invert `op` on `(W[i0], W[i1])`, and unwind `C_old`.
   - Confirm `choose_clk(W_old, C_old, pos_old, N, t) == clk`.
3. Every step yields exactly **1** valid predecessor, cleanly landing back on the exact initial keys, chooser, and alphabets.

Verification against the provided binary:

```text
The fourth clock waits. Enter the 64-byte verdict:
accepted
Exit code: 0
```

See [solve.py](./solve.py) for the full inverter.

---

## 5. Flag & Takeaways

- **Flag:**
  ```text
  sherlockdgdg{4_cl0cks_1_sp00l__1cc7fb5f5684f3ffff7dd76efa178044}
  ```
- **Key Takeaway:** Always verify forward-model subtleties (like per-clock `p` vs global `t` in `state_hash`) against calibration vectors before inverting.
