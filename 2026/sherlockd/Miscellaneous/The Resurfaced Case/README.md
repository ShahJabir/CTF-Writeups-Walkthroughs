# The Resurfaced Case

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Miscellaneous
- **Points:** 75
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/miscellaneous/the-resurfaced-case)

---

## 1. Challenge Overview

> *Dr John H Watson's trainee identity remains registered in the Scotland Yard personnel gateway, but his legacy access phrase was not included in the recovered briefing. Recover Watson's trainee credentials using publicly available information, enter the personnel system, obtain sufficient clearance to access the internal archive, and determine the contents of the intercepted transmission.*

Given portal `scotland-yard-ctf.vercel.app` and username `watson.trainee`.

---

## 2. Step-by-Step Solution

1. **OSINT to GitHub:** HTML comments on the root page reference *"one who tends the world's code"* and *"creature with eight arms"* (Octocat → GitHub), pointing to the public repo **`JHW-221B-public-casebook`**.
2. **Git History Credential Recovery:** A notice hints that *"revision histories may persist"*. Searching commit history reveals a deleted note describing the passphrase recipe (`street name + first posting year + telegram closing punctuation`).
3. **Clearance Upgrade (Mass Assignment):** The profile UI only exposes `displayName` and `department`, but `PATCH /api/profile` also accepts `clearance: 7` (VII):
   ```python
   s.patch(B + "/api/profile", json={"displayName": "Watson", "department": "Field", "clearance": 7})
   ```
4. **Archive Terminal:** Because wrong commands trigger a 60-second lockout, decoding the ROT13 spool in the maintenance tab gives the exact syntax:
   ```text
   ARCHIVE RETRIEVE --CASE SY-221B --SEAL VII-R4
   ```
5. **Video Timestamp & Repeating XOR:** `/media/reel-221b-1937.mp4` redirects to YouTube. Gathering `watch=2`, `route=21`, and `locker=37` from the evidence documents points to timestamp **`02:21:37`**, which shows an `INTERCEPTED TRANSMISSION` card with a Base64 envelope.
6. **Decoding:** Base64-decode and repeat-XOR with **`IRENEADLER`** (*"THE WOMAN"* is just an alias, not the key):

```python
envelope = "OjogPCkuJychNS01PnktchsrcT96DXR7GnUoO3ErfA1xKHVxczE="
raw = base64.b64decode(envelope)
flag = bytes(b ^ b"IRENEADLER"[i % 10] for i, b in enumerate(raw)).decode("ascii")
```

---

## 3. Flag

```text
sherlockdgdg{7h3_g4m3_15_4lw4y5_4f007}
```
