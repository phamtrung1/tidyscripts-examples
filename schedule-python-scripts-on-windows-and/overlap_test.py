"""Shows the lock file: a second run skips, a stale lock is cleared."""
import os
import subprocess
import sys
import time
from pathlib import Path

base = Path(__file__).resolve().parent
lock = base / "daily_report.lock"
job = [sys.executable, str(base / "daily_report.py")]


def run(label):
    p = subprocess.run(job, capture_output=True, text=True)
    print(f"--- {label} (exit {p.returncode})")
    print("  " + p.stdout.strip().replace("\n", "\n  "))


lock.write_text("12345")                    # a run that is still going
run("lock created just now")
three_hours_ago = time.time() - 3 * 3600
os.utime(lock, (three_hours_ago, three_hours_ago))
run("lock is 3 hours old (crashed run)")
print("lock left behind afterwards:", lock.exists())
