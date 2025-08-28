
import os, pathlib
from .exec import run_command

def ensure_python_venv(path: str):
    rc, out, err = run_command("python -m venv .venv", cwd=path)
    return rc, out, err

def pip_install(path: str, req_file: str="requirements.txt"):
    if not pathlib.Path(path, req_file).exists():
        return 1, "", f"{req_file} not found"
    cmd = ".\\.venv\\Scripts\\pip install -r requirements.txt" if os.name=='nt' else "./.venv/bin/pip install -r requirements.txt"
    return run_command(cmd, cwd=path)

def python_run(path: str, file: str):
    cmd = f".\\.venv\\Scripts\\python {file}" if os.name=='nt' else f"./.venv/bin/python {file}"
    return run_command(cmd, cwd=path)

def node_install(path: str):
    return run_command("npm install", cwd=path)

def node_build(path: str):
    return run_command("npm run build", cwd=path)

def rust_build(path: str):
    return run_command("cargo build", cwd=path)

def go_build(path: str, out: str="app"):
    return run_command(f"go build -o {out}", cwd=path)

def c_build(path: str, src: str, out: str="app"):
    return run_command(f"gcc {src} -o {out}", cwd=path)

def cpp_build(path: str, src: str, out: str="app"):
    return run_command(f"g++ {src} -o {out}", cwd=path)

def java_build(path: str, src: str):
    return run_command(f"javac {src}", cwd=path)
