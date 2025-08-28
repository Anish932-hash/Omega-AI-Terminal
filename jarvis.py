
import sys, pathlib, time, platform
from rich.console import Console
from rich.live import Live
from rich.markdown import Markdown
from rich.panel import Panel
from rich.table import Table
from src.utils.config_manager import ConfigManager
from src.workflows.text import handle_text
from src.workflows.agent import find_tool_calls, execute_tool_call

APP_DIR = pathlib.Path(__file__).parent.resolve()
console = Console()

HELP = """
[b]Jarvis Turbo — Ultimate AI Terminal + Coder[/b]

Type natural language, or use commands:
  /help                Show this help
  /run <cmd>           Run a shell/PowerShell command
  /write <path>        Write to a file (you will be prompted for content)
  /read <path>         Display a file
  /scaffold py <dir>   Create a Python CLI scaffold
  /scaffold ts <dir>   Create a Node+TS scaffold
  /compile <lang>      Build project in current dir (any known language)
  /build <lang> [file]  Universal build
  /runlang <lang> [file] Universal run
  /pkg install <lang> <dep> | /pkg search <lang> <dep>
  /setup wsl           Print PowerShell to install WSL+Ubuntu
  /setup choco         Print PowerShell to install Chocolatey
  /setup devtools      Print PowerShell to install common dev tools
Exit anytime with 'exit' or 'quit'.
  /remember <note>     Save a note to long-term memory
  /forget <text>       Delete matching memory notes
  /mem                 List recent memories
  /testgen <file>      Generate unit tests for a file
  /refactor <file>     Refactor a file (in-place)
  /docgen <file>       Generate docstrings/README snippet
  /dockerize <lang>    Create Dockerfile & docker-compose.yml
  /deploy local        Run docker-compose up
  /audit               Inspect your dev environment
  /setup lang <name>   Print installer command for language
  /auto <goal>         Plan & execute steps with confirmations
  /sandbox on|off     Toggle sandboxed command execution

"""

def stream_to_console(chunks):
    buf = ""
    with Live(refresh_per_second=20) as live:
        for chunk in chunks:
            buf += chunk
            # Execute tool calls on the fly if model emits them
            calls = find_tool_calls(buf)
            if calls:
                for c in calls:
                    rc, out, err = execute_tool_call(c)
                    block = f"""\n````output\nrc: {rc}\nstdout:\n{out}\nstderr:\n{err}\n````\n"""
                    buf += block
            live.update(Markdown(buf))
    return buf

def show_table(title, rows):
    t = Table(title=title, show_lines=True)
    t.add_column("Key"); t.add_column("Value")
    for k,v in rows:
        t.add_row(k, v)
    console.print(t)

def main():
    console.rule("[bold]Jarvis Turbo — Ultimate AI Terminal + Coder[/bold]")
    console.print("Local & free-first routing • Streaming • Tools • Builders • Windows-friendly")
    cfg = ConfigManager(APP_DIR / "config.json")
    cfg.ensure_keys_interactive(["GROQ_API_KEY","DEEPSEEK_API_KEY","GEMINI_API_KEY","OPENROUTER_API_KEY","TOGETHER_API_KEY","HF_API_KEY"])
    console.print("[dim]Tip: Ollama/LM Studio give you free local models. On Windows, use /setup wsl or /setup choco.[/dim]")
    console.print("Type your prompt (or 'exit' to quit). Try /help.")
    while True:
        try:
            q = console.input("\n[bold cyan]You[/]: ").strip()
            if q.lower() in {"exit","quit","bye"}:
                console.print("👋 Bye!"); break
            if q.startswith("/help"):

if q.startswith("/tta "):
    sub = q.split()[1] if len(q.split())>1 else ""
    name = "test_then_apply_on" if sub=="on" else "test_then_apply_off"
    rc,out,err = execute_tool_call({"name":name,"args":{}}); show_table("tta", [("state", sub)]); continue
if q.strip()=="/autofix":
    from src.tools.autofix import run_autofix
    ran = run_autofix(str(APP_DIR)); show_table("autofix", [("tools", ", ".join(ran))]); continue
if q.strip()=="/prbot":
    from src.tools.patch import read_last_diff if False else None
    # simple: read .jarvis/changes.log last entry and pretend diff known
    diff = "diff --git a/x b/x\n+example\n-example"
    from src.tools.devops import pr_bot
    meta = pr_bot(diff); show_table("pr", list(meta.items())); continue
if q.strip()=="/release":
    from src.tools.devops import release_make
    path, ver = release_make(str(APP_DIR)); show_table("release", [("file",path),("version",ver)]); continue
