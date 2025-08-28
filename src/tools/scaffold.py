
from .fs import write_text
from textwrap import dedent
import os, pathlib

def python_cli(path: str, name: str="app"):
    main_py = dedent('''
    import argparse

    def main():
        p = argparse.ArgumentParser()
        p.add_argument("--name", default="world")
        a = p.parse_args()
        print(f"Hello, {a.name}!")

    if __name__ == "__main__":
        main()
    ''').strip()
    req = "argparse\n"
    write_text(os.path.join(path, f"{name}.py"), main_py)
    write_text(os.path.join(path, "requirements.txt"), req)
    return path

def node_ts(path: str, name: str="app"):
    pkg = dedent(f'''
    {{
      "name": "{name}",
      "version": "0.1.0",
      "scripts": {{"build":"tsc","start":"node dist/index.js"}},
      "devDependencies": {{"typescript":"^5"}}
    }}
    ''').strip()
    tsconfig = dedent('''
    {
      "compilerOptions": {"target":"ES2020","module":"commonjs","outDir":"dist","strict":true}
    }
    ''').strip()
    index_ts = 'console.log("Hello, world");\n'
    write_text(os.path.join(path, "package.json"), pkg)
    write_text(os.path.join(path, "tsconfig.json"), tsconfig)
    write_text(os.path.join(path, "src/index.ts"), index_ts)
    return path
