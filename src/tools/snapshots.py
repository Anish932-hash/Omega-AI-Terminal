
import os, pathlib, time, shutil, json

def _snap_dir(root: str):
    d = pathlib.Path(root) / ".jarvis" / "snapshots"
    d.mkdir(parents=True, exist_ok=True)
    return d

def create(root: str, name: str=None):
    rootp = pathlib.Path(root)
    ts = time.strftime("%Y%m%d-%H%M%S")
    name = name or ts
    dst = _snap_dir(root) / name
    dst.mkdir(parents=True, exist_ok=False)
    # minimal snapshot: copy tracked files (simple heuristic)
    for p in rootp.rglob("*"):
        if ".jarvis" in p.parts: 
            continue
        if p.is_dir(): 
            continue
        try:
            rel = p.relative_to(rootp)
            target = dst / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, target)
        except Exception:
            pass
    return str(dst)

def list_snaps(root: str):
    d = _snap_dir(root)
    return sorted([p.name for p in d.iterdir() if p.is_dir()])

def restore(root: str, name: str):
    d = _snap_dir(root) / name
    if not d.exists(): 
        return False
    rootp = pathlib.Path(root)
    for p in d.rglob("*"):
        if p.is_dir(): continue
        rel = p.relative_to(d)
        target = rootp / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, target)
    return True
