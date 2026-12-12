import csv
from pathlib import Path

rows = list(csv.reader(open("moves_log.csv")))
for original, final in reversed(rows):
    Path(final).rename(original)
root = Path("Photos")
for d in sorted((p for p in root.rglob("*") if p.is_dir()),
                key=lambda p: len(p.parts), reverse=True):
    if d.name != "phone_backup" and not any(d.iterdir()):
        d.rmdir()
print(f"Restored {len(rows)} photos to their original places")
