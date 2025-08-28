
import shutil, platform, sys
from .exec import run_command

def audit_env():
    items = {}
    items['os'] = platform.platform()
    items['python'] = sys.version
    for tool in ['git','node','npm','go','rustc','cargo','gcc','g++','javac','docker','docker-compose']:
        path = shutil.which(tool)
        if path:
            rc, out, err = run_command(f"{tool} --version")
            items[tool] = (path, out.strip() or err.strip())
        else:
            items[tool] = None
    return items
