#!/usr/bin/env python3
# main python file

import os
import subprocess

def run_powershell(command: str):
    try:
        result = subprocess.run(
            ["powershell.exe", "-Command", command],
            capture_output=True,
            text=True,
            check=True
        )
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"PowerShell error (Exit Code {e.returncode}):")
        print(e.stderr)

def run_bash(command: str):
    try:
        result = subprocess.run(
            ["bash", "-c", command],
            capture_output=True,
            text=True,
            check=True
        )
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Bash error (Exit Code {e.returncode}):")
        print(e.stderr)

def main():
    if os.name == "nt":  # Windows
        run_powershell(r".\fuckIsrael.ps1")
    else:  # Linux / macOS
        run_bash("bash fuckIsrael.sh")

if __name__ == "__main__":
    main()