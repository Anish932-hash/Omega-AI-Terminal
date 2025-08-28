
import json, hashlib, pathlib, time, os

def pr_bot(diff_text: str):
    # trivial heuristic summary
    lines = diff_text.splitlines()
    added = sum(1 for l in lines if l.startswith('+') and not l.startswith('+++'))
    removed = sum(1 for l in lines if l.startswith('-') and not l.startswith('---'))
    files = set()
    for l in lines:
        if l.startswith('+++ b/') or l.startswith('--- a/'):
            parts = l.split(' ',1)[1].strip()
            files.add(parts)
    return {
        "title": "Proposed changes",
        "summary": f"Adds {added} lines, removes {removed} lines across ~{len(files)} paths.",
        "risk": "low" if removed < 50 else "medium",
        "test_plan": "Run unit tests and linting. Verify critical paths manually."
    }

def release_make(root: str):
    # produces a simple version tag file
    vfile = pathlib.Path(root)/".jarvis"/"VERSION"
    vfile.parent.mkdir(parents=True, exist_ok=True)
    old = vfile.read_text(encoding='utf-8') if vfile.exists() else "0.0.0"
    major,minor,patch = [int(x) for x in old.split(".")]
    patch += 1
    new = f"{major}.{minor}.{patch}"
    vfile.write_text(new, encoding='utf-8')
    return str(vfile), new

def sbom(root: str):
    data = {"bomFormat": "CycloneDX", "specVersion": "1.5", "components": []}
    req = pathlib.Path(root)/"requirements.txt"
    if req.exists():
        for line in req.read_text(encoding='utf-8').splitlines():
            line=line.strip()
            if not line or line.startswith('#'): continue
            name = line.split("==")[0]
            data["components"].append({"type":"library","name":name,"version":line.split("==")[1] if "==" in line else ""})
    out = pathlib.Path(root)/".jarvis"/"sbom.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2), encoding='utf-8')
    return str(out)

LICENSES = {"MIT","Apache-2.0","BSD-3-Clause","GPL-3.0","LGPL-3.0","MPL-2.0"}

def license_scan(root: str):
    notices = []
    for p in pathlib.Path(root).rglob("LICENSE*"):
        txt = p.read_text(errors='ignore')
        for name in LICENSES:
            if name in txt:
                notices.append({"path": str(p), "license": name})
                break
    out = pathlib.Path(root)/".jarvis"/"LICENSE_REPORT.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(notices, indent=2), encoding='utf-8')
    return str(out)
