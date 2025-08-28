
import os, subprocess, platform

def is_wsl_available():
    try:
        subprocess.check_output(["wsl","-l","-q"], stderr=subprocess.DEVNULL)
        return True
    except Exception:
        return False

ENABLED = False

def wsl_on(): 
    global ENABLED; ENABLED=True; return True

def wsl_off():
    global ENABLED; ENABLED=False; return True

def translate_path_win_to_wsl(p: str):
    # naive: C:\Users\ -> /mnt/c/Users/
    if len(p)>2 and p[1]==":":
        drive = p[0].lower()
        rest = p[2:].replace("\\","/").replace("\","/")
        return f"/mnt/{drive}{rest}"
    return p
