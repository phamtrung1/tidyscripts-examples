"""Finds the newest snapshot that still has a deleted file and restores it."""
import shutil, sys
from pathlib import Path

rel = Path(sys.argv[1])
for snap in sorted((p for p in Path("Backups").glob("*") if p.is_dir()), reverse=True):
    if (snap / rel).exists():
        shutil.copy2(snap / rel, Path("Work") / rel)
        print(f"Restored {rel} from snapshot {snap.name}")
        break
else:
    print(f"{rel} not found in any snapshot")
