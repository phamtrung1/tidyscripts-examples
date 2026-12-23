"""Build a fake server folder with temp files and logs of many ages."""
import os
import random
import shutil
import time
from pathlib import Path

DAY = 86400
rng = random.Random(65)
root = Path("workspace")
shutil.rmtree(root, ignore_errors=True)
now = time.time()


def make(rel, age_days, kb):
    """Create a file of kb kilobytes whose mtime is age_days old."""
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"x" * kb * 1024)
    hours = rng.randint(1, 20) * 3600  # keeps ages off the cutoff
    stamp = now - age_days * DAY - hours
    os.utime(path, (stamp, stamp))


(root).mkdir()
(root / ".cleanup-ok").write_text("this folder may be cleaned\n")

for i in range(40):  # temp files: 1 to 60 days old
    ext = rng.choice([".tmp", ".tmp", ".bak", ".cache"])
    make(f"temp/job_{i:03d}{ext}", rng.randint(1, 60), rng.randint(10, 200))

for d in range(1, 61):  # one app log per day, last 60 days
    make(f"logs/app/app-day{d:02d}.log", d, rng.randint(50, 400))

for w in range(1, 21):  # weekly zipped web logs, 20 weeks
    make(f"logs/web/web-week{w:02d}.log.gz", w * 7, rng.randint(100, 500))

# files that must survive, however old they are
make("logs/audit-2023.log", 700, 300)  # protected by name
make("temp/customer_list.xlsx", 120, 80)  # extension not on the list
make("temp/notes.docx", 90, 40)  # extension not on the list
make("logs/app/app.log", 0, 120)  # today's log, still in use

link = root / "logs" / "latest.log"  # a symlink: never follow it
try:
    link.symlink_to(Path("app") / "app.log")
except OSError:
    pass

count = sum(1 for p in root.rglob("*") if p.is_file() and not p.is_symlink())
print(f"Created {count} files under {root}/")
