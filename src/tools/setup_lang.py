
from textwrap import dedent

SCRIPTS = {
  "rust": "choco install -y rustup.install",
  "go": "choco install -y golang",
  "node": "choco install -y nodejs-lts",
  "java": "choco install -y temurin17",
  "zig": "choco install -y zig",
  "nim": "choco install -y nim",
  "haskell": "choco install -y haskell-stack",
  "scala": "choco install -y scala",
  "kotlin": "choco install -y kotlin",
  "dart": "choco install -y dart-sdk",
  "php": "choco install -y php",
  "ruby": "choco install -y ruby",
  "crystal": "choco install -y crystal",
  "elixir": "choco install -y elixir",
}

def windows_setup_script(lang: str) -> str:
    cmd = SCRIPTS.get(lang.lower())
    if not cmd:
        return f"# No canned installer for {lang}. Try: choco search {lang} or install manually."
    return cmd
