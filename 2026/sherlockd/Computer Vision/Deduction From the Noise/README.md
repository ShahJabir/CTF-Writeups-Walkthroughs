# Deduction From the Noise

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Computer Vision
- **Files:** 100 noisy grayscale PNG frames (`frame_000.png`–`frame_099.png`, `1024×160`)
- **Flag Format:** `sherlockdgdg{}`

---

## 1. Challenge Overview

> *The Yard's surveillance camera caught the culprit's calling card on the wall of 221B — but the sensor was failing, and every exposure came back drowned in static. One photograph tells you nothing. Holmes never trusted a single observation.*

We are given 100 separate exposures (`frame_000.png`–`frame_099.png`) of the same scene, each heavily corrupted by random sensor noise.

---

## 2. Approach — Multi-Frame Mean Stacking

When independent zero-mean noise is added to $N$ identical frames, averaging the frames pixel-by-pixel reduces noise variance by a factor of $N$ (standard deviation by $\sqrt{N}$):

- With $N = 100$ frames, noise standard deviation drops by **10×** ($\sqrt{100} = 10$).
- After averaging, the pixel values span `108.81..158.99`.
- Applying linear min–max normalization to `0..255` dramatically boosts contrast and reveals the hidden flag.

See [solve.py](./solve.py) for the zero-dependency pure-Python PNG stacker.

---

## 3. Recovered Image

![Recovered Flag](./result.png)

---

## 4. Flag & Takeaways

- **Flag:**
  ```text
  sherlockdgdg{s33_wh4t_h0lm3s_s33s}
  ```
- **Key Takeaway:** Temporal frame averaging (image stacking) is a classic computer vision and astrophotography technique to recover weak static signals buried in independent random noise.
