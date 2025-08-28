from groq import Groq

def ask_groq(prompt: str, config: dict, model: str = "llama3-8b-8192"):
    key = config.get("GROQ_API_KEY")
    if not key: raise RuntimeError("GROQ_API_KEY missing")
    client = Groq(api_key=key)
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role":"user","content":prompt}],
        temperature=0.7,
    )
    return resp.choices[0].message.content.strip()
