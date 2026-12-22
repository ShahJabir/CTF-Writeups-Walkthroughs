# The Musgrave Ritual

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Miscellaneous
- **Points:** 150
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/miscellaneous/the-musgrave-ritual)

---

## 1. Challenge Overview

> *A colour ledger survives from the Musgrave estate... copy the little stamp from the finished picture, dashes and all, and lay its impression over the marks on the slip. Where the two impressions agreed, the ink vanished.*
>
> `1b 3c 20 2e 26 61 24 20 49 55 17 58 4d 02 61 38 3c 75 66 33 21`
>
> *Submit the ward as `sherlockd{...}gdg`.*

---

## 2. Three-Part Walkthrough

### Part 1 — Excel Pixel Canvas & Stamp XOR
- `the-musgrave-ritual.xlsx` contains a single `3000×4000` grid where every cell stores `base64("#RRGGBB")`.
- Rendering all cells as pixels produces a poster titled *"A CASE IN THREE PARTS"* with a bottom-right stamp reading **`MUSGRAVE-1919-PALETTE`** (21 bytes).
- XORing the stamp against the slip hex yields a Reddit shortlink:

```python
slip = bytes.fromhex("1b3c202e26612420495517584d0261383c75663321")
print(bytes(a ^ b for a, b in zip(slip, b"MUSGRAVE-1919-PALETTE")))
# b'Visit redd.it/1yp02gd'
```

### Part 2 — Baconian Base32 & Dancing-Men Steghide
- The post author's comment contains 79 groups of 5 `A/B` characters (*"plain strokes and crossed ones, set down in fives"*).
- Mapping `A=0, B=1` into 5-bit Base32 yields `https://sherlockd.gdgrvce.club/archive/rite/plate`.
- That page holds an image, a dancing-men cipher strip, and a riddle stating the dancing-men text is **the key, not the answer**.
- Decoding the strip yields `sherlockd{d4nc3_0f_th3_musgr4v3_1919}gdg`, which acts as the **steghide passphrase** for the image, extracting `beneath.txt`.
- `beneath.txt` links to the gatehouse and asks: *"needle without thread, face without voice, points north"* → **`compass`**.

### Part 3 — Gatehouse, Fragmented QR, & Docket
- Submitting `compass` at the gatehouse returns a Google Drive link and a gatekeeper seal (`MR-<redacted>`).
- The Drive folder contains `case` (`845` `1×5` slices — decoy rickroll QR), `000.exe` (.NET binary with decoy flag `sherlockd{th3_c0l0ur_w4s_th3_w1tn3ss}gdg`), `scraps` (`845` `5×1` slices), and `shelves.txt` (*"13 per shelf, 65 shelves"*).
- Arranging the `845` `scraps` slices (`13` across × `65` down) forms a valid `65×65` QR pointing to `/archive/present/desk`.
- Submitting the gatekeeper seal while authenticated to CTFd reveals the flag in the docket.

---

## 3. Flag

```text
sherlockd{mvsgr4v3_r1tu4l_catechism_cd_b173eae288b984cbaff725f6}gdg
```
