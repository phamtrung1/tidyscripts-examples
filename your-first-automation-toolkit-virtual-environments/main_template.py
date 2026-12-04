import logging
import sys
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
INPUT, OUTPUT, LOGS = BASE / "input", BASE / "output", BASE / "logs"
REQUIRED = {"date", "region", "amount"}
log = logging.getLogger("weekly-sales")


def setup_logging():
    LOGS.mkdir(exist_ok=True)
    to_file = logging.FileHandler(LOGS / "run.log", encoding="utf-8")
    to_file.setFormatter(logging.Formatter(
        "%(asctime)s %(levelname)-7s %(message)s", "%Y-%m-%d %H:%M:%S"))
    to_screen = logging.StreamHandler(sys.stdout)
    to_screen.setFormatter(logging.Formatter("%(levelname)-7s %(message)s"))
    log.addHandler(to_file)
    log.addHandler(to_screen)
    log.setLevel(logging.INFO)


def load(path):
    df = pd.read_csv(path)
    log.debug("%s columns: %s", path.name, list(df.columns))
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"missing {sorted(missing)}")
    amount = pd.to_numeric(df["amount"], errors="coerce")
    bad = int(amount.isna().sum())
    if bad:
        log.warning("%s: %d rows dropped, bad amount", path.name, bad)
    return df.assign(amount=amount).dropna(subset=["amount"])


def main():
    setup_logging()
    files = sorted(INPUT.glob("*.csv"))
    log.info("Run started: %d files in input/", len(files))
    frames, failed = [], 0
    for path in files:
        try:
            df = load(path)
        except Exception as exc:
            failed += 1
            log.error("%s: file skipped, %s", path.name, exc)
            continue
        log.info("%s: %d rows loaded", path.name, len(df))
        frames.append(df)
    if not frames:
        log.critical("No usable files, nothing written")
        return 1
    data = pd.concat(frames)
    summary = data.groupby("region")["amount"].sum().round(2)
    OUTPUT.mkdir(exist_ok=True)
    summary.to_excel(OUTPUT / "summary.xlsx")
    log.info("Wrote output/summary.xlsx: %d rows, total %.2f",
             len(data), data["amount"].sum())
    log.info("Run finished with %d skipped file(s)", failed)
    return 0


if __name__ == "__main__":
    sys.exit(main())
