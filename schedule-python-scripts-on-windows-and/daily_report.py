"""Daily sales summary, written to run unattended from a scheduler."""
import csv
import logging
import os
import sys
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent      # never trust the start folder
LOCK = BASE / "daily_report.lock"
STALE_AFTER = 2 * 60 * 60                   # seconds

(BASE / "logs").mkdir(exist_ok=True)
file_log = logging.FileHandler(BASE / "logs" / "daily_report.log")
file_log.setFormatter(
    logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
console = logging.StreamHandler(sys.stdout)
console.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
logging.basicConfig(level=logging.INFO, handlers=[file_log, console])
log = logging.getLogger("daily_report")


def take_lock():
    if LOCK.exists():
        age = time.time() - LOCK.stat().st_mtime
        if age < STALE_AFTER:
            return False
        log.warning("removing stale lock (%.0f min old)", age / 60)
        LOCK.unlink()
    try:
        with open(LOCK, "x") as fh:         # "x" fails if it already exists
            fh.write(str(os.getpid()))
    except FileExistsError:
        return False
    return True


def summarize(inbox):
    files = sorted(inbox.glob("*.csv"))
    if not files:
        raise FileNotFoundError(f"no CSV files in {inbox.name}/")
    totals, rows = {}, 0
    for f in files:
        with open(f, newline="") as fh:
            for r in csv.DictReader(fh):
                amount = int(r["qty"]) * float(r["unit_price"])
                totals[r["region"]] = totals.get(r["region"], 0) + amount
                rows += 1
    return files, rows, totals


def main():
    inbox = BASE / (sys.argv[1] if len(sys.argv) > 1 else "inbox")
    if not take_lock():
        log.info("another run is still in progress, skipping")
        return 0
    try:
        files, rows, totals = summarize(inbox)
        out = BASE / "reports" / "regional_summary.csv"
        out.parent.mkdir(exist_ok=True)
        with open(out, "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["region", "revenue"])
            for region, value in sorted(totals.items()):
                w.writerow([region, f"{value:.2f}"])
        log.info("read %d orders from %d files", rows, len(files))
        log.info("revenue %.2f -> %s", sum(totals.values()),
                 out.relative_to(BASE).as_posix())
        return 0
    except Exception as exc:
        log.error("run failed: %s: %s", type(exc).__name__, exc)
        return 1
    finally:
        if LOCK.exists() and LOCK.read_text() == str(os.getpid()):
            LOCK.unlink()


if __name__ == "__main__":
    sys.exit(main())
