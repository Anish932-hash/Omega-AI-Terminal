
import json, pathlib
def check_local_updates(root: str='.'):
    # look for .jarvis/updates.json with {"version":"x.y.z","notes":"..."}
    p = pathlib.Path(root)/".jarvis"/"updates.json"
    if not p.exists(): return {"has_update": False}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return {"has_update": True, "info": data}
    except Exception:
        return {"has_update": False}
