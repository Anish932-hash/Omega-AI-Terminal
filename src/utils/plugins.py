
import importlib.util, pathlib, sys

def load_plugins(root: str='.'):
    plug_dir = pathlib.Path(root)/'.jarvis'/'plugins'
    if not plug_dir.exists(): return []
    loaded = []
    for p in plug_dir.glob('*.py'):
        spec = importlib.util.spec_from_file_location(p.stem, str(p))
        if not spec or not spec.loader: continue
        mod = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(mod)  # type: ignore
            loaded.append(mod)
        except Exception as e:
            pass
    return loaded
