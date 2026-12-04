"""Compares apparent size vs real disk usage of the snapshots (hard links share storage)."""
import os
from pathlib import Path

seen, real, apparent = set(), 0, 0
for p in Path("Backups").rglob("*"):
    if p.is_file():
        st = p.stat()
        apparent += st.st_size
        if st.st_ino not in seen:
            seen.add(st.st_ino); real += st.st_size
snaps = sorted(d.name for d in Path("Backups").iterdir() if d.is_dir())
print(f"Snapshots: {', '.join(snaps)}")
print(f"Looks like {apparent / 1024:.0f} KB, actually uses {real / 1024:.0f} KB on disk")
