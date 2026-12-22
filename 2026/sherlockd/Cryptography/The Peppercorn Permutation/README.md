# The Peppercorn Permutation

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Cryptography
- **Points:** 50
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/cryptography/the-peppercorn-permutation)

---

## 1. Challenge Overview

> *Her stock-book was written in a private mark-alphabet and run through the tally lamp, a counting machine her father built from a church clock's wheel-train... All that survives is a clerk's fair copy of the ledger, the maker's directions for the lamp, a journal leaf that contradicts them, and a newspaper clipping of the auction.*

`crypto.zip` contains:
- A ledger copy: **5 strips × 81 characters** over the 66-character alphabet `A-Za-z0-9{}_-`.
- The lamp maker's manual.
- A contradicting journal leaf *(decoy)*.
- An auction clipping.

The live lamp oracle at `https://lamp.gdgrvce.club` accepts `POST /session` (returning `sid`) and `POST /press` (taking 11 shelves of 6 marks + a `sum mod 66` check mark, returning a 66-character `lamp` mask).

---

## 2. Step-by-Step Solution

### 1. Recovering the 66-Character Wheel Key `K`
- Filling all 11 shelves with the same character `s` (check value `6s mod 66`) lights up every index `i` where `K[i] == s`.
- Sweeping through the 66-character alphabet takes 66 queries total and reconstructs the entire key `K` (not required to be a permutation).
- *Note:* Python's default User-Agent returned `403`; switching to `curl/8.5.0` resolved it.

### 2. Reversing the Columnar Transposition
- Strips `I–V` correspond to column labels `A7 B2 C9 D4 E6`.
- Sorting by the numeric key orders the columns `B, D, E, A, C`. Placing the strips back into those slots and reading horizontally (`A` through `E`) restores the ciphertext.

### 3. Autokey Wheel Decryption
Following the maker's manual literally (each plaintext symbol feeds into the next wheel index):

```python
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789{}_-"

def decrypt(ct: str, K: str) -> str:
    out, prev = [], 0
    for j, ch in enumerate(ct):
        idx = (j % 66 + j // 66 + prev) % 66
        p = (A.index(ch) - A.index(K[idx])) % 66
        out.append(p)
        prev = p
    return "".join(A[x] for x in out)
```

The plaintext begins with `page_9_waste_book_of_lusk_and_daughters_...` and ends with `..._read_across_ward_sherlockdgdg{...}--`. Submitting the ward to `/attest` returned `{"proof":"sealed"}`.

### Why the Journal Leaf Was a Decoy
The journal claimed the wheel reversed direction on every revolution (`- j // 66`), which immediately corrupts output after index 66 — confirmed by the plaintext joke: *"he turned the wheel backwards and the ward went into smoke."*

---

## 3. Flag

```text
sherlockdgdg{qu1nc3_4nd_5cumb1e_117}
```
