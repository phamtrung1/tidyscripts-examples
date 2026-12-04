"""Writes requirements.txt with the exact versions this project uses."""
from importlib.metadata import version
from pathlib import Path

PACKAGES = ["pandas", "openpyxl"]

lines = [f"{name}=={version(name)}" for name in PACKAGES]
Path("requirements.txt").write_text("\n".join(lines) + "\n")

print("Wrote requirements.txt:")
for line in lines:
    print(f"  {line}")
print("Rebuild on another PC: pip install -r requirements.txt")
