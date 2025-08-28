
import difflib, pathlib

def apply_unified_diff(original_path: str, new_text: str, out_path: str=None) -> str:
    p = pathlib.Path(original_path)
    orig = p.read_text(encoding='utf-8')
    sig = sign_text(new_text)
    write_change_log(str(p), orig, new_text, sig)
    diff = list(difflib.unified_diff(orig.splitlines(True), new_text.splitlines(True), fromfile=str(p), tofile=str(p)))
    # If out_path set, write new_text there; otherwise overwrite original
    target = pathlib.Path(out_path) if out_path else p
    target.write_text(new_text, encoding='utf-8')
    return "".join(diff)


import hashlib, time, json, os

def sign_text(text: str) -> str:
    h = hashlib.sha256(text.encode('utf-8')).hexdigest()
    return h

def write_change_log(path: str, before: str, after: str, signature: str):
    log_dir = os.path.join(os.path.dirname(path), ".jarvis")
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, "changes.log")
    rec = {
        "ts": time.time(),
        "file": path,
        "sha256": signature,
        "before_len": len(before),
        "after_len": len(after)
    }
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec) + "\n")