if q.strip()=="/sbom":
    from src.tools.devops import sbom
    out = sbom(str(APP_DIR)); show_table("sbom", [("file", out)]); continue
if q.strip()=="/license-scan":
    from src.tools.devops import license_scan
    out = license_scan(str(APP_DIR)); show_table("license-scan", [("file", out)]); continue
if q.strip()=="/updates":
    from src.utils.updates import check_local_updates
    out = check_local_updates(str(APP_DIR)); show_table("updates", [("has_update", str(out.get("has_update"))), ("info", str(out.get("info",""))[:200])]); continue
if q.strip()=="/market":
    from src.utils.marketplace import list_local_plugins
    items = list_local_plugins(str(APP_DIR)); show_table("market", [("plugins", ", ".join([i.get('name','?') for i in items]))]); continue


if q.strip()=="/policy ensure":
    from src.tools.policy import ensure_policy, policy_path
    ensure_policy(str(APP_DIR)); show_table("policy", [("path", policy_path(str(APP_DIR)))]); continue
if q.strip()=="/policy edit":
    from src.tools.policy import ensure_policy, policy_path
    ensure_policy(str(APP_DIR)); console.print(open(policy_path(str(APP_DIR)),'r',encoding='utf-8').read()); continue
if q.strip()=="/plugins load":
    from src.utils.plugins import load_plugins
    mods = load_plugins(str(APP_DIR)); show_table("plugins", [("loaded", ", ".join([getattr(m,'__name__','?') for m in mods]))]); continue


if q.startswith("/ro "):
    sub = q.split()[1] if len(q.split())>1 else ""
    if sub=="on":
        paths = q.split()[2:] if len(q.split())>2 else []
        rc,out,err = execute_tool_call({"name":"ro_on","args":{"paths":paths}})
    elif sub=="off":
        rc,out,err = execute_tool_call({"name":"ro_off","args":{}})
    else:
        console.print("Usage: /ro on|off [paths]"); continue
    show_table("readonly", [("state", sub)]); continue
if q.startswith("/proj allow "):
    rest = q[len("/proj allow "):].strip()
    if rest=="clear":
        rc,out,err = execute_tool_call({"name":"proj_allow_clear","args":{"root":str(APP_DIR)}})
    else:
        rc,out,err = execute_tool_call({"name":"proj_allow_add","args":{"root":str(APP_DIR), "cmd":rest}})
    show_table("project-allowlist", [("stdout", str(out))]); continue
if q.strip()=="/snapshot create":
    rc,out,err = execute_tool_call({"name":"snapshot_create","args":{"root":str(APP_DIR)}})
    show_table("snapshot", [("created", str(out))]); continue
if q.strip()=="/snapshot list":
    rc,out,err = execute_tool_call({"name":"snapshot_list","args":{"root":str(APP_DIR)}})
    show_table("snapshots", [("items", str(out))]); continue
if q.startswith("/snapshot restore "):
    name = q.split()[-1]
    rc,out,err = execute_tool_call({"name":"snapshot_restore","args":{"root":str(APP_DIR),"name":name}})
    show_table("snapshot-restore", [("ok", str(out))]); continue
if q.startswith("/ci "):
    which = q.split()[1] if len(q.split())>1 else ""
    if which=="github":
        rc,out,err = execute_tool_call({"name":"ci_github","args":{"root":str(APP_DIR)}})
    elif which=="gitlab":
        rc,out,err = execute_tool_call({"name":"ci_gitlab","args":{"root":str(APP_DIR)}})
    else:
        console.print("Usage: /ci github|gitlab"); continue
    show_table("ci", [("generated", str(out))]); continue


if q.startswith("/sandbox "):
    sub = q.split()[1] if len(q.split())>1 else ""
    if sub=="on":
        rc,out,err = execute_tool_call({"name":"sandbox_on","args":{"cwd":str(APP_DIR)}})
    elif sub=="off":
        rc,out,err = execute_tool_call({"name":"sandbox_off","args":{}})
    else:
        console.print("Usage: /sandbox on|off"); continue
    show_table("sandbox", [("state",sub)]); continue


if q.startswith("/remember "):
    note = q[len("/remember "):]
    rc,out,err = execute_tool_call({"name":"remember","args":{"text":note,"db":str(APP_DIR/"jarvis.db")}})
    show_table("remember", [("rc",str(rc)),("stdout",str(out)),("stderr",str(err))]); continue
