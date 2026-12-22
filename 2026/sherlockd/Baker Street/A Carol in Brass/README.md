# A Carol in Brass

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Baker Street
- **Points:** 100
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/baker-street/a-carol-in-brass)

---

## 1. Challenge Overview

> *In the belfry, twenty-four brass singers hold the halves of a Christmas message. The organ builder has a photograph of the choir after the carol. Holmes wants to know what the singers held before the first note.*

Follow-up to [The Silent Porter](../The%20Silent%20Porter/README.md), using its recovered 14-color route `RWRGRRGGWGGRGW`. The handout contains `READ_ME.txt` and `carol.jar` (`Carol.class` and `score.bin`, 1,792 bytes).

---

## 2. Format & Disassembly (`Carol.class` + `score.bin`)

- 24 singers each hold two card halves forming coordinates in a `6×6` Polybius square (row = upper half, col = lower half), yielding a 24-character answer ending in an 8-character workshop number.
- Running the jar prints the final photograph and ending counters regardless of route:
  ```text
  $ java -jar carol.jar RWRGRRGGWGGRGW
  St Anne's / Christmas morning / last photograph
  Upper and lower marks, in seat order:
  [3, 0, 5, 1, 1, 2, 4, 5, 1, 5, 0, 3, ... , 1, 3, 1, 1, 0, 0]
  Clock readings: 334 334
  Hands: 1 1
  ```
  Reading the photograph directly produces nonsense (`S5I3LDI6QYOQUBH6IBXY5JHA`).
- **`score.bin` layout (`2 + 12 + 2 + 96×18 + 48 = 1,792` bytes):**
  - `u16`: step count `N = 221`
  - 2 × `(u16 head, u16 hand, u16 tick)`: barrel 0 starts at `(9098, 4, 0)`, barrel 1 at `(48667, 17, 2)`
  - `u16`: row count (`96`), followed by 96 rows of 9 `u16` values
  - 48 bytes: final photograph values
- **Route mapping:** validates `[RGW]{14}` and indexes `"WRG"` (`W=0, R=1, G=2`).
- **Interleaving rule:** at each step, `b = 1 if tick[0] > tick[1] else 0`, advancing `tick[b]` by `1 + row[8] % 5`. The sexton's claim that *"the treble finished before the bass began"* is false — both barrels interleave throughout.

---

## 3. Permutation Inversion

Because `play()` never reads the values inside `wheel` — every swap index depends only on `rows`, `stops`, `hand`, `tick`, and `day` — the entire 221-step performance is a single fixed permutation over `0..47`:

```python
w = list(range(48))  # w[pos] = original slot index currently sitting at pos
def turn(a, c):
    w[a], w[c] = w[c], w[a]

for day in range(N):
    b = 1 if tick[0] > tick[1] else 0
    row = rows[head[b]]
    s = stops[(day + hand[b] + 3 * b) % 14]
    x = (row[2] + hand[b] + s) % 24
    y = (row[3] + hand[1 - b] + day) % 24
    p, q = 2 * x + b, 2 * y + 1 - b
    op = row[1]
    if op == 0:
        turn(p, q)
    elif op == 1:
        turn(p, q); turn(q, (p + 2) % 48)
    elif op == 2:
        for j in range(1, 2 + row[4] % 9):
            turn(p, (p + 2 * j) % 48)
    elif op == 3:
        for j in range(4):
            turn((p + 2 * j) % 48, (q + 48 - 2 * j) % 48)
    elif op == 4:
        turn(p, p ^ 1); turn(q, q ^ 1)
    head[b] = row[5 + (hand[1 - b] + s + row[4] + tick[b]) % 3]
    hand[b] = (hand[b] + row[4] + s + 1) % 24
    tick[b] += 1 + row[8] % 5

for i in range(48):
    init[w[i]] = photo[i]
```

Cross-checking the final simulation state gives `ticks = [334, 334]` and `hands = [1, 1]`, matching `carol.jar` identically, and decoding `init` through the `6×6` Polybius square yields:

```text
THEANGELISHOLLOWR8NJ6W4C
```
(`THE ANGEL IS HOLLOW` + workshop number `R8NJ6W4C`, 24 characters total.)

---

## 4. Flag

```text
sherlocked{THEANGELISHOLLOWR8NJ6W4C}gdg
```
