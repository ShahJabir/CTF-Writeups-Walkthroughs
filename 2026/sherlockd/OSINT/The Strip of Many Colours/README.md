# The Strip of Many Colours

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** OSINT
- **Points:** 50
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/osint/the-strip-of-many-colours)

---

## 1. Challenge Overview

> *A parcel arrives at Baker Street holding a single strip of coloured lines and no note. "Each stripe is one moment of a film, squeezed into one line of colour," says Holmes.*
>
> *Identify the movie. Flag format: `sherlockdgdg{full_movie_title}`, all lowercase, with underscores instead of spaces.*

---

## 2. Barcode Analysis

- `movie.png` is a `6530×500` **movie barcode** with identical vertical rows — effectively a 1D strip of 6,530 RGB samples.
- No steganography, metadata text, trailing bytes, or bit-plane payloads were present. `pHYs` metadata and `4096`-byte `IDAT` chunks match ffmpeg's PNG encoder (no reverse-image matches).
- At 1 column = 1 second, runtime is **6,530 seconds ≈ 108.8 minutes**:
  - Columns `0–25`: studio logo and fade to black
  - Columns `159–160`: abrupt white flash transition
  - Palette: muted olive, tan/ochre, and blue-gray
  - Columns `6000–6070`: distinct red stripe interval followed by a bright final scene ending around column `6112`
  - Remaining columns: fade out, brief gray gap, ~250 columns of end credits

---

## 3. Film Match

Filtering films around **109 minutes** and matching both the early white flash (`~02:39`) and late red epilogue interval (`~1:40:00`) uniquely matched ***The Art of Racing in the Rain*** (within 1 second of runtime).

---

## 4. Flag

```text
sherlockdgdg{the_art_of_racing_in_the_rain}
```
