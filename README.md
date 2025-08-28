
# 🌳 TREE3TERMINAL — OMEGA
> The ultimate AI Terminal + IDE + DevOps console. A secure, offline-capable, multi-language coding OS inside your OS.

[![Windows](https://img.shields.io/badge/Windows-10%2F11-blue)]()
[![Linux](https://img.shields.io/badge/Linux-Ubuntu%2FArch%2FFedora-green)]()
[![macOS](https://img.shields.io/badge/macOS-Sonoma%2B-lightgrey)]()
[![Python](https://img.shields.io/badge/Python-3.13.7-3776AB)]()
[![License](https://img.shields.io/badge/License-Apache--2.0-brightgreen)]()

---

## Why TREE3TERMINAL?
**Wrap Terminal** is a pretty shell. **TREE3TERMINAL OMEGA** is a **development platform**:
- 🧠 **AI coder**: `/refactor`, `/docgen`, `/testgen`, `/auto "<goal>"`
- 🧰 **IDE features**: code editor, Errors tab, diff-before-apply, LSP scaffold
- 🔐 **Security first**: sandbox, policy engine, approvals, read‑only guard, snapshots
- 🐳 **DevOps built-in**: `/dockerize`, `/ci github|gitlab`, `/deploy local`, `/release`
- 🌍 **Cross‑platform excellence**: Windows, Linux, macOS + **WSL bridge**
- 📴 **Offline-ready**: `/offline on` + robust fallbacks

---

## Feature Highlights
- **Policy Engine & Approvals**
  - `.jarvis/policy.json` controls allowed commands, write paths, resources
  - GUI asks: **Approve once / Always allow / Deny** for risky commands
- **Read‑Only Mode** — `/ro on|off [paths]` to freeze the FS (with safe write exceptions)
- **Snapshots & Patch Signing**
  - `/snapshot create|list|restore` for instant rollbacks
  - Every AI patch is **SHA‑256 signed** and logged in `.jarvis/changes.log`
- **Autofix Pipeline** — `/autofix` runs ruff/black/eslint/prettier/clippy/etc. if present
- **LSP Client (scaffold)** — JSON‑RPC stdio client; diagnostics sent to Errors tab
- **WSL Bridge** — Windows path translation & toggle
- **DevOps Utilities** — `/sbom`, `/license-scan`, `/prbot`, `/release`
- **Plugins** — drop `.py` into `.jarvis/plugins/` → `/plugins load`

---

## Quick Start (Windows, Python 3.13.7)
```powershell
tar -xf tree3terminal_omega.tar
cd TREE3TERMINAL

# Optional bootstrap (Admin PowerShell)
.\setup.ps1

# Create venv
py -3.13 -m venv venv
.env\Scripts\Activate.ps1
pip install -r requirements.txt

# Launch GUI
.\TREE3TERMINAL.ps1
# or
python jarvis_gui.py
```

### Linux/macOS
```bash
tar -xf tree3terminal_omega.tar
cd TREE3TERMINAL
python3.13 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python jarvis_gui.py
```

---

## Command Palette (Top Picks)
| Category | Commands |
|---|---|
| **Safety** | `/sandbox on|off`, `/allow <cmd>`, `/proj allow <cmd>`, `/ro on|off [paths]`, `/policy ensure`, `/policy edit` |
| **AI Coding** | `/refactor <file>`, `/docgen <file>`, `/testgen <file>`, `/auto "<goal>"`, `/tta on|off` |
| **Quality** | `/autofix`, **Errors tab**, LSP diagnostics (if server installed) |
| **Resilience** | `/snapshot create|list|restore <name>`, `/doctor` |
| **DevOps** | `/dockerize <lang>`, `/deploy local`, `/ci github|gitlab`, `/release`, `/sbom`, `/license-scan` |
| **Ecosystem** | `/plugins load`, `/market`, `/updates`, `/offline on|off` |

---

## GUI Tour
- **Workspace**: File tree + editor + terminal
- **Errors Tab**: LSP diagnostics, command failures, AI fallbacks
- **AI Actions**: Refactor / Docs / Tests — with **diff preview** before apply
- **Approval Dialog**: pops up for non‑allowlisted commands

*(Add screenshots here: `screenshots/workspace.png`, `screenshots/errors.png`)*

---

## Security Model
- **Sandbox** wraps all commands; denylist for dangerous ops; per‑project allowlist in `.jarvis/config.json`
- **Policy** controls allowed commands, write paths, and network hints
- **Read‑Only mode** prevents writes & redirections (with safe directories)
- **Signed patches** + **tamper‑evident change log**
- **Snapshots** provide instant rollback safety nets

> Tip: For unknown repos: run `/sandbox on` → `/ro on` → `/proj allow git` `/proj allow python` before exploring.

---

## Extend & Customize
- **Plugins**: `.jarvis/plugins/hello.py`:
```python
def init():
    print("Hello from plugin!")
```
Run: `/plugins load`

- **Policy**: `.jarvis/policy.json`
```json
{
  "require_approval": true,
  "allowed_commands": ["git","python","node","npm","pip","go","cargo","gcc","g++","javac","java","dotnet"],
  "write_paths": []
}
```

---

## Wrap Terminal vs TREE3TERMINAL
| | Wrap Terminal | TREE3TERMINAL OMEGA |
|---|---|---|
| AI Coding | ❌ | ✅ Refactor/Docs/Tests/Auto |
| Security | ❌ | ✅ Sandbox, Policy, Read‑only, Approvals |
| Rollback | ❌ | ✅ Snapshots + Signed patches |
| DevOps | ❌ | ✅ Docker, CI, Deploy, Release |
| Offline | ❌ | ✅ `/offline on` |
| Extensibility | ❌ | ✅ Plugins + Marketplace |
| Cross‑platform | Mixed | ✅ Win/Linux/macOS + WSL bridge |

---

## FAQ
**Does it require a high‑end PC?**  
No for core features; Yes if you enable many LSPs, Docker, and local AI models simultaneously.

**Can I use it fully offline?**  
Yes. `/offline on` disables AI calls and the app keeps working (tools, snapshots, policy, DevOps stubs).

**Is my code safe?**  
TREE3TERMINAL never uploads code unless you enable an online model. Snapshots and signed patches keep changes auditable.

---

## License
Apache‑2.0. See `LICENSE`.

---

## Credits
Built with Python, PyQt, and a relentless pursuit to **end terminal pain**.
