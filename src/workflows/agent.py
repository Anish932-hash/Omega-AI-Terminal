
import re, json, os
from typing import Dict, Any, Tuple
from rich.console import Console
from src.tools.exec import run_command
from src.tools.fs import write_text, read_text, copy
from src.tools.build import ensure_python_venv, pip_install, python_run, node_install, node_build, rust_build, go_build, c_build, cpp_build, java_build
from src.tools.scaffold import python_cli, node_ts
from src.tools.windows_bootstrap import powershell_install_choco, powershell_install_wsl_ubuntu, powershell_dev_tools

console = Console()

TOOLBOX = {
    "run": lambda args: run_command(args["cmd"], cwd=args.get("cwd")),
    "write_file": lambda args: (0, write_text(args["path"], args["content"]), ""),
    "read_file": lambda args: (0, read_text(args["path"]), ""),
    "copy_file": lambda args: (0, copy(args["src"], args["dst"]), ""),
    "py_venv": lambda args: ensure_python_venv(args["path"]),
    "pip_install": lambda args: pip_install(args["path"], args.get("requirements","requirements.txt")),
    "py_run": lambda args: python_run(args["path"], args["file"]),
    "node_install": lambda args: node_install(args["path"]),
    "node_build": lambda args: node_build(args["path"]),
    "rust_build": lambda args: rust_build(args["path"]),
    "go_build": lambda args: go_build(args["path"], args.get("out","app")),
    "c_build": lambda args: c_build(args["path"], args["src"], args.get("out","app")),
    "cpp_build": lambda args: cpp_build(args["path"], args["src"], args.get("out","app")),
    "java_build": lambda args: java_build(args["path"], args["src"]),
    "scaffold_python_cli": lambda args: (0, python_cli(args["path"], args.get("name","app")), ""),
    "scaffold_node_ts": lambda args: (0, node_ts(args["path"], args.get("name","app")), ""),
    "gen_ps_choco": lambda args: (0, powershell_install_choco(), ""),
    "gen_ps_wsl_ubuntu": lambda args: (0, powershell_install_wsl_ubuntu(), ""),
    "gen_ps_devtools": lambda args: (0, powershell_dev_tools(), ""),
}

TOOL_PATTERN = re.compile(r"""```tool\s*(\{[\s\S]*?\})\s*```""", re.IGNORECASE)

def find_tool_calls(text: str):
    return [json.loads(m.group(1)) for m in TOOL_PATTERN.finditer(text)]

def execute_tool_call(call: Dict[str, Any]):
    name = call.get("name")
    args = call.get("args", {})
    if name not in TOOLBOX:
        return 1, "", f"Unknown tool: {name}"
    try:
        return TOOLBOX[name](args)
    except Exception as e:
        return 1, "", str(e)


# ---- Universal builders & pkg wrappers ----
from src.tools.builders import REGISTRY, detect_language_from_file
from src.tools.exec import run_command as _run
from src.tools.pkg import pkg_install, pkg_search

def universal_build(args):
    # args: {lang?, file?, cwd?}
    lang = args.get("lang")
    file = args.get("file")
    cwd = args.get("cwd")
    if not lang and file:
        lang = detect_language_from_file(file) or "python"
    entry = REGISTRY.get(lang, {})
    build = entry.get("build")
    if not build:
        return 0, "", f"No build step for {lang}"
    cmd = build.format(file=file or "", main=args.get("main","Main"), module=args.get("module","main"))
    return _run(cmd, cwd=cwd)

def universal_run(args):
    lang = args.get("lang")
    file = args.get("file")
    cwd = args.get("cwd")
    if not lang and file:
        lang = detect_language_from_file(file) or "python"
    entry = REGISTRY.get(lang, {})
    run = entry.get("run")
    if not run:
        return 1, "", f"No run command for {lang}"
    cmd = run.format(file=file or "", main=args.get("main","Main"), module=args.get("module","main"))
    return _run(cmd, cwd=cwd)

TOOLBOX.update({
    "build": lambda a: universal_build(a),
    "run_lang": lambda a: universal_run(a),
    "pkg_install": lambda a: pkg_install(a["lang"], a["dep"], a.get("cwd")),
    "pkg_search": lambda a: pkg_search(a["lang"], a["dep"], a.get("cwd")),
})


