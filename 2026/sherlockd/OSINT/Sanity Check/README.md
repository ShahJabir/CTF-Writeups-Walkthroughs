# Sanity Check

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** OSINT
- **Points:** 100
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/osint/sanity-check)

---

## 1. Challenge Overview

Warm-up challenge with flag format `sherlockd{...}gdg`.

---

## 2. Solution

Inspecting the HTML source of the competition `/rules` page reveals 7 nested `div` elements inside a `hidden` container, with the flag placed inside an HTML comment at the innermost level.

---

## 3. Flag

```text
sherlockd{rules_source_sanity_check}gdg
```
