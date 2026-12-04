import hashlib, shutil, sys
from datetime import datetime
from pathlib import Path

SOURCE, DEST, KEEP = Path("Work"), Path("Backups"), 3

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def latest_snapshot():
    snaps = sorted(p for p in DEST.glob("*") if p.is_dir())
    return snaps[-1] if snaps else None

default = datetime.now().strftime("%Y-%m-%d_%H%M")
stamp = sys.argv[1] if len(sys.argv) > 1 else default
previous, target = latest_snapshot(), DEST / stamp
copied = linked = 0
for src in sorted(p for p in SOURCE.rglob("*") if p.is_file()):
    rel = src.relative_to(SOURCE)
    dst = target / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    old = previous / rel if previous else None
    if old and old.exists() and digest(old) == digest(src):
        dst.hardlink_to(old)
        linked += 1
    else:
        shutil.copy2(src, dst)
        copied += 1
print(f"Snapshot {stamp}: {copied} copied, {linked} unchanged (hard-linked)")

for old in sorted(p for p in DEST.glob("*") if p.is_dir())[:-KEEP]:
    shutil.rmtree(old)
    print(f"Removed old snapshot {old.name} (keeping last {KEEP})")
