# Forensics — RUET CSE FEST 2K27 CTF (Online Preli)

> **Source / Credit:** Copied from [InferiorAK/Writeups-Walkthroughs](https://github.com/InferiorAK/Writeups-Walkthroughs/tree/main/RUET%20CSE%20Fest%20CTF%202K27%20(Official)%20-%20Preli).

## Challenges
- [Forensic 00: First Footprint](#forensic-00-first-footprint)
- [Forensic 01: The Altered Account](#forensic-01-the-altered-account)
- [Forensic 02: The Forgotten Answers](#forensic-02-the-forgotten-answers)
- [Forensic 03: E-mail Bombing](#forensic-03-e-mail-bombing)
- [Forensic 04: First Infiltration](#forensic-04-first-infiltration)
- [Forensic 05: Attacker Info](#forensic-05-attacker-info)
- [Forensic 06: Persistence](#forensic-06-persistence)
- [Forensic 07: Unknown Download](#forensic-07-unknown-download)
- [Forensic 08: Zipzap](#forensic-08-zipzap)
- [Forensic 09: Chotto Shonamoni](#forensic-09-chotto-shonamoni)
- [Forensic 10: Another Password](#forensic-10-another-password)

---
## Forensics

![image.png](images/image%207.png)

Here are all Writeups on Windows Forensics Series. I am showing it with VirtualBox Directly. But in your case, it is suggested to do it in Autopsy or FTK Imager.

### Forensic 00: First Footprint

> **Scenario**
Every investigation begins with a small clue. A workstation has been recovered for forensic examination, and a collection of digital artefacts has been provided.
Before proceeding with the deeper investigation, your first task is to put password associated with the user account `tommy`.

**Link to Download the Evidence:** [https://huggingface.co/datasets/Deltared/RUET-CTF-Windows/blob/main/RUET-CTF-Windows.7z](https://huggingface.co/datasets/Deltared/RUET-CTF-Windows/blob/main/RUET-CTF-Windows.7z)
***NOTE: All files are same for Forensic 0 to 10*

Archive Password:** `A1_V5_Hum4n_Cl4ud3_1s_4_bl3551ng_bu7_n0t_th3_l3g3nd3ry_4c4d3my_5tud3nt`
**File Hash:**
SHA256: 8f810197c6503aea85b6c3aeceb5eb52238f82553c36795d4530dc8a104452c9

Initital User: tommy
Initital Pass: tommyverciti

**Flag Format:** `RUETCTF{archive_password}`
**Author:** AVENGERS
> 

- Flag:
    
    ```yaml
    RUETCTF{A1_V5_Hum4n_Cl4ud3_1s_4_bl3551ng_bu7_n0t_th3_l3g3nd3ry_4c4d3my_5tud3nt}
    ```
    

---

### Forensic 01: The Altered Account

> During a routine forensic investigation, a workstation was recovered containing evidence of unauthorised account activity. Initial examination revealed that the password associated with an existing local user account had been changed.

Your task is to examine the available forensic artefacts, identify the account involved and recover its current password from the evidence.

Can you uncover what happened and retrieve the credentials?

**Flag Format:** `RUETCTF{username_password}`
**Author:** AVENGERS
> 

#### 1. Interesting Executable

- An interesting executable was found under:
    
    ```powershell
    C:\Users\tommy\Documents\Exec
    ```
    
    ![image.png](images/image%208.png)
    
- Executing and Seeing the config:
    
    ![image.png](images/image%209.png)
    
- The exe was a .NET binary and seems like there was something missing like **CredStore**.
- So, let’s take it to the Host machine and decompile:
    
    ```powershell
    ilspycmd Exec.exe
    ```
    
    ![image.png](images/image%2010.png)
    
    ![image.png](images/image%2011.png)
    
    ![image.png](images/image%2012.png)
    
- So, this binary is meant for run as another user and the default is set to **r.hasan**.
- Also, this is using a dll file named **CredStore.dll** which was meant to be in the current directory which is not.
- The dll was found in Recycle Bin of user Tommy.
    
    ![image.png](images/image%2013.png)
    
- After restoring it, the executable worked:
    
    ```powershell
    Exec.exe "whoami"
    ```
    
    ![image.png](images/image%2014.png)
    
- That means, the CredStore.dll has the password of user **r.hasan** that we need
- Before that let’s see user privilege for tommy and r.hasan first:
    
    ```powershell
    net user
    net user tommy
    net user r.hasan
    ```
    
    ![image.png](images/image%2015.png)
    
    ![image.png](images/image%2016.png)
    
- As we can see, tommy is a normal user. But r.hasan is an admin user
- Now let’s decompile the dll:
    
    ```bash
    ilspycmd CredStore.dll
    ```
    
- Decompiling it we found a password encrypted in it:
    
    ![image.png](images/image%2017.png)
    
- Let’s decrypt the password:
    
    ```bash
    import base64
    
    enc_pass = "7Pj36u792c3F29DW5ODRw9Y="
    enc_pass = base64.b64decode(enc_pass)
    
    key = "armando"
    key2 = 0xDF
    
    password = ''
    
    for i, c in enumerate(enc_pass):
        password += chr(c ^ ord(key[i % len(key)]) ^ key2)
    
    print(password)
    ```
    
- Final Password of r.hasan is:
    
    ```bash
    RUET_Fishing_Pond
    ```
    

#### 2. Even Log Analysis

- Now let’s log into r.hasan
    
    ![image.png](images/image%2018.png)
    
- Then investigate which user’s password were changed from Event Log.
- Press `Win + R`
- Type `eventvwr.msc`
    
    ![image.png](images/image%2019.png)
    
- Then look into **Security** Logs
    
    ![image.png](images/image%2020.png)
    
- Then we need to filter by Event ID **4723, 4724, 4738**
    
    ![image.png](images/image%2021.png)
    
    | Event ID | Description |
    | --- | --- |
    | **4723** | An attempt was made to change an account's password. |
    | **4724** | An attempt was made to reset an account's password. |
    | **4738** | A user account was changed. |
- These Events were found related to those:
    
    ![image.png](images/image%2022.png)
    
- Analyzing those, it is confirmed that r.hasan’s password was changed:
    
    ![image.png](images/image%2023.png)
    

- Final Flag:
    
    ```bash
    RUETCTF{r.hasan_RUET_Fishing_Pond}
    ```
    

> *NOTE: The Intended user was **r.hasan** actually, which is the Local User Account with Administrator Privileges. svc-backup was not a real user and tommy was just an initial normal user. So, the ans is meant to be **r.hasan***
> 

---

### Forensic 02: The Forgotten Answers

> During the forensic examination of a recovered workstation, investigators discovered that one of the users had security questions configured for password recovery.

The answers may reveal more about the account owner and could provide valuable clues during the investigation.

Your task is to examine the available forensic artefacts and recover all three security question answers associated with the account.

**Flag Format:** `RUETCTF{username_ans1_ans2_ans3}`
**Author:** AVENGERS
> 

#### 1. Registry Hive

- First we will need **SAM** registry Hive:
    
    ![image.png](images/image%2024.png)
    
- Then using [SecurityQuestionsView](https://www.nirsoft.net/utils/security_questions_view.html) we can dump the answers
- For that we can dump the SAM first and then use it, or just directly use the Tool.
- If want want to save the SAM then, we can run this command in cmd as Administrator:
    
    ```powershell
    reg save HKLM\SAM C:\Users\r.hasan\Desktop\SAM
    ```
    
    ![image.png](images/image%2025.png)
    

#### 2. Security Questions Answers

- Then we can use that in **SecurityQuestionsView** tool:
    
    ![image.png](images/image%2026.png)
    
- Answer 1: **rcf**
- Answer 2: **Melbourne**
- Answer 3: **shuzi**
- Final Flag:
    
    ```powershell
    RUETCTF{r.hasan_rcf_Melbourne_shuzi}
    ```
    

---

### Forensic 03: E-mail Bombing

> A user reported receiving an unusually large number of emails within a short period. The incident raised suspicions of an email bombing attack intended to overwhelm and harass the recipient.

Can you investigate?

**Flag Format:** `RUETCTF{something_secret}`
**Author:** AVENGERS
> 

- The emails are all found under:
    
    ```yaml
    C:\Users\r.hasan\AppData\Roaming\mailhog\DownloadedEmails
    ```
    
- The sensitive info was in:
    
    ```yaml
    C:\Users\r.hasan\AppData\Roaming\mailhog\DownloadedEmails\0037.eml
    ```
    
- The message was base64 encoded:
    
    ```yaml
    UlVFVENURntNYTFsX1MzY3IzdHNfNHIzX24wdF9zMF9zM2N1cjN9
    ```
    
- Decoding it revealed the flag.
- Final Flag:
    
    ```yaml
    RUETCTF{Ma1l_S3cr3ts_4r3_n0t_s0_s3cur3}
    ```
    

---

### Forensic 04: First Infiltration

> A security incident was reported after an attacker gained unauthorised access to the workstation.

Your task is to identify the compromised user account and trace the file responsible for granting the attacker initial access to the system.

**Flag Format:** `RUETCTF{username_full\path\to\filename.ext}`
**Author:** AVENGERS
> 

- There are total 200 **docm** including under:
    
    ```yaml
    C:\Users\r.hasan\Documents
    ```
    
- Docm files are basically **macro-enabled** word documents
- All docm contain decoy macros except and many contain decoy flags
- But only one docm was the original one containing malicious macro
- The user **r.hasan** downloaded a malicious **rulebook.docm**
- We can use olevba to see the macro:
    
    ```yaml
    olevba rulebook.docm
    ```
    
    ![image.png](images/image%2027.png)
    
    ![image.png](images/image%2028.png)
    
- So, the compromised user was **r.hasan**
- Final Flag:
    
    ```vbnet
    RUETCTF{r.hasan_C:\Users\r.hasan\Documents\rulebook.docm}
    ```
    

---

### Forensic 05: Attacker Info

> After executing the file, Windows Security was triggered, indicating potentially malicious activity on the workstation.

Your task is to identify the attacker's IP address and port.

**Flag Format:** `RUETCTF{IP_PORT}`
**Author:** AVENGERS
> 

- There was a **Audit.pcapng** of the network traffic during the attack under r.hasan’s Documents.
- The traffic contains attacker IP and Port. It also has the staged payload that was downloaded when the rulebook was opended
- We can also get the IP and Port from the **rulebook.docm**
- You can just decode the macro with AI to get attackers IP and Port.
- Attacker’s IP: `10.29.33.81`
- Attacker’s Port: `4444`
- Final Flag:
    
    ```vbnet
    RUETCTF{10.29.33.81_4444}
    ```
    

---

### Forensic 06: Persistence

> After gaining initial access to the workstation, the attacker appears to have established a persistence mechanism to maintain access to the compromised system.

Your task is to examine the forensic artefacts, identify the file used to maintain persistence and determine the IP and PORT used by the attacker's persistent access.

**Flag Format:** `RUETCTF{full\path\to\filename.ext_IP_PORT}`
**Author:** AVENGERS
> 

- In this kind of things, first check the **Registry** → then **Task Scheduler**
- Checking Registry, found an unusual value:
    
    ```yaml
    HKCU\Software\Microsoft\Windows\CurrentVersion\Run
    
    Value: rulebook
    File Path: C:\Users\r.hasan\AppData\LocalLow\Microsoft\Windows Securtiy\WindowsUpdate.exe
    ```
    
- Analysing the **WindowsUpdate.exe** In **VirusTotal**, it was found malicious
- So, full file path of the persisted malware is:
    
    ```vbnet
    C:\Users\r.hasan\AppData\LocalLow\Microsoft\Windows Securtiy\WindowsUpdate.exe
    ```
    
- Further seeing, the IP `10.29.33.81` and port `5555` was found that was used by the attacker
- It can also be found by **Reversing** the exe
- Final Flag:
    
    ```vbnet
    RUETCTF{C:\Users\r.hasan\AppData\LocalLow\Microsoft\Windows_Securtiy\WindowsUpdate.exe_10.29.33.81_5555}
    
    Or,
    
    RUETCTF{C:\Users\r.hasan\AppData\LocalLow\Microsoft\Windows Securtiy\WindowsUpdate.exe_10.29.33.81_5555}
    ```
    

---

### Forensic 07: Unknown Download

> During the investigation, evidence of a file download from a suspicious URL was discovered on the compromised workstation.

Your task is to examine the available forensic artefacts, trace the download source and identify the downloaded file along with its original URL and full file path on the system.

**Flag Format:** `RUETCTF{url_full\file\path\filename.ext}`
> 

- See Microsoft Edge History of **r.hasan**
- The link is: **http(s)://anonfile.co/9IRV4i0Uvta1VQV**
    
    ![image.png](images/image%2029.png)
    
- Full file path: **C:\Users\r.hasan\Downloads\finale-vault.zipfinale-vault.zip**
- Final Flag:
    
    ```vbnet
    RUETCTF{http://anonfile.co/9IRV4i0Uvta1VQV_C:\Users\r.hasan\Downloads\finale-vault.zip}
    
    Or,
    
    RUETCTF{https://anonfile.co/9IRV4i0Uvta1VQV_C:\Users\r.hasan\Downloads\finale-vault.zip}
    ```
    

---

### Forensic 08: Zipzap

> Your task is to examine the suspicious downloaded file, investigate its contents and uncover the hidden secret.

**Flag Format:** `RUETCTF{...}`
**Author:** AVENGERS
> 

#### 1. Suspicious Script

- A Zip was downloaded from [https://anonfile.co/9IRV4i0Uvta1VQV](https://anonfile.co/9IRV4i0Uvta1VQV)
- It was an encrypted zip containing 600 images
- Also there was a PowerShell script named **audio_enhancer.ps1** was found under:
    
    ```vbnet
    C:\Users\svc-backup\Favourites
    ```
    
- Both audios were split into multiple parts (each in two) using the **audio_enhancer.ps1**
    
    ```powershell
    $Audio1Path = ".\audio1.wav"         
    $Audio2Path = ".\audio2.wav"           
    $FunnyImage = "funny.png"              
    
    function Get-Sub {
        param([byte[]]$Src, [int]$Start, [int]$Len)
        $o = [byte[]]::new($Len)
        [Array]::Copy($Src, $Start, $o, 0, $Len)
        return ,$o
    }
    
    function Build-Wav {
        param([byte[]]$Pre, [int]$DataOffset, [byte[]]$Part)
        $hdr = [byte[]]::new($Pre.Length)
        [Array]::Copy($Pre, $hdr, $Pre.Length)
    
        $dsz = [BitConverter]::GetBytes([uint32]$Part.Length)
        [Array]::Copy($dsz, 0, $hdr, $DataOffset - 4, 4)
        
        $riff = [BitConverter]::GetBytes([uint32]($hdr.Length + $Part.Length - 8))
        [Array]::Copy($riff, 0, $hdr, 4, 4)
        $out = [byte[]]::new($hdr.Length + $Part.Length)
        [Array]::Copy($hdr, 0, $out, 0, $hdr.Length)
        [Array]::Copy($Part, 0, $out, $hdr.Length, $Part.Length)
        return ,$out
    }
    
    function Split-WavInHalf {
        
        param([string]$Path)
        if (-not (Test-Path -LiteralPath $Path)) { throw "Not found: $Path" }
        $b = [System.IO.File]::ReadAllBytes($Path)
        if ($b.Length -lt 44 -or
            [System.Text.Encoding]::ASCII.GetString($b, 0, 4) -ne 'RIFF' -or
            [System.Text.Encoding]::ASCII.GetString($b, 8, 4) -ne 'WAVE') {
            throw "$Path is not a valid RIFF/WAVE file."
        }
        
        $pos = 12; $blockAlign = 2; $dataOffset = -1; $dataSize = 0
        while ($pos + 8 -le $b.Length) {
            $id   = [System.Text.Encoding]::ASCII.GetString($b, $pos, 4)
            $size = [BitConverter]::ToUInt32($b, $pos + 4)
            $payload = $pos + 8
            if ($id -eq 'fmt ') { $blockAlign = [BitConverter]::ToUInt16($b, $payload + 12) }
            if ($id -eq 'data') { $dataOffset = $payload; $dataSize = [int]$size; break }
            $pos = $payload + [int]$size + ([int]$size % 2)   # chunks are even-padded
        }
        if ($dataOffset -lt 0)  { throw "No 'data' chunk in $Path." }
        if ($blockAlign -lt 1)  { $blockAlign = 2 }
        if ($dataOffset + $dataSize -gt $b.Length) { $dataSize = $b.Length - $dataOffset }
    
        
        $half = [int]([math]::Floor($dataSize / 2 / $blockAlign) * $blockAlign)
    
        $pre = Get-Sub $b 0 $dataOffset
        $d1  = Get-Sub $b $dataOffset $half
        $d2  = Get-Sub $b ($dataOffset + $half) ($dataSize - $half)
    
        return [pscustomobject]@{
            First  = (Build-Wav $pre $dataOffset $d1)
            Second = (Build-Wav $pre $dataOffset $d2)
        }
    }
    
    $ErrorActionPreference = 'Stop'
    
    Write-Host ""
    Write-Host "=== Forensic challenge builder ===" -ForegroundColor Cyan
    Write-Host "Lesson: a file's TYPE is set by its header/magic bytes, not its extension." -ForegroundColor DarkGray
    Write-Host ""
    
    Write-Host "[*] Splitting $Audio1Path ..."
    $a = Split-WavInHalf -Path $Audio1Path
    Write-Host "[*] Splitting $Audio2Path ..."
    $c = Split-WavInHalf -Path $Audio2Path
    
    $morning = $a.First
    $rainy   = $a.Second
    $why     = $c.First
    $funny   = $c.Second
    
    $pMorning = Join-Path "C:\Users\r.hasan\Documents" "morning.wav"
    $pRainy   = Join-Path "C:\Users\r.hasan\AppData\Local\Temp" "rainy_day.wav"
    $pWhy     = Join-Path "C:\Users\r.hasan\Desktop" "why_always_me.wav"
    $pFunny   = Join-Path "C:\Users\r.hasan\Pictures" $FunnyImage
    
    [System.IO.File]::WriteAllBytes($pMorning, $morning)
    [System.IO.File]::WriteAllBytes($pRainy,   $rainy)
    [System.IO.File]::WriteAllBytes($pWhy,     $why)
    
    $png = 0x89,0x50,0x4E,0x47, 0x0D,0x0A,0x1A,0x0A
    $funny[0]  = $png[0]; $funny[1]  = $png[1]; $funny[2]  = $png[2]; $funny[3]  = $png[3]
    $funny[8]  = $png[4]; $funny[9]  = $png[5]; $funny[10] = $png[6]; $funny[11] = $png[7]
    [System.IO.File]::WriteAllBytes($pFunny, $funny)
    
    Remove-Item -LiteralPath $Audio1Path -Force -ErrorAction SilentlyContinue
    Remove-Item -LiteralPath $Audio2Path -Force -ErrorAction SilentlyContinue
    
    Write-Host ""
    Write-Host "[+] Done."
    Write-Host ""
    ```
    
- The script performs these actions:
    - Reads two original WAV files.
    - Splits each audio file into two fragments.
    - Reconstructs the fragments as separate files.
    - Saves three fragments as WAV files in different directories.
    - Modifies the fourth fragment's magic bytes to resemble a PNG file.
    - Saves it as `funny.png`.
    - Deletes the original WAV files.
    
    ![image.png](images/image%2030.png)
    
- The Chunks Paths are specified in C:\Users\svc-backup\Favourites\audio_enhancer.ps1:
    
    ```python
    C:\Users\r.hasan\Documents\morning.wav
    C:\Users\r.hasan\AppData\Local\Temp\rainy_day.wav"
    C:\Users\r.hasan\Desktop\why_always_me.wav"
    C:\Users\r.hasan\Pictures\funny.png
    ```
    

#### 2. Password Crafting

- The funny.png was a wav file with forged fake PNG header.
- Merging and Fixing those Audios there were found:
    - Morse Audio
    - SSTV Audio
- Part 1: **Z1PZ4PH4RD_**
- Part 2: **T4pT4pGu4rd**
- Combining those:
    
    ```bash
    Z1PZ4PH4RD_T4pT4pGu4rd
    ```
    
- Then gave a try if the Zip can be decrypted and it worked.
- So, The ZIP file's password was formed by combining the words from the audios.
- Then in the finale-vault only one image (**420.jpg**) had unique timestamp (Modified Date and Time) referring something special:
    
    ![image.png](images/image%2031.png)
    
- In that image the flag was hidden.
- Tried stegseek for extracting the sego image if it really was:
    
    ```bash
    stegseek -sf 420.jpg
    ```
    
- Password Found: **crabwalk**
- Also, stegseek extracted the **flag.txt** as **420.jpg.out**
    
    ![image.png](images/image%2032.png)
    
- Final Flag:
    
    ```powershell
    RUETCTF{y0u_h4v3_4_5h4rp_3y3}
    ```
    

---

### Forensic 09: Chotto Shonamoni

> Something important has gone missing. The user believes the secret file is still somewhere on the workstation, but despite searching, they have been unable to locate it.

Your task is to investigate the forensic evidence, locate the missing file and recover the secret stored within it.

**Flag Format:** `RUETCTF{...}`
**Author:** AVENGERS
> 

- A hidden secret was found in svc-backup:
    
    ```python
    C:\Users\svc-backup\Documents\s3cr3t.txt
    ```
    
- The secret was kept hidden.
- Seeing the s3cr3t.txt normally it would seem to be a decoy or containing nothing, but here is the trap.
    
    ![image.png](images/image%2033.png)
    
- Using Stegsnow with blank password revealed the secret message:
    
    ```python
    stegsnow -C -p '' s3cr3t.txt
    ```
    
    ![image.png](images/image%2034.png)
    
- Final Flag:
    
    ```bash
    RUETCTF{Sh1tk44l_3r_ch0t0_fl4g}
    ```
    

---

### Forensic 10: Another Password

> Dr. Doom's Windows login credentials appear to have been compromised. However, the actual password is nowhere to be found.

During the investigation, several suspicious clues were discovered scattered across his directories. These remnants may reveal how the password was exposed.

Can you piece together the evidence and uncover the exposed password?

**Flag Format:** `RUETCTF{password}`
**Author:** AVENGERS
> 

#### 1. Suspicious Folder

- Looking after Dr. Doom there was found a **Blank Named** and **Hidden** folder under:
    
    ```bash
    C:\Users\doom\
    ```
    
    ![image.png](images/image%2035.png)
    
- Then I found many Chinese like named folders in it:
    
    ![image.png](images/image%2036.png)
    
- There are actually a well known cipher named **ROT8000**
- Decoding some of those we get:
    
    ![image.png](images/image%2037.png)
    
    ```bash
    簹粁簻籫簹簹簹簺簺簺簺簺
    0x2b00011111
    0x2b 00011111
    43   31
    +    31
    
    簹粁籀簹簹簹簹簺簺簺簹簺
    0x7000011101
    0x70 00011101
    p    29
    
    ...
    
    Char Seq
    ```
    
- Doing this, we get a pattern of Character and Sequence Combinations.
- I exported those in my Host Machine and then ran this script to decode:
    
    ```bash
    import os
    import re
    
    def rot8000(text):
        boundaries = {
            33: True, 127: False, 161: True, 5760: False,
            5761: True, 8192: False, 8203: True, 8232: False,
            8234: True, 8239: False, 8240: True, 8287: False,
            8288: True, 12288: False, 12289: True,
            55296: False, 57344: True
        }
    
        valid = []
        curr_valid = False
        for i in range(0x10000):
            if i in boundaries:
                curr_valid = boundaries[i]
            if curr_valid:
                valid.append(i)
    
        half = len(valid) // 2
        lookup = {
            valid[i]: valid[(i + half) % len(valid)]
            for i in range(len(valid))
        }
    
        return "".join(
            chr(lookup[ord(c)]) if ord(c) in lookup else c
            for c in text
        )
    
    def decode_folders(path="Leftovers"):
        decoded = []
        for folder in os.listdir(path):
            folder_path = os.path.join(path, folder)
            if not os.path.isdir(folder_path):
                continue
    
            name = rot8000(folder)
            match = re.fullmatch(r"0x([0-9a-fA-F]+)([01]{8})", name)
            if not match:
                print(f"Invalid folder name: {folder!r}")
                continue
    
            char_code = int(match.group(1), 16)
            index = int(match.group(2), 2)
            decoded.append((index, chr(char_code)))
        decoded.sort(key=lambda x: x[0])
        word = "".join(char for _, char in decoded)
        print("Decoded word:", word)
    
    decode_folders()
    ```
    
- Executing the script on folder Leftovers got a hidden message:
    
    ![image.png](images/image%2038.png)
    
    ```yaml
    Decoded word: cryptpadZyO8vpZE8tYWruFA1ENXLpM+SijdYGm0YJv27-dRYus
    ```
    
- This seems like a cryptpad link. Let’s craft the actual link:
    
    ```yaml
    Main Link Suffix part: ZyO8vpZE8tYWruFA1ENXLpM+SijdYGm0YJv27-dRYus
    ```
    
    ![image.png](images/image%2039.png)
    
    ```yaml
    https://cryptpad.fr/pad/#/2/pad/view/ZyO8vpZE8tYWruFA1ENXLpM+SijdYGm0YJv27-dRYus
    ```
    
- Bingo! Found an onion Link:
    
    ```yaml
    http://35mq5fzvjxxjheaa6avanazclfqlk3zpt7mcjo4dxetwfcyvbgcjiuyd.onion
    ```
    
    ![image.png](images/image%2040.png)
    

#### 2. DarkWeb Leak

- Visiting the link, found a Forum in DarkWeb:
    
    ![image.png](images/image%2041.png)
    
- There is a clue on the Login Secret.
- Following that, it was found that **Allsafe Cybersecurity’s CEO is from Mr. Robot series**.
    
    ![image.png](images/image%2042.png)
    
- Then Found a YouTube Video. YouTube Link: [Elliot Hacks His Boss' Phone | Mr. Robot](https://www.youtube.com/watch?v=up74xBlpe7U)
    
    ![image.png](images/image%2043.png)
    
    ![image.png](images/image%2044.png)
    
- Passcode: **2494371**
- The passcode is the secret to log into the forum.
    
    ![image.png](images/image%2045.png)
    
- There was an thread containing a wordlist is in …**/thread/18**
    
    ```yaml
    http://35mq5fzvjxxjheaa6avanazclfqlk3zpt7mcjo4dxetwfcyvbgcjiuyd.onion/thread/18
    ```
    
    ![image.png](images/image%2046.png)
    
- Comment to see the link.
- Wordlist archive link embedded in the thread appeared after commenting:
    
    ![image.png](images/image%2047.png)
    
    ```yaml
    https://pixeldrain.com/u/YNughUq6
    ```
    
- Then downloaded the **wordlist.7z** and extracted it.
- Then Dumping the secrets from SYSTEM, SAM and SECURITY hives:
    
    ```bash
    impacket-secretsdump -system SYSTEM -sam SAM -security SECURITY LOCAL
    ```
    
    ```bash
    Administrator:500:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0:::
    Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0:::
    DefaultAccount:503:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0:::
    WDAGUtilityAccount:504:aad3b435b51404eeaad3b435b51404ee:acf68e0f1a8f8f3a4cddbe59963f8be1:::
    r.hasan:1001:aad3b435b51404eeaad3b435b51404ee:7d413a18c9e640c28a3dbd28b5a9f44e:::
    svc-backup:1003:aad3b435b51404eeaad3b435b51404ee:beffa91bdf89df34959733f3b29b2d38:::
    tommy:1004:aad3b435b51404eeaad3b435b51404ee:b8d3882801e5089576e314004c4c418f:::
    alex:1005:aad3b435b51404eeaad3b435b51404ee:26ad820538d9b6e96e8b0f1249ebafe3:::
    blake:1006:aad3b435b51404eeaad3b435b51404ee:b16b044d78250351a28d1bd3b0378640:::
    doom:1007:aad3b435b51404eeaad3b435b51404ee:5fc5ab01062811431670592e70271f95:::
    ```
    
- After that, using the downloaded wordlist.txt to decrypt the LM Hash of the user Dr. Doom:
    
    ```bash
    doom:1007:aad3b435b51404eeaad3b435b51404ee:5fc5ab01062811431670592e70271f95:::
    ```
    
    ```bash
    john hash --format=NT --wordlist=wordlist.txt
    ```
    
    ![image.png](images/image%2048.png)
    
- User Dr. Doom’s Pass: **`tumiamaramisobar`**
- Final Flag:
    
    ```powershell
    RUETCTF{tumiamaramisobar}
    ```

---

