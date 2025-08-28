
import os, httpx
from .base import stream_openai_style

def ask_together(prompt: str, config: dict, model: str = None, stream: bool = True):
    key = config.get("TOGETHER_API_KEY")
    if not key: raise RuntimeError("TOGETHER_API_KEY missing")
    model = model or config.get("TOGETHER_MODEL", "meta-llama/Llama-3-8b-chat-hf")
    url = "https://api.together.xyz/v1/chat/completions"
    headers = {"Authorization": f"Bearer {key}", "Content-Type":"application/json"}
    payload = {"model": model, "messages":[{"role":"user","content":prompt}], "stream": stream}
    if stream:
        for chunk in stream_openai_style(url, headers, payload):
            yield chunk
    else:
        r = httpx.post(url, headers=headers, json=payload, timeout=120); r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]
