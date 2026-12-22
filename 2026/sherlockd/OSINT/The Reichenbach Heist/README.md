# The Reichenbach Heist

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** OSINT
- **Points:** 75
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/osint/the-reichenbach-heist)

---

## 1. Challenge Overview

> *A Stradivarius vanished from the Lalbagh Glass House before it could go to auction. Lestrade has a perimeter camera frame and three suspects who say they were elsewhere.*
> *Start with the case dossier (`https://sherlockd.gdgrvce.club/reichenbach/`). Follow the evidence to the final dispatch and submit one flag in the format `sherlockd{...}gdg`.*

---

## 2. Step-by-Step Analysis

1. **Exhibit A — Solar Shadow Calculation:**
   - Date: `2026-09-22`, Location: Lalbagh (`12.9502N, 77.5846E`), mast height: `8.5 m`, shadow length: `6.3 m`, shadow azimuth: `72°`.
   - At **`09:00 UTC`** (`14:30 IST`), solar altitude is `53.6°`, shadow azimuth is `72.3°`, and shadow length is `6.26 m` — exact match for nearest integer UTC hour **`09`**.
2. **Alibi Verification:**
   - Suspects: **Marlowe** (Sydney Barangaroo, `2:47 PM IST`), **Julian Vance** (Bengaluru, `2:32 PM IST`), **Maya Thorne** (Bangalore Palace, `2:28 PM IST`).
   - `2:47 PM IST` equals **`19:17 AEST`** in Sydney — well after sunset — disproving Marlowe's bright daylight photograph.
3. **Pivoting from Marlowe's Avatar:**
   - EXIF fields on Marlowe's avatar show `Artist: v.marlowe_1889` and `Copyright: https://sherlockd.gdgrvce.club/marlowe/`.
   - `robots.txt` reveals `/marlowe/drops/`, hosting the glyph cipher *"The Reichenbach Dispatch"*.
   - The key sheet survives in commit **`dc77902`** of the linked editions repo (removed in the subsequent commit), and the plaintext **`THE STRADIVARIUS IS MINE`** is also present in an HTML comment.
4. **Checkpoint & Formatting:**
   - Submitting `09` and `Marlowe` to `/reichenbach-checkpoint` returns `"The evidence agrees"`.
   - Combining `dispatch_surname_UTChour` with leet substitution (`a→4, e→3, i→1, o→0`) yields the flag.

---

## 3. Flag

```text
sherlockd{th3_str4d1v4r1us_1s_m1n3_m4rl0w3_09}gdg
```
