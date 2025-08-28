
from typing import Iterator, Union, Callable, Any

# Built-in clients
from src.api_clients.ollama_client import ask_ollama
from src.api_clients.lmstudio_client import ask_lmstudio
from src.api_clients.groq_client import ask_groq
from src.api_clients.deepseek_client import ask_deepseek
from src.api_clients.gemini_client import ask_gemini
from src.api_clients.openrouter_client import ask_openrouter
from src.api_clients.together_client import ask_together
from src.api_clients.hf_client import ask_hf

def _try(call: Callable[[], Any]):
    try:
        return True, call()
    except Exception as e:
        return False, e

def handle_text(prompt: str, config: dict, stream: bool = True) -> Union[str, Iterator[str]]:
    # Priority: Local first -> OpenAI-compatible "free-ish" -> others
    providers = []
    # Locals (no key required)
    providers.append(lambda: ask_ollama(prompt, config, stream=stream))
    providers.append(lambda: ask_lmstudio(prompt, config, stream=stream))
    # "Free-ish" / community
    providers.append(lambda: ask_openrouter(prompt, config, stream=stream))
    providers.append(lambda: ask_together(prompt, config, stream=stream))
    # Paid/keys (often offer free tiers/credits)
    providers.append(lambda: ask_groq(prompt, config))
    providers.append(lambda: ask_deepseek(prompt, config))
    providers.append(lambda: ask_gemini(prompt, config))
    providers.append(lambda: ask_hf(prompt, config))

    last_error = None
    for prov in providers:
        ok, resp = _try(prov)
        if not ok:
            last_error = resp
            continue
        return resp  # may be a generator (stream) or a string
    return f"[No working provider found. Last error: {last_error}]"
