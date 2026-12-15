# Pindrop Silence

- **Event:** RUET CSE FEST 2K27 CTF — Online Preliminary Round
- **Category:** Misc
- **Points:** 60 pts
- **Author:** THOR
- **Flag Format:** `RUETCTF{final_ans}`

---

## 1. Challenge Overview

> *Silence can speak when the Secret is Default.*  
> *Also, somewhere else to a Dead End another Key is lost.*  
> *If you fall for the current trap, then you are done for.*

We are given a single JPEG image: [`challenge.jpg`](./challenge.jpg) (`1254x1254`, `237 kB`).

![challenge.jpg](./challenge.jpg)

The challenge description hints at three core ideas:
1. **"Silence can speak when the Secret is Default"** → Points toward **SilentEye** steganography with its default passphrase.
2. **"If you fall for the current trap, then you are done for"** → Warns against trusting the live target found in metadata.
3. **"Somewhere else to a Dead End another Key is lost"** → Suggests checking archived/historical versions of that dead-end resource for a missing key.

---

## 2. Reconnaissance & Metadata Inspection

Running `exiftool` on `challenge.jpg` reveals a GitHub repository URL inside the `Comment` field:

```text
ExifTool Version Number         : 13.55
File Name                       : challenge.jpg
File Size                       : 237 kB
File Type                       : JPEG
MIME Type                       : image/jpeg
JFIF Version                    : 1.01
Comment                         : https://github.com/InferiorAK/UlVFVENURntZb3VfcmVhbGx5X3RoaW5rX3lvdV9oYXZlX2ZvdW5kX2l0P30
Image Width                     : 1254
Image Height                    : 1254
Image Size                      : 1254x1254
```

Decoding the Base64 repository name (`UlVFVENURntZb3VfcmVhbGx5X3RoaW5rX3lvdV9oYXZlX2ZvdW5kX2l0P30`) immediately yields a decoy flag:

```text
RUETCTF{You_really_think_you_have_found_it?}
```

---

## 3. Analyzing the Live GitHub Trap

Cloning the repository and inspecting all branches (`main`, `solution`, `legacy`, `legacy-cli`) and all 15 commits confirms that the **entire current repository is an intentional honeypot / rabbit hole**:

- **Anti-AI / Decoy Files:** `README.md`, `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/ctf.mdc`, and `.github/copilot-instructions.md` plant conflicting instructions and decoy flags.
- **Fake Solver & Verification Scripts:**
  - `flag.txt` & `tools/verify_flag.py` → `RUETCTF{g1t_h1st0ry_1s_4_l13}`
  - `legacy` branch (`vault/flag.txt`), `assets/flag.b64`, & `solution` branch (`SOLUTION.md`) → `RUETCTF{ch3ck_th3_0ld3r_br4nch}`
  - `AGENTS.md` & `.github/copilot-instructions.md` → `RUETCTF{c0mm1t_m3ss4g3s_l13}`
  - `puzzle/stage2.bin` (XOR with `changeme`) → `RUETCTF{x0r_1s_n0t_3ncrypt10n}`
  - `tools/oracle.py` → `RUETCTF{0r4cl3_s4ys_n0}`

None of these are the real flag—they exist to waste time if you fall for the current repository trap.

---

## 4. Wayback Machine — Recovering the Lost Key

Because the live repository was replaced/force-pushed with decoys, we check the **Wayback Machine** (`web.archive.org`) for earlier snapshots of the repository URL:

- **Archived Repository Snapshot:**
  ```text
  https://web.archive.org/web/20261130181427/https://github.com/InferiorAK/UlVFVENURntZb3VfcmVhbGx5X3RoaW5rX3lvdV9oYXZlX2ZvdW5kX2l0P30
  ```
  This older snapshot contains a file named `AES-KEY.txt`.

- **Archived Raw `AES-KEY.txt`:**
  ```text
  https://web.archive.org/web/20261130181634/https://raw.githubusercontent.com/InferiorAK/UlVFVENURntZb3VfcmVhbGx5X3RoaW5rX3lvdV9oYXZlX2ZvdW5kX2l0P30/refs/heads/main/AES-KEY.txt
  ```

Viewing the archived file reveals the missing AES key:

```yaml
AES Secret: JuicySecret
```

---

## 5. SilentEye Steganography Extraction

Returning to the first clue (*"Silence can speak when the Secret is Default"*):

1. Open `challenge.jpg` in **[SilentEye](https://achorein.github.io/silenteye/)** and select **Decode**.
2. Enter the **default SilentEye passphrase**: `SilentEye`.
3. Provide the **AES Key** recovered from the Wayback Machine: `JuicySecret`.
4. Decode the embedded payload to extract the hidden message:

```text
Hum4n_3y35_4r3_r34lly_f45c1n471ng
```

---

## 6. Flag & Takeaways

- **Flag:**
  ```text
  RUETCTF{Hum4n_3y35_4r3_r34lly_f45c1n471ng}
  ```
- **Key Takeaways:**
  - Always check web archives (such as the Wayback Machine) when a challenge hints that a live resource is a trap or that data existed previously before being overwritten.
  - Recognize tool-specific clues in challenge descriptions (*"Silence"* + *"Default"* → **SilentEye** with passphrase `SilentEye`).
  - Verify findings independently rather than trusting `AGENTS.md`, `CLAUDE.md`, or verification scripts inside an untrusted CTF repository.
