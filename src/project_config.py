
import json, pathlib, time

CFG_NAME = ".jarvis/config.json"

def _path(root: str=None):
    rootp = pathlib.Path(root or ".")
    return rootp / CFG_NAME

def read_config(root: str=None) -> dict:
    p = _path(root)
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("{}", encoding="utf-8")
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}

def write_config(cfg: dict, root: str=None):
    p = _path(root)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

def update_allowlist(add: str=None, clear: bool=False, root: str=None):
    cfg = read_config(root)
    al = set(cfg.get("allowlist", []))
    if clear:
        al = set()
    if add:
        al.add(add.lower())
    cfg["allowlist"] = sorted(al)
    write_config(cfg, root)
    return cfg["allowlist"]

def set_flag(name: str, value, root: str=None):
    cfg = read_config(root)
    cfg[name] = value
    write_config(cfg, root)
    return True

def get_flag(name: str, default=None, root: str=None):
    cfg = read_config(root)
    return cfg.get(name, default)
