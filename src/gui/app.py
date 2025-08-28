
from PySide6 import QtWidgets, QtCore
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextEdit, QLineEdit, QPushButton, QHBoxLayout, QLabel, QFileDialog, QTabWidget
import sys, pathlib, threading
from src.utils.config_manager import ConfigManager
from src.utils.ai_fallback import try_models

APP_DIR = pathlib.Path(__file__).resolve().parents[2]

class Streamer(QtCore.QObject):
    chunk = QtCore.Signal(str)
    done = QtCore.Signal()

    def start(self, chunks):
        def run():
            try:
                for c in chunks:
                    self.chunk.emit(c)
                self.done.emit()
            except Exception:
                self.done.emit()
        threading.Thread(target=run, daemon=True).start()

class TREE3TERMINALGUI(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TREE3TERMINAL Turbo — Ultimate GUI")
        self.resize(1100, 750)
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        # Chat tab
        chat = QWidget(); self.tabs.addTab(chat, "Chat")
        c_layout = QVBoxLayout(chat)

        self.view = QTextEdit(); self.view.setReadOnly(True)
        self.view.setFont(QFont("Consolas", 11))
        c_layout.addWidget(self.view)

        box = QHBoxLayout()
        self.input = QLineEdit(); self.input.setPlaceholderText("Ask anything...")
        send = QPushButton("Send")
        box.addWidget(self.input); box.addWidget(send)
        c_layout.addLayout(box)

        # Status
        self.status = self.statusBar(); self.status.showMessage("Ready")

        # Config
        self.cfg = ConfigManager(APP_DIR / "config.json")
        self.cfg.ensure_keys_interactive(["GROQ_API_KEY","DEEPSEEK_API_KEY","GEMINI_API_KEY","OPENROUTER_API_KEY","TOGETHER_API_KEY","HF_API_KEY"])

        send.clicked.connect(self.on_send)
        self.input.returnPressed.connect(self.on_send)

    @QtCore.Slot()
    def on_send(self):
        q = self.input.text().strip()
        if not q: return
        self.input.clear()
        self.append(f"**You:** {q}\n")
        resp = try_models(q, self.cfg.data, stream=True)
        if hasattr(resp, '__iter__') and not isinstance(resp, (str, bytes)):
            s = Streamer()
            s.chunk.connect(lambda t: self.append(t))
            s.done.connect(lambda: self.append("\n"))
            s.start(resp)
        else:
            self.append(str(resp))

    def append(self, md: str):
        # naive Markdown to HTML replacement (bold/italics/newlines); for richer MD, add 'markdown' package
        html = md.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
        html = html.replace("**","<b>").replace("__","<i>").replace("
","<br>")
        self.view.moveCursor(self.view.textCursor().End)
        self.view.insertHtml(html)
        self.view.insertHtml("<br>")

def main():
    app = QApplication(sys.argv)
    w = TREE3TERMINALGUI(); w.show()
    sys.exit(app.exec())


class ToolsTab(QtWidgets.QWidget):
    def __init__(self, parent, cfg):
        super().__init__(parent)
        self.cfg = cfg
        v = QVBoxLayout(self)
        self.audit_btn = QPushButton("Audit Environment")
        self.audit_out = QTextEdit(); self.audit_out.setReadOnly(True)
        v.addWidget(self.audit_btn); v.addWidget(self.audit_out)
        self.audit_btn.clicked.connect(self.on_audit)

    def on_audit(self):
        from src.workflows.agent import execute_tool_call
        rc,out,err = execute_tool_call({"name":"audit","args":{}})
        self.audit_out.setPlainText(str(out))

class MemoryTab(QtWidgets.QWidget):
    def __init__(self, parent, cfg):
        super().__init__(parent)
        self.cfg = cfg
        v = QVBoxLayout(self)
        self.note = QLineEdit(); self.note.setPlaceholderText("Write a note and click Remember")
        self.btn_rem = QPushButton("Remember")
        self.btn_list = QPushButton("List")
        self.out = QTextEdit(); self.out.setReadOnly(True)
        h = QHBoxLayout(); h.addWidget(self.note); h.addWidget(self.btn_rem); h.addWidget(self.btn_list)
        v.addLayout(h); v.addWidget(self.out)
        self.btn_rem.clicked.connect(self.on_rem)
        self.btn_list.clicked.connect(self.on_list)

    def on_rem(self):
        from src.workflows.agent import execute_tool_call
        txt = self.note.text().strip()
        if not txt: return
        rc,out,err = execute_tool_call({"name":"remember","args":{"text":txt,"db":"jarvis.db"}})
        self.note.clear(); self.on_list()

    def on_list(self):
        from src.workflows.agent import execute_tool_call
        rc,out,err = execute_tool_call({"name":"mem_list","args":{"db":"jarvis.db"}})
        self.out.setPlainText(str(out))

# Hook into main GUI
old_init = TREE3TERMINALGUI.__init__
def new_init(self):
    old_init(self)
    # Add Memory and Tools tabs
    self.mem_tab = MemoryTab(self, self.cfg)
    self.tools_tab = ToolsTab(self, self.cfg)
    self.tabs.addTab(self.mem_tab, "Memory")
    self.tabs.addTab(self.tools_tab, "Tools")
TREE3TERMINALGUI.__init__ = new_init


from PySide6.QtWidgets import QSplitter, QListWidget, QFileSystemModel, QTreeView, QPlainTextEdit
from PySide6.QtCore import QProcess, Qt

class FileTree(QtWidgets.QWidget):
    def __init__(self, root):
        super().__init__()
        v = QVBoxLayout(self)
        self.model = QFileSystemModel()
        self.model.setRootPath(str(root))
        self.tree = QTreeView()
        self.tree.setModel(self.model)
        self.tree.setRootIndex(self.model.index(str(root)))
        self.tree.doubleClicked.connect(self.on_open)
        v.addWidget(self.tree)
        self.on_open_callback = None

    def on_open(self, index):
        path = self.model.filePath(index)
        if self.on_open_callback:
            self.on_open_callback(path)

class Editor(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        v = QVBoxLayout(self)
        self.path_label = QLabel("No file open")
        self.edit = QPlainTextEdit()
        self.btns = QHBoxLayout()
        self.save_btn = QPushButton("Save")
        self.refactor_btn = QPushButton("AI Refactor")
        self.doc_btn = QPushButton("AI Docs")
        self.test_btn = QPushButton("AI Tests")
        for b in [self.save_btn, self.refactor_btn, self.doc_btn, self.test_btn]:
            self.btns.addWidget(b)
        v.addWidget(self.path_label); v.addLayout(self.btns); v.addWidget(self.edit)
        self.current_path = None
        self.save_btn.clicked.connect(self.on_save)
        self.refactor_btn.clicked.connect(self.on_refactor)
        self.doc_btn.clicked.connect(self.on_doc)
        self.test_btn.clicked.connect(self.on_test)

    def load(self, path):
        try:
            txt = open(path, "r", encoding="utf-8").read()
            self.edit.setPlainText(txt)
            self.current_path = path
            self.path_label.setText(path)
        except Exception as e:
            self.path_label.setText(f"Error: {e}")

    def on_save(self):
        if not self.current_path: return
        open(self.current_path,"w",encoding="utf-8").write(self.edit.toPlainText())

    def _ai(self, tool):
        if not self.current_path: return
        code = self.edit.toPlainText()
        from src.workflows.agent import execute_tool_call
        from src.tools.builders import detect_language_from_file
        lang = detect_language_from_file(self.current_path) or "python"
        rc,out,err = execute_tool_call({"name":tool,"args":{"code":code,"lang":lang}})
        if tool=="refactor" and isinstance(out, str):
            # Replace editor content
            self.edit.setPlainText(out)
        elif tool=="docgen":
            out_path = self.current_path + ".docs.md"
            open(out_path,"w",encoding="utf-8").write(str(out))
        elif tool=="testgen":
            out_path = self.current_path + ".tests.txt"
            open(out_path,"w",encoding="utf-8").write(str(out))

    def on_refactor(self): self._ai("refactor")
    def on_doc(self): self._ai("docgen")
    def on_test(self): self._ai("testgen")

class Terminal(QtWidgets.QWidget):
    def __init__(self, cwd):
        super().__init__()
        v = QVBoxLayout(self)
        self.output = QPlainTextEdit(); self.output.setReadOnly(True)
        h = QHBoxLayout()
        self.input = QLineEdit(); self.input.setPlaceholderText("Enter command...")
        self.run_btn = QPushButton("Run")
        h.addWidget(self.input); h.addWidget(self.run_btn)
        v.addWidget(self.output); v.addLayout(h)
        self.cwd = str(cwd)
        self.run_btn.clicked.connect(self.on_run)

    def on_run(self):
        cmd = self.input.text().strip()
        if not cmd: return
        self.input.clear()
        from src.tools.exec import run_command
        from src.tools.exec import ALLOWLIST
        base = (cmd.split()[0].lower() if cmd else '')
        from src.tools.policy import load_policy
        pol = load_policy(self.cwd)
        need_approval = pol.get('require_approval', True) and base and base not in ALLOWLIST and base not in set([c.lower() for c in pol.get('allowed_commands',[])])
        if need_approval:
            m = QtWidgets.QMessageBox(self)
            m.setWindowTitle('Approval required')
            m.setText(f'Command "{base}" is not allowlisted. Approve?')
            once = m.addButton('Approve once', QtWidgets.QMessageBox.AcceptRole)
            always = m.addButton('Always allow', QtWidgets.QMessageBox.ActionRole)
            deny = m.addButton('Deny', QtWidgets.QMessageBox.RejectRole)
            m.exec()
            if m.clickedButton() is deny:
                self.output.appendPlainText(f"> {cmd}\nDenied by policy\n")
                return
            if m.clickedButton() is always:
                from src.workflows.agent import execute_tool_call
                execute_tool_call({"name":"proj_allow_add","args":{"root":self.cwd, "cmd": base}})
                from src.tools.exec import sandbox_allow
                sandbox_allow(base)
        rc,out,err = run_command(cmd, cwd=self.cwd)
        self.output.appendPlainText(f"> {cmd}\n{out}{err}\n(rc={rc})\n")

# Integrate into main window: left file tree, right editor+terminal below chat
old_init2 = TREE3TERMINALGUI.__init__
def new_init2(self):
    old_init2(self)
    container = QWidget()
    splitter = QSplitter(Qt.Horizontal)
    left = FileTree(pathlib.Path.cwd())
    right = QSplitter(Qt.Vertical)
    self.editor = Editor()
    self.terminal = Terminal(pathlib.Path.cwd())
    right.addWidget(self.editor)
    right.addWidget(self.terminal)
    splitter.addWidget(left)
    splitter.addWidget(right)
    idx = self.tabs.addTab(splitter, "Workspace")
    self.errors_tab = ErrorsTab()
    self.tabs.addTab(self.errors_tab, "Errors")
    left.on_open_callback = self.editor.load

TREE3TERMINALGUI.__init__ = new_init2
