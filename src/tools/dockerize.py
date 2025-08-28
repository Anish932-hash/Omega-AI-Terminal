
from textwrap import dedent
from .fs import write_text

BASES = {
  "python": ("python:3.13-slim", "RUN pip install -r requirements.txt\nCMD [\"python\", \"app.py\"]"),
  "node": ("node:22-alpine", "RUN npm ci\nCMD [\"npm\", \"start\"]"),
  "rust": ("rust:1-alpine", "RUN cargo build --release\nCMD [\"./target/release/app\"]"),
  "go": ("golang:1.22-alpine", "RUN go build -o app .\nCMD [\"./app\"]"),
}

def dockerize(path: str, lang: str, app_file: str="app.py") -> str:
    base, extra = BASES.get(lang, ("ubuntu:22.04", "CMD [\"/bin/bash\"]"))
    dockerfile = dedent(f"""
    FROM {base}
    WORKDIR /app
    COPY . .
    {extra}
    """).strip()
    write_text(f"{path}/Dockerfile", dockerfile)
    compose = dedent("""
    services:
      app:
        build: .
        ports:
          - "8080:8080"
    """).strip()
    write_text(f"{path}/docker-compose.yml", compose)
    return dockerfile
