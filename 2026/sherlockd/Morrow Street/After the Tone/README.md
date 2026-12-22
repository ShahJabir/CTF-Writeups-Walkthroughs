# After the Tone

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Morrow Street
- **Points:** 75
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/morrow-street/after-the-tone)

---

## 1. Challenge Overview

> *Ruth had worked the night desk at Morrow Street for eleven years... found a reel in a biscuit tin, along with a page torn from a book. "Without contraries is no progression." [...] They play the same announcement in both ears all day. Mine runs back towards the beginning.*
>
> *Management says she left before the last call. I want her night receipt.*

---

## 2. Spectrogram Analysis

`line.wav` is a 53-second, 16-bit stereo WAV (`24 kHz`).

- **Decoy (`L` channel spectrogram):**
  ```text
  PUBLIC DESK / LEFT CHANNEL / LOW BIT / FORWARD
  FRAME 84 / EVERY FRAME / AES-128-GCM
  KEY / ASCII / SERVICE-DESK-467 / OFFICE COPY
  ```
  Decrypting `L` at frame `84` with `SERVICE-DESK-467` yields only a practice note with no flag.

- **Real instructions (time-reversed `L - R` difference spectrogram):**
  Following *"contraries"* (`L - R`) and *"runs back towards the beginning"* (reverse time):
  ```text
  BACK OFFICE / RIGHT CHANNEL / LOW BIT / FORWARD
  FRAME 8642 / EVERY FRAME / AES-128-GCM
  KEY / ASCII / RIVER-GLASS-8642 / KEEP THIS REEL
  ```

---

## 3. Extracting & Decrypting the Night Receipt

Collecting the **right channel LSBs** starting at frame `8642` (MSB-first byte packing) gives `[2-byte BE length][12-byte nonce][ciphertext][16-byte GCM tag]`:

```python
lsb = d[8642:, 1].astype(np.int32) & 1
raw = np.packbits(lsb[:len(lsb) // 8 * 8].astype(np.uint8)).tobytes()
n = int.from_bytes(raw[:2], 'big')
body = raw[2:2 + n]
nonce, ct, tag = body[:12], body[12:-16], body[-16:]
pt = AES.new(b'RIVER-GLASS-8642', AES.MODE_GCM, nonce=nonce).decrypt_and_verify(ct, tag)
```

Decrypting returns the `"NIGHT / SIGNED R. VALE"` receipt containing the flag. *(Note: v1 initially held `CTF{STILL_HERE_6V4PK}`; organizers re-released v2 with the updated `sherlocked{...}gdg` format.)*

---

## 4. Flag

```text
sherlocked{STILL_HERE_6V4PK}gdg
```
