"""Create two synthetic shared folders: src/ (master) and dst/ (copy)."""
import os
import random
import shutil
from pathlib import Path

rng = random.Random(52)
BASE = 1_700_000_000  # fixed timestamp so every run is identical
SRC, DST = Path("src"), Path("dst")
for p in (SRC, DST):
    shutil.rmtree(p, ignore_errors=True)

FOLDERS = {"reports": "report", "invoices": "invoice", "photos": "photo"}
WORDS = "alpha beta gamma delta sigma omega north south east west".split()


def body(n_lines):
    lines = [" ".join(rng.choices(WORDS, k=6)) for _ in range(n_lines)]
    return ("\n".join(lines) + "\n").encode()


def write(path, data, mtime):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    os.utime(path, (mtime, mtime))


# 1. Base files exist in both folders, identical (39 files).
names = [f"{folder}/{stem}_{i:02d}.txt"
         for folder, stem in FOLDERS.items() for i in range(1, 14)]
for i, rel in enumerate(names):
    write(SRC / rel, body(rng.randint(20, 60)), BASE + i * 3600)
    (DST / rel).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC / rel, DST / rel)

picks = rng.sample(names, 11)
grown, same_size, touched = picks[:5], picks[5:7], picks[7:11]

# 2. Edited in src: bigger file, newer timestamp.
for rel in grown:
    data = (SRC / rel).read_bytes() + body(5)
    write(SRC / rel, data, BASE + 10 * 86400)

# 3. Edited in src, same byte length, SAME timestamp as before.
for rel in same_size:
    old = (SRC / rel).read_bytes()
    mtime = int((SRC / rel).stat().st_mtime)
    write(SRC / rel, old.replace(b"alpha", b"ALPHA", 1), mtime)

# 4. Only touched: newer timestamp, content unchanged.
for rel in touched:
    os.utime(SRC / rel, (BASE + 20 * 86400,) * 2)

# 5. New files that exist only in src.
for k in range(1, 7):
    write(SRC / f"reports/new_{k:02d}.txt", body(30), BASE + 30 * 86400)

# 6. Files that exist only in dst (someone else added them).
for k in range(1, 4):
    write(DST / f"invoices/extra_{k:02d}.txt", body(15), BASE + 5 * 86400)

n_src = sum(1 for p in SRC.rglob("*") if p.is_file())
n_dst = sum(1 for p in DST.rglob("*") if p.is_file())
print(f"src: {n_src} files, dst: {n_dst} files")
print("Planted: 5 grown, 2 same-size edits, 4 touched, 6 new, 3 dst-only")
