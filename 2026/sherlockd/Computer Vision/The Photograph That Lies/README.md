# The Photograph That Lies

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Computer Vision
- **Points:** 50
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/computer-vision/the-photograph-that-lies)

---

## 1. Challenge Overview

> *Two photographs were recovered from Sherlock Holmes' study. Inspector Lestrade insists that both photographs were taken at the same scene and contain the same evidence.*
> *Determine what evidence was changed between the two photographs. The altered evidence is the key to solving the case.*

`handout.zip` contained `case.txt.docx` (noting `"3/3 attempts"`), `evidence_A.png`, and `evidence_B.png` (both `1536×1024` RGB).

---

## 2. Analysis

- **Metadata (`tEXt` chunks):** Both images share `Case=221B`, `Camera=Unknown`, `Lens=50mm`, and `Investigator=S. Holmes`; only `Exposure` differs (`A=1/47`, `B=1/48`).
- **Pixel diff & feature matching:** `1,572,470` of `1,572,864` pixels differ because the two frames are rendered from different camera angles; SIFT only matches book-spine lettering.
- **Steganography checks (all negative):** `zsteg`, sequential channel/bit LSBs, `A ^ B`, FFT, OpenStego/Stegosuite dictionary checks, and blind watermark checks yielded no hidden strings.

---

## 3. Object-Level Comparison (YOLO)

Visual inspection left several candidates:
- **Only in `A`:** pocket watch (~10:10), magnifying glass, map, bust
- **Only in `B`:** newspaper (*The London Chronicle*), foreground chair, rug
- **Modified in both:** letter

Running 3 COCO object detection models (`yolov8n.pt`, `yolov8x.pt`, `yolo11x.pt`) at `conf ∈ {0.25, 0.1}` and `imgsz=1536`:

```python
for mn in ['yolov8n.pt', 'yolov8x.pt', 'yolo11x.pt']:
    m = YOLO(mn)
    for conf in (0.25, 0.1):
        for name, p in (('A', pa), ('B', pb)):
            r = m.predict(p, conf=conf, imgsz=1536, verbose=False)[0]
            print(mn, conf, name, Counter(r.names[int(c)] for c in r.boxes.cls))
```

The only class consistently detected exclusively in `A` across all three models was **`clock`** (the pocket watch). Testing naming variants (`pocket_watch`, `pocketwatch`, `watch`) resolved to **`watch`**.

---

## 4. Flag

```text
sherlockdgdg{watch}
```
