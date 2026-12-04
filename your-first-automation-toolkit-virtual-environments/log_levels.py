"""Lists the standard logging levels and which ones an INFO logger keeps."""
import csv
import logging

USE = {
    "DEBUG": "details you only need while fixing something",
    "INFO": "normal progress: started, loaded, saved",
    "WARNING": "something odd, but the run continued",
    "ERROR": "a step failed, e.g. a file was skipped",
    "CRITICAL": "the run cannot continue at all",
}

log = logging.getLogger("demo")
log.setLevel(logging.INFO)
rows = []
for name, use in USE.items():
    number = logging.getLevelName(name)
    kept = "yes" if log.isEnabledFor(number) else "no"
    rows.append([name, number, kept, use])
    print(f"{name:9} {number:>2}  kept at INFO: {kept:3}  {use}")

with open("levels.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Level", "Number", "Kept at INFO", "Use it for"])
    writer.writerows(rows)
