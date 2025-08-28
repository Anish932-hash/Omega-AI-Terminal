
import json, pathlib
def list_local_plugins(root: str='.'):
    p = pathlib.Path(root)/".jarvis"/"marketplace.json"
    if not p.exists(): return []
    try:
        return json.loads(p.read_text(encoding='utf-8')).get("plugins", [])
    except Exception:
        return []
