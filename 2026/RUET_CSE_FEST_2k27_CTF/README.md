<!-- Header -->

<a id="top"></a>

<div align="center">

<pre>
██████╗ ██╗   ██╗███████╗████████╗     ██████╗████████╗███████╗    ██████╗ ██╗  ██╗██████╗ ███████╗
██╔══██╗██║   ██║██╔════╝╚══██╔══╝    ██╔════╝╚══██╔══╝██╔════╝    ╚════██╗██║ ██╔╝╚════██╗╚════██║
██████╔╝██║   ██║█████╗     ██║       ██║        ██║   █████╗       █████╔╝█████╔╝  █████╔╝    ██╔╝
██╔══██╗██║   ██║██╔══╝     ██║       ██║        ██║   ██╔══╝      ██╔═══╝ ██╔═██╗ ██╔═══╝    ██╔╝ 
██║  ██║╚██████╔╝███████╗   ██║       ╚██████╗   ██║   ██║         ███████╗██║  ██╗███████╗   ██║  
╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝        ╚═════╝   ╚═╝   ╚══════╝    ╚══════╝╚═╝  ╚═╝╚══════╝   ╚═╝  
</pre>

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1000&color=00FF41&center=true&vCenter=true&width=620&lines=RUET+CSE+FEST+2K27+CTF+%E2%80%94+Online+Preliminary;Team%3A+HUNTER+OF+VU;Jeopardy+Style+%E2%80%A2+Dynamic+Scoring;Flag+Format%3A+RUETCTF%7B...%7D)](https://git.io/typing-svg)

<br/>

<!-- Event Badges -->

![Event](https://img.shields.io/badge/Event-RUET_CSE_FEST_2K27-00FF41?style=for-the-badge&logoColor=black)
![Round](https://img.shields.io/badge/Round-Online_Preliminary-89B4FA?style=for-the-badge&labelColor=1E1E2E)
![Format](https://img.shields.io/badge/Format-Jeopardy-A6E3A1?style=for-the-badge&labelColor=1E1E2E)
![Date](https://img.shields.io/badge/Date-8_Dec_2026-F9E2AF?style=for-the-badge&labelColor=1E1E2E)
![Flag](https://img.shields.io/badge/Flag-RUETCTF%7B%7D-CBA6F7?style=for-the-badge&labelColor=1E1E2E)

<br/>

<!-- Interactive Quick-Jump Navigation -->

[🏠 Main Repo](../../README.md) •
[📖 Overview](#overview) •
[🎯 Categories](#categories) •
[📝 Writeups Index](#writeups) •
[📁 Structure](#structure)

</div>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

<a id="overview"></a>

#### `~$ cat event_info.yaml`

### 📖 Event Overview

> **RUET CSE Fest 2K27 Capture The Flag (CTF) — Online Preliminary Round**
> Organized by the **Department of Computer Science & Engineering, RUET** in association with **RUET Cyber Security Club (RCSC)**.

```yaml
competition: RUET CSE FEST 2K27 CTF
stage: Online Preliminary Round
date: 8 December 2026
format: Jeopardy-style (Dynamic Decay Scoring)
team: HUNTER OF VU
flag_format: RUETCTF{...}
challenges: 85 challenges across 9 categories
status: Completed
rulebook: ./docs/RUET_CSE_Fest_2k27_CTF_Rulebook.md
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

<a id="categories"></a>

#### `~$ ls -la ./categories/`

### 🎯 Platform Categories

<details open>
<summary><b>🧩 Challenge Distribution on the Preliminary Platform (85 Total)</b></summary>
<br/>

| Category         | Challenges | Scope                                                              |
| :--------------- | :--------: | :----------------------------------------------------------------- |
| 🌐 **Web**       |     7      | Web exploitation, authentication, injection, and server-side flaws |
| 💥 **Pwn**       |     8      | Binary exploitation, memory corruption, and low-level pwn          |
| 🔍 **Reverse**   |     18     | Binary reversing, malware analysis, and logic reconstruction       |
| 🔐 **Crypto**    |     14     | Classical & modern cryptography, mathematical attacks              |
| 🕵️ **Forensics** |     14     | Network traffic, disk/file carving, memory, and DFIR               |
| 🛰️ **OSINT**     |     7      | Open-source intelligence, geolocation, and digital footprinting    |
| 🧩 **Misc**      |     12     | Scripting, encoding, logic puzzles, and unconventional tasks       |
| 🔌 **Hardware**  |     4      | Hardware/logic analysis and embedded challenges                    |
| 📱 **Mobile**    |     1      | Mobile application analysis                                        |

</details>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

<a id="writeups"></a>

#### `~$ cat writeups_index.md`

### 📝 Writeups Index

> Walkthroughs, exploit scripts, and analysis notes from the Online Preliminary Round.

<details open>
<summary><b>🗂️ Challenge Writeups by Category (Click to toggle)</b></summary>
<br/>

| Category         | Challenge     | Status | Writeup        |
| :--------------- | :------------ | :----: | :------------- |
| 🌐 **Web**       | _In Progress_ |   📝   | `./web/`       |
| 💻 **Pwn**       | _In Progress_ |   📝   | `./pwn`        |
| 🔍 **Reverse**   | _In Progress_ |   📝   | `./reverse/`   |
| 🔐 **Crypto**    | Obsidian Pentad | ✅ Solved | [Walkthrough](./crypto/obsidian-pentad/README.md) |
| 🕵️ **Forensics** | Forensic 00 – Forensic 10 (11 Challenges) | ✅ Solved | [Walkthroughs](./forensics/README.md) |
| 🔌 **Hardware**  | _In Progress_ |   📝   | `./hardware/`  |
| 🛰️ **OSINT**     | _In Progress_ |   📝   | `./OSINT/`     |
| 🧩 **Misc**      | Pindrop Silence | ✅ Solved | [Walkthrough](./misc/pindrop-silence/README.md) |
| 📱 **Mobile**    | _In Progress_ |   📝   | `./mobile/`    |

<!--
Template row when adding a writeup:
| 🌐 **Web** | Challenge Name | ✅ Solved | [Walkthrough](./web/challenge-name/README.md) |
-->

</details>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

<a id="structure"></a>

#### `~$ tree -L 2 ./`

### 📁 Directory Structure

<details>
<summary><b>📂 Click to inspect folder layout</b></summary>
<br/>

```text
RUET_CSE_FEST_2k27_CTF/
├── docs/
│   └── RUET_CSE_Fest_2k27_CTF_Rulebook.md
├── web/
├── pwn/            # (as writeups are added)
├── reverse/        # (as writeups are added)
├── crypto/
│   └── obsidian-pentad/
│       └── README.md
├── forensics/
│   ├── images/         (image 7.png .. image 48.png, 42 images)
│   └── README.md
├── OSINT/          # (as writeups are added)
├── misc/
│   └── pindrop-silence/
│       ├── challenge.jpg
│       └── README.md
├── hardware/       # (as writeups are added)
├── Mobile/         # (as writeups are added)
└── README.md
```

</details>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">

```bash
┌──[taqi@ctf]─[~/2026/RUET_CSE_FEST_2k27_CTF]
└─$ echo "RUETCTF{...}"
```

<div align="center">

[![Main Repo](https://img.shields.io/badge/Back_to_Main_Repo-CTF_Writeups-181717?style=for-the-badge&logo=github)](../../README.md)
[![Top](https://img.shields.io/badge/Back_to_Top-↑-00FF41?style=for-the-badge)](#top)

</div>
