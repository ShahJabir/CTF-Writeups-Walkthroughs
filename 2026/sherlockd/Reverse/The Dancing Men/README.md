# The Dancing Men

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Reverse
- **Points:** 50
- **File:** `dancing_men.exe` (PE64 console program)
- **Goal:** Find the passkey, then recover the flag
- **Status:** Solved (passkey recovered and flag reproduced offline via static analysis; binary never executed)

---

## 1. Result

- **Passkey:** `Elementary, my dear Watson.` (27 bytes, including the trailing period)
- **Raw Flag:** `CTF{d4nc1ng_m3n_0f_b4k3r_5tr33t}`
- **Submitted Flag:** `sherlockdgdg{d4nc1ng_m3n_0f_b4k3r_5tr33t}`

---

## 2. First Look

`strings` showed essentially nothing useful — no prompts and no success/failure messages — usually a sign of **runtime decryption**:

- Anti-debug API names (`IsDebuggerPresent`, `CheckRemoteDebuggerPresent`) are obfuscated with single-byte XOR `0x5a` and resolved dynamically via `GetProcAddress`.
- The code also checks PEB flags and performs an `rdtsc` timing check. If a debugger is detected, it flips a bit (`^ 0x40`) in one key byte, producing **silent garbage output** rather than crashing.
- `main` contains a validation loop checking decrypted candidate blocks against `'C'`, `'T'`, `'F'`, `'{'`.

Because of the anti-debug checks, static analysis was the cleanest route.

---

## 3. The Keystream Function (`0x140001070`)

Everything is decrypted by a single custom **SipHash-style keystream generator**:

- Four 32-bit state words initialized with the first four **SHA-256 IV constants**: `0x6a09e667`, `0xbb67ae85`, `0x3c6ef372`, `0xa54ff53a`.
- Each key byte is absorbed with an ARX round using rotation amounts **15, 19, 25, 21**.
- Finalizes with a **block counter** and a **nonce**, emitting 16 bytes per block (the four state words, little-endian).

Rather than hand-translating assembly, a small Python interpreter executed the disassembled instructions directly (`add`, `xor`, `ror`, `lea r,[r+r]`, etc.). When the first buffer decrypted into readable English, the port was verified.

---

## 4. Derived Key Table & Four Nonces

A 256-byte table `K` is built as:

```text
K[i] = ((0x37 - i*0x63) & 0xff) ^ rdata[0x140020480 + i]
```

The keystream function is called with four different nonces:

| Nonce | Key Material | Output | Purpose |
| :--- | :--- | :--- | :--- |
| `0x1001` | `K` (256 B) | `0x13d` bytes | Banner, prompt, success/failure strings |
| `0x2002` | `K` | `0x388` bytes | **VM bytecode** |
| `0x3003` | `K` + 16 bytes written by VM | 32 bytes | Intermediate key |
| `0x3004` | That 32-byte key | 64 bytes | Keystream for the flag blocks |

Decrypting the first buffer yielded the banner `THE DANCING MEN - BAKER STREET TERMINAL [v2]` and prompt `Enter the passkey to decipher Moriarty's message:`, confirming the port.

---

## 5. The Virtual Machine

Validation runs inside a custom **bytecode VM**:

- **Instruction size:** 8 bytes; each byte is encrypted as `byte = K[(pc+k) & 0xff] ^ code[pc+k]`.
- **Fields:** `opcode = b0 - 5` (must be `<= 0x45`), `dst = b1`, `src = b2`, `imm = u32_le(b4..b7)`.
- **Dispatch:** byte table at `0x140002000` maps opcode → handler index; dword jump table at `0x140001f90` lists 27 handler addresses.
- **State:** 256 × 32-bit registers, 4 KB memory, and one compare flag.
- **Handlers:** `mov`, `add`/`sub`, `xor`, `and`/`or`, `shl`/`shr`, `rol`/`ror`, `mul`, byte load/store, `cmp`, conditional/unconditional jumps, `inc`/`dec`, `halt`.

The bytecode also includes deliberate **junk instructions and opaque predicates**.

### Initial Memory Layout
- `mem[0x000..]` — user input (max `0x40` bytes; requires **exactly 27**).
- `mem[0x400..0x4ff]` — 256-byte table `K` (called `A` below).
- `mem[0x600..0x61a]` — 27 expected bytes `E` (from `0x140020580`).
- `mem[0x680..0x68f]` — 16 constant bytes `C` (from `0x14002059b`).

### Per-Byte Validation
```text
x = rol8(in[i] ^ A[(7*i + 3) & 255], 3)
x = (x + A[(13*i + 5) & 255]) & 255
x ^= A[(29*i + 11) & 255]
x = rol8(x, 5)
check: x == E[i] ^ A[(17*i + 7) & 255]
```

On success (all 27 bytes match and length is exact), the VM sets `mem[0x100] = 1` and writes 16 key bytes: `mem[0x101+j] = C[j] ^ A[(31*j + 13) & 255]`.

---

## 6. Solving for the Passkey

Every operation is a **byte-level bijection**, so inverting backwards recovers the passkey directly:

```python
t = E[i] ^ A[(17*i + 7) & 255]
x = ror8(t, 5)
x ^= A[(29*i + 11) & 255]
x = (x - A[(13*i + 5) & 255]) & 255
x = ror8(x, 3)
x ^= A[(7*i + 3) & 255]  # passkey byte
```

This immediately produces **`Elementary, my dear Watson.`**, verified by running the VM check forward on all 27 bytes.

---

## 7. Recovering the Flag

The flag itself depends on the passkey only through passing the check:
1. `key = K (256 bytes) || mem[0x101..0x110] (16 VM-derived bytes)`.
2. `mid = ks(key, nonce=0x3003, 32 bytes)` → `final_ks = ks(mid, nonce=0x3004, 64 bytes)`.
3. Seven 64-byte candidate blocks live at `0x140020a70`. The binary XORs each with `final_ks` and accepts the first that starts with `CTF{`, is printable, and ends in `}`.

Block index `2` decrypted to `CTF{d4nc1ng_m3n_0f_b4k3r_5tr33t}`; the other six are noise/decoys.

*(Note: converted to `sherlockdgdg{...}` for CTFd submission.)*

---

## 8. Lessons Learned

- **Empty `strings` output signals runtime decryption** — inspect routines called right before the first output call.
- **Execute disassembled instructions in Python** when porting custom ARX crypto; readable strings give instant verification.
- **Invert bijective byte checks** instead of brute-forcing.
- **Silent-corruption anti-debug** is a strong reason to favor static analysis.

---

## Flag

```text
sherlockdgdg{d4nc1ng_m3n_0f_b4k3r_5tr33t}
```
