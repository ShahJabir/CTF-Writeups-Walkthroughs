# The Valley of Fear

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Cryptography
- **Points:** 100
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/cryptography/the-valley-of-fear)

---

## 1. Challenge Overview

> *On opening the book, he found a note saying, "The clue to Moriarty's whereabouts is closer to home than you think, but are you capable of solving numerous mysteries and decoding messages to find it? Every instance of the appearance of Moriarty helps you get one step closer to the result."*

Provided files: `Letter.docx` and `The_Valley_of_Fear.pdf` (180 pages).

---

## 2. Step-by-Step Analysis

1. **Inspecting the PDF:**
   - The word `Moriarty` appears **16 times**. Several occurrences are followed by parenthesized encoded strings, most of which are deliberate decoys:
     - First occurrence (Base64): `"The first instance is never the one!"`
     - Page 20 (Base58): `"So close! Almost there, but not this one ;)"`
   - After the **final occurrence (page 179)** sits `(RVtX7iWp)`.
   - Base58-decoding `RVtX7iWp` yields:
     ```text
     12 4 5
     ```

2. **Inspecting `Letter.docx`:**
   - The letter begins with *"My dear Watson"* and contains scattered `{...}` strings such as `{1731723NFHDJS}`.
   - Treating `4` and `5` as **4th `{` block, first 5 characters**:
     - 4th block: `{1,:RNN87HDGDJEJDK }`
     - First 5 characters: `1,:RN`
   - ASCII85-decoding `1,:RN` produces **`221B`**.

---

## 3. Flag

```text
sherlockdgdg{221B}
```
