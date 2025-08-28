
import os, httpx
from .base import stream_openai_style

def ask_openrouter(prompt: str, config: dict, model: str = None, stream: bool = True):
    key = config.get("OPENROUTER_API_KEY")
    if not key: raise RuntimeError("OPENROUTER_API_KEY missing")
    model = model or config.get("OPENROUTER_MODEL", "meta-llama/llama-3-8b-instruct:free")
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {"Authorization": f"Bearer {key}", "Content-Type":"application/json"}
    payload = {"model": model, "messages":[{"role":"user","content":prompt}], "stream": stream}
    if stream:
        for chunk in stream_openai_style(url, headers, payload):
            yield chunk
    else:
        r = httpx.post(url, headers=headers, json=payload, timeout=120); r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]
