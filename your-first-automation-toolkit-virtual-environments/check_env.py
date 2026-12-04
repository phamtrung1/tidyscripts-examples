"""Answers three questions: which Python, which environment, which packages."""
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

in_venv = sys.prefix != sys.base_prefix
print(f"Python version:         {sys.version.split()[0]}")
print(f"Inside a virtual env:   {in_venv}")
print(f"Environment folder:     {Path(sys.prefix).name}")

for package in ["pandas", "openpyxl"]:
    try:
        print(f"{package + ':':23} {version(package)}")
    except PackageNotFoundError:
        print(f"{package + ':':23} not installed")
