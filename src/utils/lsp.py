
import subprocess, threading, json, queue, os, shutil

class LSPClient:
    def __init__(self, cmd):
        self.cmd = cmd
        self.proc = None
        self.inq = queue.Queue()
        self.outq = queue.Queue()
        self.t = None
        self.seq = 0
        self.ready = False

    def start(self, cwd=None):
        if shutil.which(self.cmd[0]) is None:
            raise RuntimeError(f"LSP server not found: {self.cmd[0]}")
        self.proc = subprocess.Popen(self.cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=cwd)
        self.t = threading.Thread(target=self._reader, daemon=True); self.t.start()

    def _reader(self):
        f = self.proc.stdout
        while True:
            header = b""
            while b"\r\n\r\n" not in header:
                chunk = f.readline()
                if not chunk: return
                header += chunk
            try:
                for line in header.split(b"\r\n"):
                    if line.lower().startswith(b"content-length"):
                        length = int(line.split(b":")[1])
                        break
                body = f.read(length)
                msg = json.loads(body.decode("utf-8"))
                self.outq.put(msg)
            except Exception:
                continue

    def send(self, payload: dict):
        self.seq += 1
        data = json.dumps(payload).encode("utf-8")
        header = f"Content-Length: {len(data)}\r\n\r\n".encode("utf-8")
        self.proc.stdin.write(header + data); self.proc.stdin.flush()

    def stop(self):
        try:
            self.proc.terminate()
        except Exception:
            pass
