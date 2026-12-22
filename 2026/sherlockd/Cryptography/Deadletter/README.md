# Deadletter

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Cryptography
- **Points:** 100
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/cryptography/deadletter)

---

## 1. Challenge Overview

> *You've been brought in by Sherlock to run Operation DEADLETTER: reconstruct what the intruder, known only as The Cipher, did, undo their obfuscation, and expose the trail before it goes cold.*
> *Every lead is real. Every dead end is intentional.*

Two PNG artifacts were provided: `id_badge.png` (`730×756`, employee `A. CIPHER`, badge `RGL-04471`, Ridgeway Labs) and `safehouse.png` (`1024×509`, dark concrete house marked `15A`).

---

## 2. Stage 1 — LSB Extraction & Shared-Factor RSA

- Inspecting PNG chunks and trailing data showed nothing abnormal, but plotting bit plane `0` revealed structured data packed in the top rows of both images.
- Extracting row-major RGB LSBs (MSB-first) yields `[4-byte big-endian length][JSON]`:

```python
a = np.array(Image.open(path).convert("RGB"))
by = np.packbits((a & 1).reshape(-1)).tobytes()
n = struct.unpack(">I", by[:4])[0]
payload = by[4:4 + n]
```

- `id_badge.png` yielded `{"n_a", "e": 65537, "c"}` (1024-bit modulus).
- `safehouse.png` yielded `{"n_b", "alphabet"}` (1023-bit modulus + shuffled 63-character alphabet of `A-Za-z0-9_`).
- Computing `gcd(n_a, n_b)` uncovered a **shared 512-bit prime factor**, factoring `n_a` immediately and decrypting `c` into a 39-character string.
- Interpreting the string as a **base-63 integer** (most-significant digit first) over the custom `alphabet` decoded to a Discord invite URL:

```python
n = 0
for ch in ct:
    n = n * 63 + alpha.index(ch)
invite = n.to_bytes((n.bit_length() + 7) // 8, "big")
# b'https://discord.gg/<redacted>'
```

---

## 3. Stage 2 — The Handler Bot & 4-Byte Salted AES-ECB Seal

Joining the **Cipher's Laboratory** server and DMing **The Handler** (`hello`, `yes`) returned a three-prime RSA factorization task (`n = p * q * r`):
1. `p`: exposed in the clear (e.g. `3347447927`, and `3495144551` on the fresh session).
2. `q`: sealed inside a 32-byte AES-ECB ciphertext.
3. `r`: `4471` (taken from badge ID `RGL-04471`).
4. Public verification check: `n mod 1000003` (e.g. `391052`, fixing `q ≡ 824405 mod 1000003`).

Hint 1 clarified the key derivation:
> *The seal on the second prime was forged from two things: the prime he showed you, and a pinch of salt. The salt is only four bytes long, but each byte can be anything from 0 to 255.*

Because the seal is 32 bytes (2 AES blocks), the plaintext `q` is a 16–31 byte decimal string with PKCS#7 padding. Testing all $2^{32}$ salts in OpenMP C with `key = SHA256(str(p) || salt)`:
1. Decrypt only the **second (last) block** first and reject immediately if PKCS#7 padding is invalid.
2. Only on valid padding, decrypt the first block and verify ASCII decimal digits.
3. Check `q mod 1000003` against the bot's congruence clue, then confirm primality.

```c
memcpy(m, "3347447927", 10);
memcpy(m + 10, s, 4);        // str(p) || salt
sha256(m, 14, key);          // AES-256 key
aes_dec(key, SEAL + 16, pt + 16);
pb = pt[31];
if (pb < 1 || pb > 16) return;
for (i = 32 - pb; i < 32; i++) if (pt[i] != pb) return;
aes_dec(key, SEAL, pt);
if (!isdig(pt, 32 - pb)) return;
// Verify int(pt) % 1000003 == 824405
```

A 170-thread machine swept the entire $2^{32}$ space in ~18 seconds, recovering the salt and the 20-digit prime `q` (padded with 12 bytes of `0x0c`). After requesting a fresh challenge window (`hello`, `yes`), re-running took ~16 seconds and returned `capture.pcap`.

---

## 4. Stage 3 — Smooth-Order Diffie–Hellman in `capture.pcap`

- `capture.pcap` captured a Diffie–Hellman key exchange whose prime satisfies `p - 1` being **smooth**.
- Applying **Pohlig–Hellman** solved the discrete log and recovered the shared secret `s`.
- Decrypting the accompanying AES-256-CBC ciphertext with key `SHA256(str(s))` yielded the flag (no `gdg` suffix on this challenge).

---

## 5. Flag & Dead Ends

- **Flag:**
  ```text
  sherlockd{c1ph3rs_l4st_h4ndsh4k3_3xp0s3d}
  ```
- **Dead ends noted:** The barcode width pattern on `id_badge.png` didn't match valid Code128 and the logo text (`RIDGEWAY LARS`) was simply an AI-image artifact.
