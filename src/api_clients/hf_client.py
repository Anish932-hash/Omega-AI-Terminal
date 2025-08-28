
# Hugging Face Inference API (text-generation) - not always free, but some models are
import os, httpx

def ask_hf(prompt: str, config: dict, model: str = None):
    key = config.get("HF_API_KEY")
    if not key: raise RuntimeError("HF_API_KEY missing")
    model = model or config.get("HF_MODEL", "mistralai/Mixtral-8x7B-Instruct-v0.1")
    url = f"https://api-inference.huggingface.co/models/{model}"
    headers = {"Authorization": f"Bearer {key}"}
    payload = {"inputs": prompt, "parameters": {"return_full_text": False, "max_new_tokens": 512}}
    r = httpx.post(url, headers=headers, json=payload, timeout=120); r.raise_for_status()
    data = r.json()
    if isinstance(data, dict) and "error" in data:
        raise RuntimeError(data["error"])
    # text-generation returns a list of dicts
    return data[0]["generated_text"]
