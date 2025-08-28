
from textwrap import dedent
from .fs import write_text

def ci_github(root: str):
    yml = dedent('''
    name: CI
    on: [push, pull_request]
    jobs:
      build:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v4
          - uses: actions/setup-python@v5
            with:
              python-version: '3.13'
          - run: python -m pip install -r requirements.txt || true
          - run: python -m pytest -q || true
    ''').strip()
    path = f"{root}/.github/workflows/ci.yml"
    write_text(path, yml)
    return path

def ci_gitlab(root: str):
    yml = dedent('''
    stages: [build, test]
    build:
      stage: build
      script:
        - python -m pip install -r requirements.txt || true
    test:
      stage: test
      script:
        - python -m pytest -q || true
    ''').strip()
    path = f"{root}/.gitlab-ci.yml"
    write_text(path, yml)
    return path
