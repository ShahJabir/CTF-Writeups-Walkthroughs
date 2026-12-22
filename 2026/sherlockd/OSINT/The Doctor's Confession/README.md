# The Doctor's Confession

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** OSINT
- **Points:** 50
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/osint/the-doctors-confession)

---

## 1. Challenge Overview

> *Watson came home late with his sleeve torn and his pride in pieces. All he would say was that he had taken a corner too fast where old walls squeeze the road, and found the barrier first.*
> *Holmes didn't look up. "Interesting, Watson. You aren't the first to say those words in that very spot."*
>
> *Flag Format: `sherlockdgdg{xx.xxxx,yy.yyyy}`*

---

## 2. Identification & Pin Lookup

1. **Incident Match:**
   The clues (*"old walls squeeze the road"*, *"found the barrier first"*, *"not the first to say those words in that very spot"*) reference the **2019 F1 Azerbaijan Grand Prix** Q2 session at **Turn 8 (Castle section)** of the Baku City Circuit, where Charles Leclerc crashed into the wall and radioed *"I am stupid"* after Robert Kubica had crashed at the same corner earlier.
2. **Exact Coordinate Pin:**
   Track geometry around Turn 8 straddles latitude `40.3687`–`40.3688`, so raw corner vertices were rejected. Searching archived Google Maps joke pins for that corner uncovered a removed entry titled **`I am stewpid`** on `cybo.com` at:
   ```text
   40.36879, 49.83712
   ```
3. Rounding to 4 decimal places gives `40.3688,49.8371`.

---

## 3. Flag

```text
sherlockdgdg{40.3688,49.8371}
```
