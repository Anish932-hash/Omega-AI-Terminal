import google.generativeai as genai

def ask_gemini(prompt: str, config: dict, model: str = "gemini-1.5-flash"):
    key = config.get("GEMINI_API_KEY")
    if not key: raise RuntimeError("GEMINI_API_KEY missing")
    genai.configure(api_key=key)
    m = genai.GenerativeModel(model)
    resp = m.generate_content(prompt)
    try:
        return resp.text.strip()
    except Exception:
        return str(resp)
