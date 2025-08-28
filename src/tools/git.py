
from .exec import run_command

def init_repo(path: str):
    return run_command("git init", cwd=path)

def first_commit(path: str, msg: str="Initial commit"):
    run_command("git add -A", cwd=path)
    return run_command(f"git commit -m "{msg}"", cwd=path)
