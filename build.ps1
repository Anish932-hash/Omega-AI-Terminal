# One-click builder for Jarvis Free API
$ErrorActionPreference = "Stop"
Write-Host "== Jarvis Free API Build =="

# Prefer Python 3.11 if available
$pycmd = "py -3.11"
try { & $pycmd -V | Out-Null; $Python = $pycmd } catch { $Python = "python" }

# Create venv
if (-Not (Test-Path ".\venv")) { & $Python -m venv venv }
. .\venv\Scripts\Activate.ps1

python -m pip install --upgrade pip wheel setuptools
pip install -r requirements.txt

# Build
pyinstaller Jarvis.spec --noconfirm
if (Test-Path ".\dist\Jarvis\Jarvis.exe") {
  Write-Host "Built -> dist\Jarvis\Jarvis.exe"
} else {
  Write-Error "Build failed."
}
