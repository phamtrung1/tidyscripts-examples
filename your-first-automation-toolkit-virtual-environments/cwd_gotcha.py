"""Why Path("input") breaks when a script is started from another folder."""
import os
from pathlib import Path

project = Path("weekly-sales").resolve()  # stands in for BASE in main.py

for start, label in [(project, "inside weekly-sales/"),
                     (project.parent, "from its parent folder")]:
    os.chdir(start)
    naive = Path("input").exists()
    safe = (project / "input").exists()
    print(f"Started {label:23} Path('input'): {str(naive):5}  "
          f"BASE / 'input': {safe}")
