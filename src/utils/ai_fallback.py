
# Fallback wrapper for AI calls with offline toggle
OFFLINE_MODE = False

def set_offline(v: bool):
    global OFFLINE_MODE
    OFFLINE_MODE = bool(v)

def try_models(prompt: str, cfg: dict, stream: bool=True, **kwargs):
    if OFFLINE_MODE:
        return f"[offline] AI disabled by user. Prompt was: {prompt[:120]}..."
    # naive passthrough to the default text handler if available
    try:
        from src.workflows.text import handle_text
        return handle_text(prompt, cfg, stream=stream, **kwargs)
    except Exception as e:
        return f"[Fallback] AI backend error: {e}"
