
from typing import Tuple
from src.workflows.text import handle_text

SYSTEM_HINT = "You are an expert software engineer. Produce concise, working code."
TEST_HINT = "Generate unit tests for the given file using the idiomatic framework for its language."
DOC_HINT = "Write clear docstrings and a README snippet for the given file."
REFACTOR_HINT = "Refactor the code for readability, maintainability, and performance while preserving behavior."

def ai_transform(prompt: str, config: dict) -> str:
    # Non-stream call for simplicity
    resp = handle_text(prompt, config, stream=False)
    return resp if isinstance(resp, str) else "".join(list(resp))

def generate_tests(file_text: str, lang: str, config: dict) -> str:
    p = f"""{SYSTEM_HINT}
Task: {TEST_HINT}
Language: {lang}
Code:
```
{file_text}
```"""
    return ai_transform(p, config)

def refactor_code(file_text: str, lang: str, config: dict) -> str:
    p = f"""{SYSTEM_HINT}
Task: {REFACTOR_HINT}
Language: {lang}
Code:
```
{file_text}
```"""
    return ai_transform(p, config)

def generate_docs(file_text: str, lang: str, config: dict) -> str:
    p = f"""{SYSTEM_HINT}
Task: {DOC_HINT}
Language: {lang}
Code:
```
{file_text}
```"""
    return ai_transform(p, config)
