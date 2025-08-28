
from textwrap import dedent

def powershell_install_choco():
    return dedent('''
    Set-ExecutionPolicy Bypass -Scope Process -Force
    [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
    Invoke-Expression ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
    ''').strip()

def powershell_install_wsl_ubuntu():
    return dedent('''
    wsl --install -d Ubuntu
    # After reboot, set default:
    # wsl -s Ubuntu
    ''').strip()

def powershell_dev_tools():
    return dedent('''
    choco install -y git vscode python3 nodejs-lts gitkraken 7zip
    # Optional:
    # choco install -y docker-desktop
    ''').strip()
