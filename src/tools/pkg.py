
from .exec import run_command

PM = {
  "poetry": {"install": "poetry add {dep}", "search": "poetry search {dep}"},
  "pipx": {"install": "pipx install {dep}", "search": "pipx list"},
  "yarn": {"install": "yarn add {dep}", "search": "yarn info {dep} versions"},
  "pnpm": {"install": "pnpm add {dep}", "search": "pnpm view {dep} versions"},
  "composer": {"install": "composer require {dep}", "search": "composer search {dep}"},
  "bundler": {"install": "bundle add {dep}", "search": "gem search {dep}"},
  "python": {"install": "pip install {dep}", "search": "pip index versions {dep}"},
  "node": {"install": "npm i {dep}", "search": "npm view {dep} versions"},
  "rust": {"install": "cargo add {dep}", "search": "cargo search {dep}"},
  "go": {"install": "go get {dep}", "search": "go list -m -versions {dep}"},
  "ruby": {"install": "gem install {dep}", "search": "gem search {dep}"},
  "php": {"install": "composer require {dep}", "search": "composer search {dep}"},
}

def pkg_install(lang: str, dep: str, cwd: str=None):
    if lang not in PM or "install" not in PM[lang]: 
        return 1, "", f"Unsupported package manager for {lang}"
    cmd = PM[lang]["install"].format(dep=dep)
    return run_command(cmd, cwd=cwd)

def pkg_search(lang: str, dep: str, cwd: str=None):
    if lang not in PM or "search" not in PM[lang]:
        return 1, "", f"Unsupported package manager for {lang}"
    cmd = PM[lang]["search"].format(dep=dep)
    return run_command(cmd, cwd=cwd)
