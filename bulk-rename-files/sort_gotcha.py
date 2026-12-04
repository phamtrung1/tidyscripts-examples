import re
from pathlib import Path

scans = [p.name for p in Path("inbox").glob("Scan *")]
print("sorted():        ", sorted(scans))

def natural(name):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", name)]

print("natural order:   ", sorted(scans, key=natural))
