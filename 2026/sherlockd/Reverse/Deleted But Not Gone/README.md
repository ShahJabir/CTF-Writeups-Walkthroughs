# Deleted But Not Gone

- **Event:** [Sherlock'd CTF 2026 Qualifiers](https://ctftime.org/event/3543)
- **Category:** Reverse
- **Target:** `https://github.com/jacklachan/baker-street-casebook`
- **Flag Format:** `sherlockdgdg{}`

---

## 1. Challenge Overview

> *Watson built a little casebook for the Baker Street Irregulars and swears there's nothing to hide. "I checked every file myself," he says.*
>
> *Every file, yes.*
>
> *He never was one for history.*

We are given a public GitHub repository: `https://github.com/jacklachan/baker-street-casebook`. The description strongly points toward inspecting **Git commit history** rather than just the current working tree.

---

## 2. Reconnaissance & Enumeration

Clone the repository and inspect branches, tags, commits, and unreachable objects:

```bash
git clone https://github.com/jacklachan/baker-street-casebook.git
cd baker-street-casebook
git ls-remote origin
git log --all --oneline --decorate --graph
git fsck --full --unreachable
```

The repository contains a single branch (`main`), no tags, no unreachable objects, and 13 commits:

```text
* 26a274d (HEAD -> main, origin/main) chore: lint pass
* d9edd89 docs: tidy README
* 9a9b47f chore: add flag.txt (for the reward bot)
* 74c065b security: remove hardcoded debug token -- do NOT commit secrets!
* 175025d fix: friendlier 404 message
* d46c002 feat: slugify helper
* efdbbd8 debug: add temp token to unlock sealed cases locally
* cb5d50d docs: dump loose clues
* 7bd3a2b test: smoke tests
* 726f48e chore: config package + debug flag
* 17f443c feat: /cases routes
* 1607fac feat: case and clue models
* a8dcb25 init: scaffold Baker Street Casebook
```

---

## 3. Searching Git History

Searching every commit diff for `sherlock`:

```bash
git log -p -S "sherlock" --oneline
```

### Decoy Flags Found in Current Files
| Decoy Flag | Location | Commit |
| :--- | :--- | :--- |
| `sherlockdgdg{w3lc0m3_t0_th3_c4s3b00k}` | `README.md` (HTML comment) | `a8dcb25` |
| `sherlockdgdg{th3_bu7l3r_d1d_1t}` | `routes.py` (`get_case` comment) | `17f443c` |
| `sherlockdgdg{4lw4ys_ch3ck_th3_t3sts}` | `tests/test_cases.py` | `7bd3a2b` |
| `sherlockdgdg{h1dd3n_1n_pl41n_s1ght}` | `notes/clues.md` | `cb5d50d` |
| `sherlockdgdg{st0p_gr3pp1ng_st4rt_d1gg1ng}` | `flag.txt` | `9a9b47f` |

### Removed Secret in History
Commit **`efdbbd8`** (*`debug: add temp token to unlock sealed cases locally`*, by John Watson) adds a hardcoded `DEBUG_TOKEN` to `config/debug.py`:

```python
# Temporary backdoor token so the team can unlock sealed case files while
# testing. TODO(watson): pull this BEFORE we push anywhere public!!
DEBUG_TOKEN = "sherlockdgdg{d3l3t3d_bu7_n0t_g0n3}"
```

Commit **`74c065b`** (*`security: remove hardcoded debug token -- do NOT commit secrets!`*, by S. Holmes) deletes it from the working tree — leaving it permanently visible in Git history.

---

## 4. Flag & Takeaways

- **Flag:**
  ```text
  sherlockdgdg{d3l3t3d_bu7_n0t_g0n3}
  ```
- **Key Takeaway:** Deleting a secret in a subsequent commit never removes it from Git history. Always rotate exposed credentials and rewrite history (e.g., `git filter-repo`) if a secret is ever committed.
