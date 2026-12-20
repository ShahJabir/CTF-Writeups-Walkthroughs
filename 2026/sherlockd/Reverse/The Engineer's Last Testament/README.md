# The Engineer's Last Testament

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Reverse
- **File:** `testament` (16,288-byte unstripped 64-bit ELF, compiled from `testament.c`)
- **Flag Format:** `sherlockdgdg{}`

---

## 1. Challenge Overview

> *Sherlock has recovered a damaged authentication program from an abandoned engineer's workshop. The engineer claimed that the truth was hidden inside the program itself, but the authentication mechanism appears to contain something else.*

We are given a small unstripped x86-64 ELF binary named `testament`.

---

## 2. Static Analysis & Disassembly

Inspecting the binary with `nm` and `objdump`:

```bash
nm testament
objdump -d -M intel testament
objdump -s -j .rodata testament
```

Key symbols: `main` (`0x1100`), `table_a` (`0x2240`), `table_b` (`0x2220`).

### Stage 0 — Testimony Check (`0x11fa..0x1285`)
- Reads up to `0x80` bytes via `fgets`, strips newline, and enforces `strlen(input) == 0x10` (16 bytes).
- Iterates `rdx = 0..15` using `table_a` (16 `int32` indices), `table_b` (16 `uint8` rotation counts), XOR/ROL/add operations, and compares the final 32-bit accumulator against `0x486e007b`.

### Stage 1 — Key Derivation & Evidence Decode (`0x12b8..0x1406`)
- Derives a 1-byte key `bl` from the 16-byte input starting from seed `0x5a`:
  - `bl ^= buf[i]`
  - `bl = rol8(bl, 1)`
  - `bl = (bl + 0xb * i) & 0xff`
- Decodes 32 bytes at `.rodata:0x2280..0x229f` into `[rsp+0x30..0x4f]` using:
  ```python
  dec1[i] = ror8(enc1[i] ^ bl, 3)
  ```
- Builds the clue string `WATSON:7:3:19:4` on the stack (`0x131f..0x1369`).
- Updates `bl` with 1-based indices `[7, 3, 19, 4]` from `dec1`:
  ```python
  for idx in [7, 3, 19, 4]:
      bl = rol8(bl ^ dec1[idx - 1], 1)
  ```

### Stage 2 — Flag Buffer Decoding (`0x13b7..0x1438`)
- Loads two overlapping 16-byte chunks from `.rodata` (`0x22a0..0x22af` and `0x22b0..0x22bf`, overlapping on byte `0x53` at offset 15) into a 31-byte buffer at `[rsp+0x10..0x2e]`.
- Applies the decoding loop starting from `i = 16` (`ecx = 0x10`, stepping by `0x11`, since `16 * 0x11 ≡ 0x10 mod 256`):
  ```python
  out[i] = buf[i] ^ bl ^ ((i * 0x11) & 0xFF)
  ```

---

## 3. Solving Without Recovering the Input

Because the final decryption key `bl` is only a single byte (`0x00..0xFF`), we can recover it directly against the known `sherlockdgdg{` prefix:

- `key = 0xd8` (which corresponds to Stage 1 `bl0 = 0x66`).
- Decoding all 31 bytes with `solve.py`:

```python
buf = data[0x22a0:0x22b0] + data[0x22b1:0x22c0]
flag = bytes(b ^ 0xd8 ^ ((i * 0x11) & 0xFF) for i, b in enumerate(buf))
# b'sherlockdgdg{w@ts0ns_l@st_clu3}'
```

---

## 4. Flag & Takeaways

- **Flag:**
  ```text
  sherlockdgdg{w@ts0ns_l@st_clu3}
  ```
- **Key Takeaway:** Collapsing a multi-byte input check into a single-byte derived key reduces the entire downstream cipher to a trivial 256-key space.