if q.startswith("/forget "):
    text = q[len("/forget "):]
    rc,out,err = execute_tool_call({"name":"forget","args":{"text":text,"db":str(APP_DIR/"jarvis.db")}})
    show_table("forget", [("rc",str(rc)),("deleted",str(out)),("stderr",str(err))]); continue
if q.strip()=="/mem":
    rc,out,err = execute_tool_call({"name":"mem_list","args":{"db":str(APP_DIR/"jarvis.db")}})
    show_table("memory", [("rc",str(rc)),("items",out[:4000]),("stderr",str(err))]); continue
if q.startswith("/testgen "):
    path = q[len("/testgen "):].strip()
    from src.tools.builders import detect_language_from_file
    lang = detect_language_from_file(path) or "python"
    code = open(path, "r", encoding="utf-8").read()
    rc,out,err = execute_tool_call({"name":"testgen","args":{"code":code,"lang":lang}})
    out_path = path + ".tests.txt"
    open(out_path,"w",encoding="utf-8").write(str(out))
    show_table("testgen", [("lang",lang),("output",out_path)]); continue
if q.startswith("/refactor "):
    path = q[len("/refactor "):].strip()
    from src.tools.builders import detect_language_from_file
    lang = detect_language_from_file(path) or "python"
    code = open(path,"r",encoding="utf-8").read()
    rc,out,err = execute_tool_call({"name":"refactor","args":{"code":code,"lang":lang}})
    # Apply directly
    from src.tools.patch import apply_unified_diff
    diff = apply_unified_diff(path, str(out))
    show_table("refactor", [("lang",lang),("diff",diff[:4000])]); continue
if q.startswith("/docgen "):
    path = q[len("/docgen "):].strip()
    from src.tools.builders import detect_language_from_file
    lang = detect_language_from_file(path) or "python"
    code = open(path,"r",encoding="utf-8").read()
    rc,out,err = execute_tool_call({"name":"docgen","args":{"code":code,"lang":lang}})
    out_path = path + ".docs.md"
    open(out_path,"w",encoding="utf-8").write(str(out))
    show_table("docgen", [("lang",lang),("output",out_path)]); continue
if q.startswith("/dockerize "):
    lang = q.split()[1] if len(q.split())>1 else "python"
    rc,out,err = execute_tool_call({"name":"dockerize","args":{"path":str(APP_DIR),"lang":lang}})
    show_table("dockerize", [("rc",str(rc)),("stdout",str(out)[:4000]),("stderr",str(err))]); continue
