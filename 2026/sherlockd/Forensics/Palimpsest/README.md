# Palimpsest

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Forensics
- **Points:** 100
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/forensics/palimpsest)

---

## 1. Challenge Overview

> *The night Substation 7 failed, four of Holmes's people shared one incident note in a web editor. By morning someone had tidied it. "Trust only the server's own checkpoint," says Holmes.*
> *All that's left are packet captures from the four laptops, and each one drops packets. Recover what the vault line said at the checkpoint.*

---

## 2. Capture & Protocol Analysis

- Four pcaps (`alice`, `bob`, `carol`, `dave`) each fetch obfuscated client JS and open a WebSocket (`permessage-deflate`) to `/doc/incident-note`.
- Each client sends only a `join` frame; the server broadcasts an identical edit stream to all four clients (with different dropped packets in each capture).
- Aligning offsets after the `hello` frame merges all four captures with zero gaps.
- Message types:
  - **Type 1:** Encrypted edit op (`insert`, `delete`, `toggle`). Keystream is chained via `SHA256(current_render() || lam)`, so every op must be replayed in exact order.
  - **Type 2:** `snap` (32-byte SHA-256 hash + label).
  - **Type 3:** Presence updates.
  - **Text `'codec'`:** Mid-stream switch to codec v2 (occurs at render `2111` across `4000` total ops).

---

## 3. Replaying & Unlocking the Checkpoint Vault

1. Rather than re-implementing the obfuscated codec, run the captured client JS directly inside a Node `vm` with a mocked WebSocket feeding the merged stream.
2. Locate the state whose SHA-256 matches snapshot `'checkpoint: saved by alice'` — uniquely **render `3121`**.
   At render `3121`, the vault reads:
   ```text
   [vault memo] sealed = aes-128-gcm(nonce = first 12 bytes); key = sha256(the passphrase erased last)[:16]
   sealed: OqHr3m2k...
   ```
3. Collect every erased passphrase and every `sealed` blob across the full edit history and cross-test them:

```python
for s, si in seals.items():
    blob = base64.b64decode(s)
    for p in passes:
        key = hashlib.sha256(p.encode()).digest()[:16]
        try:
            pt = AESGCM(key).decrypt(blob[:12], blob[12:], None)
            print('OK', si, pt, 'AT CHECKPOINT' if s in R[CP]['s'] else '')
        except Exception:
            pass
```

Three distinct blobs decrypt to flag-shaped strings; the one active at render `3121` was unlocked by the passphrase erased right before the checkpoint (render `3117`).

---

## 4. Flag

```text
sherlockd{p4l1mps3st_7d64313d0c2ff3302f051967}gdg
```
