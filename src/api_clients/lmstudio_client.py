
# LM Studio exposes an OpenAI-compatible endpoint by default on http://localhost:1234
import os, json, httpx
from .base import stream_openai_style

def ask_lmstudio(prompt: str, config: dict, model: str = None, stream: bool = True):
    base = config.get("LMSTUDIO_BASE_URL", "http://localhost:1234/v1")
    model = model or config.get("LMSTUDIO_MODEL", "lmstudio-community/Meta-Llama-3-8B-Instruct")
    url = f"{base}/chat/completions"
    headers = {"Content-Type":"application/json"}
    payload = {"model": model, "messages":[{"role":"user","content":prompt}], "stream": stream}
    if stream:
        for chunk in stream_openai_style(url, headers, payload):
            yield chunk
    else:
        r = httpx.post(url, headers=headers, json=payload, timeout=120); r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]
