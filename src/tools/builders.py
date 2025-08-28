
import os, re, pathlib, json
from typing import Dict, Optional

# Minimal registry; models can extend this by emitting tool calls to add entries at runtime.
REGISTRY: Dict[str, Dict[str, Optional[str]]] = {
    "python": {"build": None, "run": "python {file}"},
    "node": {"build": "npm run build", "run": "node {file}"},
    "typescript": {"build": "tsc", "run": "node dist/index.js"},
    "rust": {"build": "cargo build", "run": "cargo run"},
    "go": {"build": "go build ./...", "run": "go run ."},
    "c": {"build": "gcc {file} -o a.out", "run": "./a.out"},
    "cpp": {"build": "g++ {file} -o a.out", "run": "./a.out"},
    "java": {"build": "javac {file}", "run": "java {main}"},
    "php": {"build": None, "run": "php {file}"},
    "ruby": {"build": None, "run": "ruby {file}"},
    "lua": {"build": None, "run": "lua {file}"},
    "kotlin": {"build": "kotlinc {file} -include-runtime -d app.jar", "run": "java -jar app.jar"},
    "scala": {"build": "scalac {file}", "run": "scala {main}"},
    "haskell": {"build": "ghc {file} -o app", "run": "./app"},
    "nim": {"build": "nim c -r {file}", "run": None},
    "zig": {"build": "zig build", "run": "zig build run"},
    "crystal": {"build": "crystal build {file} -o app", "run": "./app"},
    "elixir": {"build": "mix compile", "run": "elixir {file}"},
    "erlang": {"build": "erlc {file}", "run": "erl -noshell -s {module} start -s init stop"},
    "bash": {"build": None, "run": "bash {file}"},
    "powershell": {"build": None, "run": "powershell -ExecutionPolicy Bypass -File {file}"},
    "perl": {"build": None, "run": "perl {file}"},
    "r": {"build": None, "run": "Rscript {file}"},
    "dart": {"build": "dart compile exe {file} -o app", "run": "dart {file}"},
}

LANG_FROM_EXT = {
    ".py": "python", ".js": "node", ".ts":"typescript", ".rs":"rust", ".go":"go",
    ".c":"c", ".cpp":"cpp", ".cc":"cpp", ".cxx":"cpp", ".java":"java", ".php":"php",
    ".rb":"ruby", ".lua":"lua", ".kt":"kotlin", ".scala":"scala", ".hs":"haskell",
    ".nim":"nim", ".zig":"zig", ".cr":"crystal", ".ex":"elixir", ".erl":"erlang",
    ".sh":"bash", ".ps1":"powershell", ".pl":"perl", ".r":"r", ".dart":"dart",
}

def detect_language_from_file(path: str) -> Optional[str]:
    ext = pathlib.Path(path).suffix.lower()
    if ext in LANG_FROM_EXT:
        return LANG_FROM_EXT[ext]
    # shebang
    try:
        first = pathlib.Path(path).read_text(encoding="utf-8").splitlines()[0]
        if first.startswith("#!"):
            if "python" in first: return "python"
            if "bash" in first or "sh" in first: return "bash"
            if "node" in first or "nodejs" in first: return "node"
            if "powershell" in first or "pwsh" in first: return "powershell"
    except Exception:
        pass
    return None
