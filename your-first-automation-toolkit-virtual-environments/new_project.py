"""Creates a new automation project with the same layout every time.

Usage: python new_project.py weekly-sales
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FOLDERS = ["input", "output", "logs"]
GITIGNORE = ".venv/\noutput/\nlogs/\n"
README = """# {name}

1. python -m venv .venv
2. Activate it, then: pip install -r requirements.txt
3. Put files in input/ and run: python main.py
Results go to output/, run history to logs/run.log
"""

root = Path(sys.argv[1])
if root.exists():
    sys.exit(f"{root}/ already exists - nothing was changed")

for folder in FOLDERS:
    (root / folder).mkdir(parents=True)
shutil.copy(HERE / "main_template.py", root / "main.py")
shutil.copy(HERE / "requirements.txt", root / "requirements.txt")
(root / "README.md").write_text(README.format(name=root.name))
(root / ".gitignore").write_text(GITIGNORE)

print(f"{root.name}/")
items = sorted(root.iterdir(), key=lambda p: (p.is_file(), p.name))
for i, item in enumerate(items):
    branch = "└──" if i == len(items) - 1 else "├──"
    print(f"{branch} {item.name}{'/' if item.is_dir() else ''}")
