# Insanity Check

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** OSINT
- **Points:** 50
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/osint/insanity-check)

---

## 1. Challenge Overview

> *Before he vanished, The Cipher left one letter in the drop that wasn't encrypted. Scotland Yard missed it because they assumed everything he wrote was a puzzle.*

---

## 2. Solution

Connecting to the **Cipher's Laboratory** Discord server from [Deadletter](../../Cryptography/Deadletter/README.md) shows `#general` and a bot. Checking the **text chat attached to the `General` voice channel** reveals a single plaintext message containing the flag (no voice connection needed).

---

## 3. Flag

```text
sherlockd{th3_c1ph3r_l3ft_4_d34dl3tt3r}
```
