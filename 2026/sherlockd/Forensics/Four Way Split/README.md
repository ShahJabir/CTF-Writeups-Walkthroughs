# Four Way Split

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Forensics
- **Points:** 344
- **Source Reference:** [dianokor/write-up](https://github.com/dianokor/write-up/tree/master/2026/sherlockd_quals/forensics/four-way-split)

---

## 1. Challenge Overview

> *Lestrade's men have been listening at Hartwell House, a firm with two wireless networks. The marker is in four pieces, split across both networks and several encryption keys.*
> *`CorpNet-Guest.22000` is the guest handshake, already extracted for cracking.*

Provided files: `wired.pcap`, `air.pcap`, and `CorpNet-Guest.22000`.

---

## 2. Capture Structure

- **`wired.pcap`:** Contains 3 TFTP transfers (`edge-01-config.txt`, `aaa-secret.part1`, `aaa-secret.part2`) and 3 RADIUS authentication pairs. The config notes `secret = base64d(part1) XOR base64d(part2)`.
- **`air.pcap`:** The first 49 frames carry the scenario; the remaining ~6,000 frames are decoy SSID noise.
  - BSSID `:01`: `CorpNet-Ent` (802.1X, 3 clients)
  - BSSID `:02` and `:03`: `CorpNet-Guest` (WPA2-PSK)
  - EAPOL Key Info uses descriptor version `0` (`0x0108`), so messages are identified by direction and nonce rather than version bits.

---

## 3. Step-by-Step Solution

### 1. Decrypting `CorpNet-Ent`
- XORing the Base64-decoded TFTP parts yields the RADIUS shared secret.
- Decrypting `MS-MPPE-Recv-Key` from each `Access-Accept` (RFC 2548) with the corresponding `Request Authenticator` recovers the first 32 bytes as each station's PMK (all 3 validated against EAPOL M2 MICs).
- Decrypting 8-byte-tag CCMP data frames (no LLC header):

```python
h = f[24:32]
pn = bytes([h[7], h[6], h[5], h[4], h[1], h[0]])
nonce = b"\x00" + f[10:16] + pn            # 00 | A2 | PN
aad = b"\x08\x02" + f[4:22] + b"\x00\x00"  # FC (Protected cleared) | A1 A2 A3 | SC=0
pt = AESCCM(k, tag_length=8).decrypt(nonce, f[32:], aad)
```

Decrypted messages reveal:
```text
preliminary marker: sherlockd{2f0c7d_4a9e23_tr0ll}gdg
ENT_U token = 2f0c7d
the last two blanks live on SSID CorpNet-Guest (WPA2-PSK). key mask: corp-[a-z]{8}-26
guest group epoch to trust = 2
#21 :01 broadcast PN=9 key=GTK#19 [epoch 1] MIC OK
ENT_G token = 4a9e23
```

### 2. Guest Handshake & PRNG Correlation
- `hashcat -m 22000` rejects descriptor version `0` (`0x0108`) with `Salt-value exception`. Even converting to mode `2500` hccapx, brute-forcing $26^8$ keys at ~550 kH/s takes ~100+ hours.
- Breakthrough: the 24-hex suffix of [Ticketmaster](../Ticketmaster/README.md) (`2f0c7d4a9e236c5f2e02de77`) starts with `ENT_U` + `ENT_G` (`2f0c7d` + `4a9e23`)!
- Both challenges used Python's `random.Random(20261109)`. Sampling `rng.choice(string.ascii_lowercase)` at offset `526` reproduces the exact guest passphrase (`corp-........-26`), whose PBKDF2 PMK validates against both `:02` (`#25`) and `:03` (`#30`) M2 MICs.

### 3. Guest Group Epoch 2
- On AP `:03`, 6 group-key frames follow the handshake. Tracking fresh frames (valid MIC, valid AES key unwrap, strictly increasing replay counter):
  - `#36` (`replay=12`): **epoch 2** (valid)
  - `#39` (`replay=12`): stale byte-identical replay (ignored)
- Decrypting the guest frames yields:
  - `GST_U = 6c5f2e`
  - `GST_G = 02de77` (from epoch 2 broadcast `#38`, `GTK#36`)

Assembling `ENT_U_ENT_G_GST_U_GST_G` matches the exact 24-hex sequence.

---

## 4. Flag

```text
sherlockd{2f0c7d_4a9e23_6c5f2e_02de77}gdg
```
