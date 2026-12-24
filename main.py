#!/usr/bin/env python3
# main python file

import os
import subprocess

def run_powershell(command: str):
    try:
        subprocess.run(
            ["powershell.exe", "-File", command],
            text=True,
            check=True
        )
    except subprocess.CalledProcessError as e:
        print(f"PowerShell error (Exit Code {e.returncode}):")

def run_bash(command: str):
    try:
        # Convert CRLF (\r\n) to LF (\n) if OS isn't Windows
        with open(command, "rb") as f:
            content = f.read().replace(b"\r\n", b"\n")
        with open(command, "wb") as f:
            f.write(content)

        subprocess.run(
            ["bash", command],
            text=True,
            check=True
        )
    except subprocess.CalledProcessError as e:
        print(f"Bash error (Exit Code {e.returncode}):")

def main():
    if os.name == "nt":  # Windows
        run_powershell(r".\fuckIsrael.ps1")
    else:  # Linux / macOS
        run_bash("fuckIsrael.sh")

if __name__ == "__main__":
    main()
