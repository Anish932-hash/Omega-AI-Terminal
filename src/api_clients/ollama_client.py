
import os, httpx

def ask_ollama(prompt: str, config: dict, model: str = None, stream: bool = True):
    # Defaults
    base = config.get("OLLAMA_BASE_URL", "http://localhost:11434")
    model = model or config.get("OLLAMA_MODEL", "llama3")
    url = f"{base}/api/chat"
    payload = {"model": model, "messages":[{"role":"user","content":prompt}], "stream": stream}
    with httpx.stream("POST", url, json=payload, timeout=120) as r:
        r.raise_for_status()
        if not stream:
            return r.json()["message"]["content"]
        for line in r.iter_lines():
            if not line: 
                continue
            try:
                obj = httpx.Response(200, content=line).json()
            except Exception:
                continue
            if obj.get("done"):
                break
            msg = obj.get("message",{}).get("content")
            if msg:
                yield msg
