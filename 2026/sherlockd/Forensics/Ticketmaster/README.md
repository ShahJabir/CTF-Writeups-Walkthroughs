# Ticketmaster

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Forensics
- **Points:** 50
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/forensics/ticketmaster)

---

## 1. Challenge Overview

> *Mycroft's people have tapped the uplink of a workstation running one of Moriarty's implants. It talks to `vault.example` over TLS 1.3, but it's built so its operators can still read its traffic. Recover the file the vault actually accepted.*

---

## 2. Traffic Overview

Ignoring random background noise (HTTP, NTP, ICMP), host `.60` performs only two activities:
1. **TLS 1.3 to `vault` (`.10:443`):** Flow `50001` starts mid-stream (missing handshake), while 11 flows (`50010–50050`) use PSK resumption + `0-RTT`.
2. **35 DNS queries (no replies):** Formatted as `<62hex>.<seq>-<group>.t.cdn-metrics-edge.example` (31 bytes each), with 1 missing chunk per 5-chunk group and separate parity chunks `p0..p6`.

---

## 3. Step-by-Step Solution

### 1. Reconstructing DNS Exfiltration via XOR Parity
```python
for g in sorted(parity):
    idx = range(g * 5, g * 5 + 5)
    miss = [i for i in idx if i not in data]
    if len(miss) == 1:
        data[miss[0]] = reduce(xor, [data[i] for i in idx if i in data], parity[g])
plain = zlib.decompress(b''.join(data[i] for i in range(n)))
```
Decompressing the `0x78da` zlib stream reveals `"SEALED ESCROW"`.

### 2. RSW96 Time-Lock Puzzle
- The escrow holds an RSW96 time-lock: `y = 2^(2^t) mod n` with `t = 3,221,225,472`, and AES-128-GCM key `sha256(y)[:16]`.
- Because `n` resisted ECM, P-1, Fermat, and FactorDB, running sequential squaring (GMP `mpz_powm` checkpointed every `2^24` squarings, then OpenSSL Montgomery squaring) recovered `y`.

### 3. Decrypting All TLS 1.3 Flows
- Opening the escrow produces the keylog (`CLIENT/SERVER_TRAFFIC_SECRET_0`, `RESUMPTION_MASTER_SECRET`) for flow `50001`. Tracking sequence numbers and `KeyUpdate` reveals `GET /upload/vault.bin/session` (`"mode":"0rtt-chunks"`) and 3 `NewSessionTicket` PSKs for flows `50010`, `50040`, and `50050`.
- Each `0-RTT` PUT includes an `X-Escrow-KS` header containing the client's **x25519 private key** for the next DHE flow, decrypting all 11 flows (every Finished MAC verified).

### 4. Reassembling Only Accepted Chunks
HTTP responses separate accepted writes from rejected/overwritten ones:
- `50030` → `409 Conflict` (ignored)
- `50012` 0-RTT → `425 Too Early` (only the 1-RTT retry returned `201`)
- `50040–50042` → decoy upload rejected at TLS `0-RTT` (`3110` bytes, decoy flag)
- Accepted sequence:
  `50010 (0–538)` → `50015 (539–916)` → `50013 (917–1512)` → `50014 #1 (1513–1957)` → `50012 1-RTT (1958–2599)` → `50014 #2 (2600–3111)`.

Only this sequence passes the gzip CRC check, yielding `vault/flag.txt`.

*(Its 24-hex suffix `2f0c7d4a9e236c5f2e02de77` matches the 4 concatenated tokens in [Four Way Split](../Four%20Way%20Split/README.md), both generated from Python `random.Random(20261109)`.)*

---

## 4. Flag

```text
sherlockd{t1ck3tm4st3r_2f0c7d4a9e236c5f2e02de77}gdg
```
