
import os, json, httpx

def stream_openai_style(url, headers, payload, chunk_path=('choices',0,'delta','content')):
    """Generic SSE-style streaming for OpenAI-compatible APIs. Yields text chunks."""
    with httpx.stream('POST', url, headers=headers, json=payload, timeout=120) as r:
        r.raise_for_status()
        for line in r.iter_lines():
            if not line or not line.startswith(b'data: '):
                continue
            data = line[6:]
            if data == b'[DONE]':
                break
            try:
                obj = json.loads(data)
            except Exception:
                continue
            # Walk to chunk_path
            try:
                x = obj
                for p in chunk_path:
                    x = x[p]
                if isinstance(x, str) and x:
                    yield x
            except Exception:
                continue
