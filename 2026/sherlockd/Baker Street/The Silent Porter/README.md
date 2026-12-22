# The Silent Porter

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Baker Street
- **Points:** 100
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/baker-street/the-silent-porter)

---

## 1. Challenge Overview

> *The night porter swears that his machine remembers every delivery. For each stroke it has two tickets to show us. Only one went through. Holmes wants the fourteen colours in order, and Watson is the only man in the building with a watch that keeps time.*

Handout files: `READ_ME.txt`, `porter.py`, `tickets.csv`, `dials.txt`, and `night-return.png`.

---

## 2. Analysis

- **Initial state:** tiles `Y F R E B L` at positions `1..6`, pointer at `3`, `brass = 0`, `ivory = 0`.
- **Per-stroke transition:** advance the pointer by the *true minute of the hour*, swap tiles according to color (`R`, `W`, `G`), and update `brass`/`ivory`.
- **`tickets.csv`:** 14 unordered tickets, each listing a dial name, local dial reading, and two candidate colors (e.g. `GW`).
- **`dials.txt` target state:** window `B E L F R Y`, pointer `3`, `brass = 3`, `ivory = 4`.
- **Clock skew relative to Watson's watch (`23:30`):**
  - `HALL`: `23:33` (`+3 min`)
  - `YARD`: `23:26` (`-4 min`)
  - `DESK`: `23:31` (`+1 min`)
  - The final stroke occurs just after midnight.

---

## 3. Solution

Normalize every ticket timestamp, wrap post-midnight times after `23:59`, sort chronologically (running from `23:38` to `00:02`), and test all $2^{14} = 16,384$ color sequences against both `porter.stroke` and an independent README-based implementation:

```python
off = {'HALL': 3, 'YARD': -4, 'DESK': 1}
for r in rows:
    h, m = map(int, r['reading'].split(':'))
    t = (h * 60 + m - off[r['dial']]) % 1440
    r['t'] = t + (1440 if t < 12 * 60 else 0)
rows.sort(key=lambda r: r['t'])
mins = [r['t'] % 60 for r in rows]

target = ('BELFRY', 3, 3, 4)
hits = [
    ''.join(ch)
    for ch in itertools.product(*[r['offered'] for r in rows])
    if run(porter.stroke, ch, mins) == target
]
# 1 match: ['RWRGRRGGWGGRGW']
```

Only a single 14-color route satisfies the final state, and `BELFRY` sets the stage for the sequel [A Carol in Brass](../A%20Carol%20in%20Brass/README.md).

---

## 4. Flag

```text
sherlocked{RWRGRRGGWGGRGW}gdg
```