if q.strip()=="/deploy local":
    from src.tools.exec import run_command
    rc,out,err = run_command("docker compose up -d", cwd=str(APP_DIR))
    show_table("deploy", [("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); continue
if q.strip()=="/audit":
    rc,out,err = execute_tool_call({"name":"audit","args":{}})
    show_table("audit", [("rc",str(rc)),("details",str(out)[:4000])]); continue
if q.startswith("/setup lang "):
    lang = q.split()[2] if len(q.split())>2 else ""
    rc,out,err = execute_tool_call({"name":"setup_lang","args":{"lang":lang}})
    console.print(Markdown(f"```powershell\n{out}\n```")); continue
if q.startswith("/auto "):
    goal = q[len("/auto "):].strip()
    console.print(Markdown(f"**Plan for:** {goal}\n1) Scaffold\n2) Implement\n3) Test\n4) Dockerize\n5) Run"))
    # Minimal orchestrator
    # Step 1: suggest scaffold via AI
    resp = handle_text(f"Plan steps to achieve: {goal}. Return a list of commands and tool calls in tool blocks.", cfg.data, stream=True)
    final = stream_to_console(resp)
    console.print(Markdown("**Review the plan above. Confirm by re-running specific steps or paste edits.**")); continue

                console.print(Markdown(HELP)); continue
            if q.startswith("/run "):
                cmd = q[len("/run "):]
                from src.tools.exec import run_command
                rc, out, err = run_command(cmd)
                show_table("/run result", [("rc", str(rc)), ("stdout", out[:4000]), ("stderr", err[:4000])]); continue
            if q.startswith("/write "):
                path = q[len("/write "):].strip()
                content = console.input("[dim]Paste content, then Enter. End with a single '.' on a line[/dim]\n")
                lines = []
                while True:
                    if content == ".": break
                    lines.append(content)
                    content = console.input("")
                from src.tools.fs import write_text
                p = write_text(path, "\n".join(lines))
                console.print(f"Wrote: {p}"); continue
            if q.startswith("/read "):
                from src.tools.fs import read_text
                p = q[len("/read "):].strip()
                console.print(Markdown(f"```\n{read_text(p)[:6000]}\n```")); continue
            if q.startswith("/scaffold "):
                parts = q.split()
                if len(parts)>=3 and parts[1]=="py":
                    from src.tools.scaffold import python_cli
                    python_cli(parts[2])
                    console.print("Python CLI scaffold created."); continue
                if len(parts)>=3 and parts[1]=="ts":
                    from src.tools.scaffold import node_ts
                    node_ts(parts[2])
                    console.print("Node+TS scaffold created."); continue
                console.print("Usage: /scaffold py <dir> | /scaffold ts <dir>"); continue
            
if q.startswith("/build "):
    parts = q.split()
    lang = parts[1] if len(parts)>1 else ""
    file = parts[2] if len(parts)>2 else ""
    rc,out,err = execute_tool_call({"name":"build","args":{"lang":lang,"file":file,"cwd":str(APP_DIR)}})
    show_table("build", [("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); continue
if q.startswith("/runlang "):
    parts = q.split()
    lang = parts[1] if len(parts)>1 else ""
    file = parts[2] if len(parts)>2 else ""
    rc,out,err = execute_tool_call({"name":"run_lang","args":{"lang":lang,"file":file,"cwd":str(APP_DIR)}})
    show_table("run", [("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); continue
if q.startswith("/pkg "):
    parts = q.split()
    if len(parts)>=4 and parts[1]=="install":
        rc,out,err = execute_tool_call({"name":"pkg_install","args":{"lang":parts[2],"dep":parts[3],"cwd":str(APP_DIR)}})
        show_table("pkg install", [("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); continue
    if len(parts)>=4 and parts[1]=="search":
        rc,out,err = execute_tool_call({"name":"pkg_search","args":{"lang":parts[2],"dep":parts[3],"cwd":str(APP_DIR)}})
        show_table("pkg search", [("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); continue
    console.print("Usage: /pkg install <lang> <dep> | /pkg search <lang> <dep>"); continue
if q.startswith("/compile "):
                lang = q.split()[1] if len(q.split())>1 else ""
                from src.tools import build as B
                cwd = str(APP_DIR)
                if lang=="python":
                    B.ensure_python_venv(cwd); rc,out,err = B.python_run(cwd, "main.py"); show_table("python run",[("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); continue
                if lang=="node":
                    rc,out,err = B.node_install(cwd); show_table("npm install",[("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); rc,out,err = B.node_build(cwd); show_table("npm build",[("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); continue
                if lang=="rust":
                    rc,out,err = B.rust_build(cwd); show_table("cargo build",[("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); continue
                if lang=="go":
                    rc,out,err = B.go_build(cwd); show_table("go build",[("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); continue
                if lang=="c":
                    rc,out,err = B.c_build(cwd, "main.c"); show_table("gcc",[("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); continue
                if lang=="cpp":
                    rc,out,err = B.cpp_build(cwd, "main.cpp"); show_table("g++",[("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); continue
                if lang=="java":
                    rc,out,err = B.java_build(cwd, "Main.java"); show_table("javac",[("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])]); continue
                console.print("Supported: python, node, rust, go, c, cpp, java"); continue
            if q.startswith("/setup "):
                sub = q.split()[1] if len(q.split())>1 else ""
                from src.tools.windows_bootstrap import powershell_install_choco, powershell_install_wsl_ubuntu, powershell_dev_tools
                if sub=="wsl":
                    console.print(Markdown(f"```powershell\n{powershell_install_wsl_ubuntu()}\n```")); continue
                if sub=="choco":
                    console.print(Markdown(f"```powershell\n{powershell_install_choco()}\n```")); continue
                if sub=="devtools":
                    console.print(Markdown(f"```powershell\n{powershell_dev_tools()}\n```")); continue
                console.print("Usage: /setup wsl | /setup choco | /setup devtools"); continue

            # Default: chat with tool-calling support
            resp = handle_text(q, cfg.data, stream=True)
            if hasattr(resp, '__iter__') and not isinstance(resp, (str, bytes)):
                final = stream_to_console(resp)
                console.print()
            else:
                # After full text is printed, run any tool-calls
                text = str(resp)
                console.print(Markdown(text))
                for c in find_tool_calls(text):
                    rc, out, err = execute_tool_call(c)
                    show_table("tool result", [("rc",str(rc)),("stdout",out[:4000]),("stderr",err[:4000])])
        except KeyboardInterrupt:
            console.print("\n👋 Bye!"); sys.exit(0)

if __name__ == "__main__":
    main()
