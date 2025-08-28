import json, pathlib

class ConfigManager:
    def __init__(self, path):
        self.path = pathlib.Path(path)
        self.data = {}
        if self.path.exists():
            try:
                self.data = json.loads(self.path.read_text(encoding="utf-8"))
            except Exception:
                self.data = {}
    def ensure_keys_interactive(self, keys):
        missing = [k for k in keys if not self.data.get(k)]
        if not missing: return
        try:
            import tkinter as tk
            from tkinter import simpledialog, messagebox
            root = tk.Tk(); root.withdraw()
            for k in missing:
                val = simpledialog.askstring("Jarvis Setup", f"Enter {k} (optional):")
                if val: self.data[k]=val
            self.path.write_text(json.dumps(self.data, indent=2), encoding="utf-8")
            messagebox.showinfo("Jarvis", "Saved to config.json")
        except Exception:
            print("== Jarvis setup (CLI) ==")
            for k in missing:
                val = input(f"Enter {k} (optional): ").strip()
                if val: self.data[k]=val
            self.path.write_text(json.dumps(self.data, indent=2), encoding="utf-8")
