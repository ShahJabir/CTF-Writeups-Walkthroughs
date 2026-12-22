# The Visual Labyrinth

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Computer Vision
- **Points:** 100
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/computer-vision/the-visual-labyrinth)

---

## 1. Challenge Overview

> *Moriarty's vault conceals its evidence in images. Recover the gateway key, then pick the genuine records out of a shifting archive of decoys.*
> *Open the Visual Labyrinth terminal (`https://sherlockd.gdgrvce.club/visual-labyrinth/`). Download the evidence from your session and work on it locally.*

---

## 2. Solution Outline

1. Download the session evidence images from the Visual Labyrinth web terminal and extract the gateway key locally.
2. Submit the gateway key and filter the genuine records out of the rotating archive of decoys to unlock the vault.
3. On unlock, the terminal shows both an internal `sherlockdgdg{...}` string and a separate CTFd submission element using the **`sherlockd{...}gdg`** format — the latter is the accepted flag.

---

## 3. Flag

```text
sherlockd{v1su4l_l4byr1nth_cf0ee8c13633649cee02}gdg
```
