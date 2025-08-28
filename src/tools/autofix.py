
import shutil, subprocess, json, os, pathlib

DEFAULT_TOOLS = [
    ("ruff", ["ruff","--fix","."]),
    ("black", ["black","."]),
    ("flake8", ["flake8"]),
    ("eslint", ["npx","eslint","--fix","."]),
    ("prettier", ["npx","prettier","--write","."]),
    ("golangci-lint", ["golangci-lint","run","--fix"]),
    ("cargo", ["cargo","clippy","--fix","-Z","unstable-options"]),
]

def run_autofix(cwd:str="."):
    ran = []
    for name, cmd in DEFAULT_TOOLS:
        if shutil.which(cmd[0]) is None: 
            continue
        try:
            subprocess.run(cmd, cwd=cwd, check=False, capture_output=True, text=True)
            ran.append(name)
        except Exception:
            pass
    return ran
