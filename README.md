<!-- Header -->

<a id="top"></a>

<div align="center">

<pre>
 ██████╗████████╗███████╗    ██╗    ██╗██████╗ ██╗████████╗███████╗██╗   ██╗██████╗ ███████╗
██╔════╝╚══██╔══╝██╔════╝    ██║    ██║██╔══██╗██║╚══██╔══╝██╔════╝██║   ██║██╔══██╗██╔════╝
██║        ██║   █████╗      ██║ █╗ ██║██████╔╝██║   ██║   █████╗  ██║   ██║██████╔╝███████╗
██║        ██║   ██╔══╝      ██║███╗██║██╔══██╗██║   ██║   ██╔══╝  ██║   ██║██╔═══╝ ╚════██║
╚██████╗   ██║   ██║         ╚███╔███╔╝██║  ██║██║   ██║   ███████╗╚██████╔╝██║     ███████║
 ╚═════╝   ╚═╝   ╚═╝          ╚══╝╚══╝ ╚═╝  ╚═╝╚═╝   ╚═╝   ╚══════╝ ╚═════╝ ╚═╝     ╚══════╝
</pre>

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1000&color=00FF41&center=true&vCenter=true&width=580&lines=CTF+Writeups;Web+Walkthroughs;Pwn+and+Reverse+Engineering;Crypto+and+Forensics+Solutions;Every+step+explained)](https://git.io/typing-svg)

<br/>

<!-- Repo Badges -->

![Author](https://img.shields.io/badge/Author-ShahJabir-00FF41?style=for-the-badge&logo=github&logoColor=black)
![Focus](https://img.shields.io/badge/Focus-CTF_Writeups_%26_Walkthroughs-1E1E2E?style=for-the-badge&labelColor=89B4FA&color=1E1E2E)
![Last Commit](https://img.shields.io/github/last-commit/ShahJabir/CTF-Writeups-Walkthroughs?style=for-the-badge&color=A6E3A1&labelColor=1E1E2E)

<br/>

<!-- Interactive Quick-Jump Navigation -->

[📖 About](#about) •
[📁 Structure](#structure) •
[🔄 Methodology](#workflow) •
[🗂️ CTF Log](#ctf-log) •
[🎯 Categories](#categories) •
[⚔️ Formats & Platforms](#formats) •
[🧰 Toolkit](#toolkit) •
[📝 Template](#template)

</div>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

<a id="about"></a>

#### `~$ whoami && cat about.txt`

> **A structured collection of Capture The Flag (CTF) writeups, exploit scripts, and step-by-step technical walkthroughs.**
> Each writeup breaks down the challenge from initial reconnaissance and vulnerability discovery to payload development and flag capture.

```bash
┌──[taqi@ctf]─[~]
└─$ cat about.txt

  Repository  : CTF-Writeups-Walkthroughs
  Maintainer  : Shah Jabir Taqi (ShahJabir)
  Domains     : Web · Pwn · Reverse Engineering · Cryptography · Forensics · OSINT · Misc
  Contents    : Challenge breakdowns, reproduction steps, solve scripts, and takeaways
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

<a id="structure"></a>

#### `~$ tree -L 3 ./`

### 📁 Repository Structure

<details>
<summary><b>📂 Click to inspect directory layout</b></summary>
<br/>

```text
CTF-Writeups-Walkthroughs/
├── 2026/
│   └── <ctf-event-name>/
│       ├── README.md                 # Event overview & challenge index
│       ├── web/
│       │   └── <challenge-name>/
│       │       ├── README.md         # Step-by-step walkthrough
│       │       ├── solve.py          # Exploit / automation script
│       │       └── artifacts/        # Challenge files (if redistributable)
│       ├── pwn/
│       ├── rev/
│       ├── crypto/
│       └── forensics/
└── README.md
```

</details>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

<a id="workflow"></a>

#### `~$ ./methodology.sh --visual`

### 🔄 Solve Methodology

```mermaid
flowchart LR
    A["🔍 Recon & Enumeration"] --> B["🧠 Vulnerability / Logic Analysis"]
    B --> C["⚙️ Exploit / Script Development"]
    C --> D["🚩 Flag Capture"]
    D --> E["📝 Walkthrough & Key Takeaways"]
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

<a id="ctf-log"></a>

#### `~$ ls -la ./events/`

### 🗂️ CTF Event Log

<details open>
<summary><b>📅 Competitions & Writeups Index (Click to toggle)</b></summary>
<br/>

| Year | CTF Event                                                               | Categories                                                                | Status | Directory                        |
| :--- | :---------------------------------------------------------------------- | :------------------------------------------------------------------------ | :----: | :------------------------------- |
| 2026 | [RUET CSE FEST 2K27 CTF (Online Preli)](./2026/RUET_CSE_FEST_2k27_CTF/) | `Web` `Pwn` `Rev` `Crypto` `Forensics` `OSINT` `Misc` `Hardware` `Mobile` |   ✅   | `./2026/RUET_CSE_FEST_2k27_CTF/` |
| 2026 | [Sherlock'd CTF 2026 Qualifiers](./2026/sherlockd/)                     | `Web` `Rev` `Crypto` `Forensics` `OSINT` `Misc` `CV` `Stego` `Baker St` `Morrow St` |   ✅   | `./2026/sherlockd/`              |

<!--
Example row:
| 2026 | [Example CTF](./2026/example-ctf/) | `Web` `Crypto` `Forensics` | ✅ | `./2026/example-ctf/` |
-->

</details>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

<a id="categories"></a>

#### `~$ cat categories.yaml`

### 🎯 Categories & Coverage

<details>
<summary><b>🧩 Click to explore CTF categories & techniques covered</b></summary>
<br/>

| Category                         | Core Topics & Attack Vectors                                                                            |
| :------------------------------- | :------------------------------------------------------------------------------------------------------ |
| 🌐 **Web Exploitation**          | SQL Injection, XSS, CSRF, SSRF, SSTI, XXE, IDOR, Auth/JWT Bypass, Deserialization, Prototype Pollution  |
| 💥 **Binary Exploitation (Pwn)** | Stack/Heap Overflow, Format String, ROP Chains, Ret2libc, Shellcoding, ASLR/NX/Canary Bypasses          |
| 🔍 **Reverse Engineering**       | x86/x64 & ARM Disassembly, ELF/PE Analysis, Decompilation, Anti-Debug Bypass, Custom VM/Obfuscation     |
| 🔐 **Cryptography**              | RSA Attacks (Wiener, Hastad, Common Modulus), AES/ECB/CBC Oracle, XOR, PRNG Cracking, Classical Ciphers |
| 🕵️ **Forensics**                 | PCAP & Network Traffic, Memory Forensics, Steganography, File Carving, Disk & Log Analysis              |
| 🛡️ **Blue Team / DFIR**          | Incident Response, SIEM/Log Hunting, Malware Triage, Threat Detection, Artifact Timeline                |
| 🔌 **Hardware & IoT**            | Firmware Extraction, UART/JTAG/SPI, RF/SDR Signal Analysis, Embedded Exploitation                       |
| 🛰️ **OSINT & Misc**              | Metadata Extraction, Geolocation, Git/DNS Recon, Scripting Automation, Logic & Encoding Puzzles         |

</details>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

<a id="formats"></a>

#### `~$ cat formats_and_platforms.md`

### ⚔️ CTF Formats & Platforms

<details>
<summary><b>🏟️ Click to explore CTF formats & competition types</b></summary>
<br/>

| Format                            | Description                                                                                                                                |
| :-------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| 🧩 **Jeopardy**                   | Classic category-based challenges (Web, Pwn, Rev, Crypto, Forensics, OSINT, Misc) solved independently for points.                         |
| ⚔️ **Attack-Defense (A/D)**       | Teams defend and patch their own vulnerable services while writing exploits to capture flags from opponents in real time.                  |
| 🔀 **Mixed (Hybrid)**             | Combines Jeopardy-style tasks with live Attack-Defense, network pivoting, or multi-stage scenario phases.                                  |
| 👑 **King of the Hill (KotH)**    | Competitive live-box battles where players race to compromise a target machine, claim ownership, and harden it against rivals.             |
| 🥾 **Boot2Root (Pentest Labs)**   | Full-machine exploitation from initial reconnaissance and foothold to lateral movement and privilege escalation (`user.txt` / `root.txt`). |
| 🛡️ **Blue Team / DFIR**           | Defensive and incident response exercises focused on threat hunting, log/SIEM analysis, memory/disk forensics, and containment.            |
| 🔌 **Hardware & IoT CTFs**        | Physical and embedded security challenges involving firmware reversing, UART/JTAG/SPI interfaces, and RF/SDR signals.                      |
| 🔴🔵 **Red vs. Blue (Live Fire)** | Realistic adversarial simulations pairing offensive intrusion operations against active defensive monitoring and mitigation.               |

</details>

<details>
<summary><b>🌐 Click to explore platforms & training arenas</b></summary>
<br/>

<div align="center">

[![CTFtime](https://img.shields.io/badge/CTFtime-Events_%26_Rankings-E60000?style=for-the-badge&logo=target&logoColor=white)](https://ctftime.org/)
[![Hack The Box](https://img.shields.io/badge/Hack_The_Box-Machines_%26_CTFs-9FEF00?style=for-the-badge&logo=hackthebox&logoColor=black)](https://www.hackthebox.com/)
[![TryHackMe](https://img.shields.io/badge/TryHackMe-Rooms_%26_KotH-212C42?style=for-the-badge&logo=tryhackme&logoColor=white)](https://tryhackme.com/)
[![picoCTF](https://img.shields.io/badge/picoCTF-Practice_Gym-0055A4?style=for-the-badge)](https://picoctf.org/)
[![CyberDefenders](https://img.shields.io/badge/CyberDefenders-Blue_Team_%26_DFIR-0F172A?style=for-the-badge)](https://cyberdefenders.org/)
[![Root-Me](https://img.shields.io/badge/Root--Me-Challenges-111111?style=for-the-badge)](https://www.root-me.org/)
[![OverTheWire](https://img.shields.io/badge/OverTheWire-Wargames-4B5563?style=for-the-badge)](https://overthewire.org/)
[![pwn.college](https://img.shields.io/badge/pwn.college-Binary_Exploitation-8B5CF6?style=for-the-badge)](https://pwn.college/)
[![PortSwigger](https://img.shields.io/badge/PortSwigger-Web_Security_Academy-FF6633?style=for-the-badge&logo=burpsuite&logoColor=white)](https://portswigger.net/web-security)

</div>

- **Competitive & Live Events:** CTFtime, Hack The Box CTFs, University & Community CTFs
- **Boot2Root & KotH Labs:** Hack The Box, TryHackMe, VulnHub, Proving Grounds
- **Blue Team & DFIR:** CyberDefenders, LetsDefend, Blue Team Labs Online (BTLO)
- **Skill-Specific Practice:** PortSwigger Web Security Academy, pwn.college, picoCTF, Root-Me, OverTheWire, CryptoHack

</details>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

<a id="toolkit"></a>

#### `~$ ls -la ~/tools/`

### 🧰 Toolkit

<details>
<summary><b>⚙️ Click to view tools used across writeups</b></summary>
<br/>

```bash
┌──[taqi@ctf]─[~/tools]
└─$ tree -L 1

├── web        # Burp Suite · ffuf · sqlmap · curl · Browser DevTools
├── pwn-rev    # GDB (pwndbg) · pwntools · Ghidra · radare2 · checksec · objdump
├── forensics  # Wireshark · Volatility · binwalk · exiftool · foremost · strings
├── crypto     # Python3 · pycryptodome · SageMath · z3 · CyberChef
└── scripting  # Python · Bash · Go
```

</details>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

<a id="template"></a>

#### `~$ cat template.md`

### 📝 Standard Writeup Format

<details>
<summary><b>📋 Click to expand challenge writeup template</b></summary>
<br/>

````markdown
# <Challenge Name>

- **Event:** <CTF Name>
- **Category:** <Web / Pwn / Rev / Crypto / Forensics / OSINT / Misc>
- **Difficulty:** <Easy / Medium / Hard>
- **Points / Solves:** <Optional>

## 1. Challenge Overview

Brief description, given files/endpoints, and objective.

## 2. Reconnaissance & Enumeration

Initial inspection, behavior analysis, source/binary review, and key findings.

## 3. Vulnerability & Solution

Root cause explanation and step-by-step exploitation path.

```python
# solve.py
```

## 4. Flag & Takeaways

- **Flag:** `flag{...}`
- **Key Takeaway:** Core concept or mitigation learned from this challenge.
````

</details>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

```bash
┌──[taqi@ctf]─[~]
└─$ echo "Hack · Learn · Document · Repeat"
```

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-ShahJabir-181717?style=for-the-badge&logo=github)](https://github.com/ShahJabir)
[![Top](https://img.shields.io/badge/Back_to_Top-↑-00FF41?style=for-the-badge)](#top)

</div>
