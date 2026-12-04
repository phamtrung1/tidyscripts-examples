import csv
from pathlib import Path

rows = list(csv.reader(open("moves_log.csv")))
for original, moved in reversed(rows):
    Path(moved).rename(original)
for folder in sorted(Path("Downloads").rglob("*"), reverse=True):
    if folder.is_dir() and not any(folder.iterdir()):
        folder.rmdir()
print(f"Restored {len(rows)} files to their original names and places")