# ---- Advanced tools ----
from src.tools.memory import Memory
from src.tools.patch import apply_unified_diff
from src.tools.codeintel import generate_tests, refactor_code, generate_docs
from src.tools.dockerize import dockerize
from src.tools.audit import audit_env
from src.tools.setup_lang import windows_setup_script

def _mem(db_path):
    return Memory(db_path)

TOOLBOX.update({
    "remember": lambda a: (0, (_mem(a.get("db","jarvis.db")).remember(a["text"]) or "ok"), ""),
    "forget": lambda a: (0, str(_mem(a.get("db","jarvis.db")).forget(a.get("text",""))), ""),
    "mem_list": lambda a: (0, str(_mem(a.get("db","jarvis.db")).list(100)), ""),
    "apply_patch": lambda a: (0, apply_unified_diff(a["path"], a["new_text"], a.get("out")), ""),
    "testgen": lambda a: (0, generate_tests(a["code"], a.get("lang","python"), a.get("config",{})), ""),
    "refactor": lambda a: (0, refactor_code(a["code"], a.get("lang","python"), a.get("config",{})), ""),
    "docgen": lambda a: (0, generate_docs(a["code"], a.get("lang","python"), a.get("config",{})), ""),
    "dockerize": lambda a: (0, dockerize(a["path"], a["lang"]), ""),
    "audit": lambda a: (0, str(audit_env()), ""),
    "setup_lang": lambda a: (0, windows_setup_script(a["lang"]), ""),
})


from src.tools.exec import sandbox_on, sandbox_off

TOOLBOX.update({
    "sandbox_on": lambda a: (0, (sandbox_on(a.get("cwd")), "on")[1], ""),
    "sandbox_off": lambda a: (0, (sandbox_off(), "off")[1], ""),
})


from src.tools.exec import ro_on, ro_off, ALLOWLIST
from src.project_config import update_allowlist, read_config, write_config, set_flag, get_flag

def _sync_allowlist_from_project(cwd: str):
    try:
        cfg = read_config(cwd)
        allowed = cfg.get("allowlist", [])
        for a in allowed:
            ALLOWLIST.add(a)
    except Exception:
        pass

TOOLBOX.update({
    "ro_on": lambda a: (0, (ro_on(a.get("paths")), "on")[1], ""),
    "ro_off": lambda a: (0, (ro_off(), "off")[1], ""),
    "proj_allow_add": lambda a: (0, str(update_allowlist(add=a.get("cmd"), root=a.get("root"))), ""),
    "proj_allow_clear": lambda a: (0, str(update_allowlist(clear=True, root=a.get("root"))), ""),
    "proj_allow_sync": lambda a: (0, (_sync_allowlist_from_project(a.get("root",".") ), "synced")[1], ""),
    "proj_flag_set": lambda a: (0, str(set_flag(a['name'], a['value'], a.get('root'))), ""),
    "proj_flag_get": lambda a: (0, str(get_flag(a['name'], None, a.get('root'))), ""),
})

from src.tools.snapshots import create as snap_create, list_snaps as snap_list, restore as snap_restore
TOOLBOX.update({
    "snapshot_create": lambda a: (0, snap_create(a.get("root","."), a.get("name")), ""),
    "snapshot_list": lambda a: (0, str(snap_list(a.get("root","."))), ""),
    "snapshot_restore": lambda a: (0, str(snap_restore(a.get("root","."), a.get("name"))), ""),
})

from src.tools.ci import ci_github, ci_gitlab
TOOLBOX.update({
    "ci_github": lambda a: (0, ci_github(a.get("root",".")), ""),
    "ci_gitlab": lambda a: (0, ci_gitlab(a.get("root",".")), ""),
})


TEST_THEN_APPLY = False

def set_tta(v: bool):
    global TEST_THEN_APPLY
    TEST_THEN_APPLY = bool(v)
    return TEST_THEN_APPLY

TOOLBOX.update({
    "test_then_apply_on": lambda a: (0, str(set_tta(True)), ""),
    "test_then_apply_off": lambda a: (0, str(set_tta(False)), ""),
})
