import csv, hashlib, shutil, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path("Shared")
QUARANTINE = ROOT / "_duplicates"

def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(chunk):
            h.update(block)
    return h.hexdigest()

by_size = defaultdict(list)
for p in ROOT.rglob("*"):
    if p.is_file() and QUARANTINE not in p.parents:
        by_size[p.stat().st_size].append(p)

groups = []
for size, paths in by_size.items():
    if len(paths) < 2:
        continue
    by_hash = defaultdict(list)
    for p in paths:
        by_hash[sha256(p)].append(p)
    groups += [g for g in by_hash.values() if len(g) > 1]

wasted = sum(g[0].stat().st_size * (len(g) - 1) for g in groups)
print(f"{len(groups)} groups of identical files, {wasted / 1e6:.1f} MB wasted")
for g in groups[:4]:
    print("  same content:", " | ".join(str(p.relative_to(ROOT)) for p in g))

if "--move" in sys.argv:
    with open("duplicates_log.csv", "w", newline="") as log:
        writer = csv.writer(log)
        for g in groups:
            keep, *extra = sorted(g, key=lambda p: (len(str(p)), str(p)))
            for p in extra:
                dest = QUARANTINE / p.relative_to(ROOT)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(p, dest)
                writer.writerow([str(keep), str(p), str(dest)])
    print(f"Moved duplicates to {QUARANTINE}/ (nothing deleted)")
    print("Log: duplicates_log.csv")
