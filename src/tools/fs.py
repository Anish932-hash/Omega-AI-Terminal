
import os, pathlib, json, shutil
from typing import Optional

def write_text(path: str, content: str) -> str:
    p = pathlib.Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding='utf-8')
    return str(p.resolve())

def read_text(path: str) -> str:
    return pathlib.Path(path).read_text(encoding='utf-8')

def copy(src: str, dst: str) -> str:
    p = pathlib.Path(dst); p.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return str(pathlib.Path(dst).resolve())
