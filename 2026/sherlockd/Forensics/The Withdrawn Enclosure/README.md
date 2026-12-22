# The Withdrawn Enclosure

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Forensics
- **Points:** 50
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/forensics/the-withdrawn-enclosure)

---

## 1. Challenge Overview

> *In 1893, registrar Thomas Ellery catalogued Lot 417 as "A Stone of Uncertain Water." He was made to change the title the same day. He struck it through and wrote "Pale Stone, Unidentified" above it. He sealed a private note "under the lot's title as first entered."*
> *In 1901 the lot resurfaced as Lot 52, marked withdrawn, and the note was detached. The archive kept the digital file; it just never got re-saved properly.*

---

## 2. Analysis & Recovery

- PDF incremental updates append new revisions without purging older objects.
- This PDF contains **4 revisions**; revision 1 retains the embedded file `enclosure_417.zip` (object `8`), which was detached in later revisions.

```python
for m in re.finditer(rb'(\d+) 0 obj', d):
    end = d.find(b'endobj', m.end())
    body = d[m.end():end]
    si = body.find(b'stream')
    if si < 0:
        continue
    L = int(re.search(rb'/Length (\d+)', body[:si]).group(1))
    p = m.end() + si + 6
    p += 2 if d[p:p+2] == b'\r\n' else 1
    raw = d[p:p + L]
    try:
        data = zlib.decompress(raw)
    except Exception:
        data = raw
```

- The extracted ZIP is **AES-256 encrypted** with comment `"sealed under the lot's first title"`.
- Decrypting with `pyzipper` using passphrase **`A Stone of Uncertain Water`** extracts `enclosure.txt` containing the flag.

---

## 3. Flag

```text
sherlockdgdg{struck_from_the_record_not_the_file}
```
