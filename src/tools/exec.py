from src.tools.policy import load_policy

import subprocess, shlex, os, sys, platform, tempfile, json
from typing import List, Union, Optional, Tuple

def run_command(cmd: Union[str, List[str]], cwd: Optional[str]=None, shell: Optional[bool]=None, timeout: Optional[int]=None) -> Tuple[int, str, str]:
    # sandbox reroute
    if SANDBOX.get('enabled'):
        if cwd is None: cwd = SANDBOX.get('cwd')
        # naive guard: block rm -rf /, format, diskpart
        dangerous = ['rm -rf /', 'format ', 'diskpart', 'del C:\\Windows', 'rd /s /q C:\\']
        txt = cmd if isinstance(cmd, str) else ' '.join(cmd)
        for d in dangerous:
            if d.lower() in txt.lower():
                return 1, '', f'Blocked by sandbox: {d}'

    """Run a command safely. Returns (returncode, stdout, stderr). 
    On Windows, uses PowerShell for string commands to support pipelines.
    """
    if isinstance(cmd, str):
        if shell is None:
            shell = platform.system() == "Windows"
        if shell and platform.system() == "Windows":
            # Use powershell for better UX
            ps_cmd = ["powershell", "-NoLogo", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", cmd]
            proc = subprocess.run(ps_cmd, capture_output=True, text=True, cwd=cwd, timeout=timeout)
        else:
            proc = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd, timeout=timeout, shell=shell)
    else:
        proc = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd, timeout=timeout)
    return proc.returncode, proc.stdout, proc.stderr


# --- Simple sandbox controller ---
SANDBOX = {"enabled": False, "cwd": None}

def sandbox_on(cwd: str=None):
    SANDBOX["enabled"] = True
    SANDBOX["cwd"] = cwd

def sandbox_off():
    SANDBOX["enabled"] = False
    SANDBOX["cwd"] = None


# --- Read-only filesystem mode (soft guard) ---
READONLY_FS = False
SAFE_WRITE_DIRS = set()  # absolute paths allowed for write ops

def ro_on(paths=None):
    global READONLY_FS
    READONLY_FS = True
    if paths:
        for p in paths:
            SAFE_WRITE_DIRS.add(str(pathlib.Path(p).resolve()))

def ro_off():
    global READONLY_FS
    READONLY_FS = False
    SAFE_WRITE_DIRS.clear()
