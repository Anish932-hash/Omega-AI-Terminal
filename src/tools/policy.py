
import os, json, pathlib
DEFAULT = {
  "require_approval": True,
  "allowed_commands": ["git","python","node","npm","pip","pipx","poetry","go","cargo","javac","java","gcc","g++","dotnet"],
  "write_paths": [],  # if non-empty, restrict writes to these absolute paths (in addition to sandbox SAFE_WRITE_DIRS)
  "max_cpu_pct": 95,
  "max_mem_mb": 0,  # 0 = unlimited
  "network": {"egress_allow": ["*"]}
}
def policy_path(root: str="."):
    return str((pathlib.Path(root)/".jarvis"/"policy.json").resolve())

def ensure_policy(root: str="."):
    p = pathlib.Path(policy_path(root))
    if not p.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(DEFAULT, indent=2), encoding="utf-8")
    return load_policy(root)

def load_policy(root: str="."):
    p = pathlib.Path(policy_path(root))
    if not p.exists():
        return DEFAULT.copy()
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return DEFAULT.copy()

def save_policy(data: dict, root: str="."):
    p = pathlib.Path(policy_path(root))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return True
