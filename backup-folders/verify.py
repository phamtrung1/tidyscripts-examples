"""Checks the newest snapshot byte-for-byte against the source folder."""
import hashlib
from pathlib import Path

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

snap = sorted(p for p in Path("Backups").glob("*") if p.is_dir())[-1]
src_files = {p.relative_to("Work"): p for p in Path("Work").rglob("*") if p.is_file()}
bad = [rel for rel, p in src_files.items() if not (snap / rel).exists() or digest(snap / rel) != digest(p)]
print(f"Verified {len(src_files) - len(bad)}/{len(src_files)} files in {snap.name}")
print("BACKUP OK" if not bad else f"PROBLEMS: {bad}")
