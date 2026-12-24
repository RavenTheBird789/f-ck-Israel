# f-ck-Israel
ASCII Art spelling out "F*CK ISRAEL" vertically. Because F*CK ISRAEL!

Requirements:
1. Ensure the latest version of python in installed in your terminal (python 3.9+)
2. Ensure that either bash or PowerShell are installed (depending on your OS)
3. Ensure the Write-Figlet PowerShell module is installed (Windows only)

Installation & setup

```bash
git clone [https://github.com/RavenTheBird789/f-ck-Israel](https://github.com/RavenTheBird789/f-ck-Israel)
cd f-ck-Israel
(Optional setup of Virtual Environment steps go here)
Install-Module -Name Write-Figlet -Scope CurrentUser (Windows only)
chmod +x yourScript.sh (macOS/Linux only)
```

Virtual Environment Setup (Optional, but reccomended)

```bash
python3 -m venv env
source env/bin/activate (For macOS/Linux)
env\Scripts\activate (For Windows)
```

To run

```bash
python3 main.py
```

Optional shortcut

```bash
alias main="python3 main.py"
```
