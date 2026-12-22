# The Quiet Correspondent

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** OSINT
- **Points:** 100
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/osint/the-quiet-correspondent)

---

## 1. Challenge Overview

> *Recover the four statements. Each yields one word. Assemble them in the order they were filed and apply C.'s private typeface.*
> *First lead: he kept a public workbench where every change is signed and every draft is kept in branches.*
> *The last room is kept at the lodge. A cat named Mr Matchie keeps the counter, and he opens the last room for a treat.*

`osint.zip` contains `instructions.pdf` matching the prompt description. All genuine persona accounts across GitHub, X, and YouTube were created on **`2026-09-19`**, helping separate real clues from noise.

---

## 2. Step-by-Step Recovery

1. **Statement I (GitHub):**
   The *"public workbench"* is GitHub. In `quiet-correspondent/case-file-1919`'s `README.md`, the sequence `22-5-12-12-21-13` decoded with A1Z26 gives **`VELLUM`**.
2. **Statement II (X):**
   The README links to X account `lensman_ii`. Its pinned tweet image strikes through the words *Quiet Unsent Ink Letters Lies*; taking the initials yields **`QUILL`**.
3. **Statement III (YouTube Morse):**
   Searching `"Mr Matchie"` leads to a 14-second video on `@wire-room-1919` containing a 700 Hz Morse tone (120 ms unit): `.--. .... --- ... .--. .... --- .-.` → **`PHOSPHOR`**.
4. **Statement IV (Vigenère):**
   The video description contains ciphertext `MIJRVM` with a clue referencing the crossing where the first subway passed under the river (decrypted via `A=0`, subtracting the key). The linked panorama (`rooms.gdgrvce.club/the-crossing/`) shows **Tower Bridge** → key `TOWERB`:
   ```python
   def vig(c, k, sign=-1):
       out, i = [], 0
       for ch in c.upper():
           if ch.isalpha():
               out.append(A[(A.index(ch) + sign * A.index(k[i % len(k)])) % 26])
               i += 1
           else:
               out.append(ch)
       return "".join(out)
   # vig("MIJRVM", "TOWERB") -> "TUNNEL"
   ```
   *(Using `TOWERS` from Tower Subway produces `TUNNEU` instead; Hint 1 confirms `"The plate on the wall outranks the number over the door"`.)*
5. **Private Typeface & Last Room:**
   Applying `E→3, I→1, O→0, T→7` in lowercase only to the first four words gives `v3llum_qu1ll_ph0sph0r_7unn3l`.
   Submitting `treat time` to the **Mr Matchie** Discord bot (`/verify`) unlocks a form for the four statements, returning a PDF named **`l3v3l`** (*"read it from the sheet's own edge"* → word 5 = **`l3v3l`**).
   Applying Atbash followed by Caesar shift **`+22`** (digits unchanged) yields word 6 = **`k3a3k`**.

---

## 3. Flag

```text
sherlockd{v3llum_qu1ll_ph0sph0r_7unn3l_l3v3l_k3a3k}gdg
```
