# The Photograph at 221 B

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Forensics
- **Points:** 50
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/forensics/the-photograph-at-221b)

---

## 1. Challenge Overview

> *A stranger arrives at 221B Baker Street... they set a single photograph on the table, ask that a meeting place be found from it, and vanish into the London fog...*
> *Watson, ever the note-taker, insists there is more to the photograph than meets the eye...*

---

## 2. Step-by-Step Solution

1. **EXIF inspection:**
   ```text
   ImageDescription : For those who look closer.
   GPS              : 51°31'57.79"N 0°7'37.21"W
   ```
   The GPS coordinates point to **St Pancras Station** in London.

2. **Appended ZIP archive:**
   At offset `986302` after the JPEG EOI marker, a ZipCrypto-protected archive holds `watson_note.txt`.

3. **Cracking & final deduction:**
   Cracking the archive with `john` + `rockyou` recovers the password **`STPANCRAS`**.
   `watson_note.txt` identifies the meeting spot as the Eurostar terminal and the platform as *"the number of fingers on two hands"* (**`10`**), formatted as `sherlockdgdg{STATION_PLATFORM}`.

---

## 3. Flag

```text
sherlockdgdg{STPANCRAS_10}
```
