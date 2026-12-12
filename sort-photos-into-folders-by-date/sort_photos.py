import csv
import sys
from datetime import datetime
from pathlib import Path

from PIL import Image

SOURCE = Path("Photos")
SUFFIXES = {".jpg", ".jpeg", ".png"}
EXIF_IFD, DATETIME_ORIGINAL, DATETIME = 0x8769, 0x9003, 0x0132


def taken(path):
    """Return the EXIF capture time, or None if the file has none."""
    with Image.open(path) as img:
        exif = img.getexif()
        raw = (exif.get_ifd(EXIF_IFD).get(DATETIME_ORIGINAL)
               or exif.get(DATETIME))
    try:
        return datetime.strptime(raw, "%Y:%m:%d %H:%M:%S")
    except (TypeError, ValueError):
        return None


def free_name(target):
    candidate, n = target, 1
    while candidate.exists():
        candidate = target.with_name(f"{target.stem}-{n}{target.suffix}")
        n += 1
    return candidate


def main():
    apply = "--apply" in sys.argv
    moves, no_date, wrong = [], 0, 0
    files = [p for p in SOURCE.rglob("*") if p.suffix.lower() in SUFFIXES]
    for f in sorted(files):
        when = taken(f)
        if when is None:
            no_date += 1
            dest = SOURCE / "No date" / f.name
        else:
            dest = SOURCE / f"{when:%Y}" / f"{when:%Y-%m}" / f.name
            modified = datetime.fromtimestamp(f.stat().st_mtime)
            wrong += modified.strftime("%Y-%m") != when.strftime("%Y-%m")
        moves.append((f, dest, when))

    for f, dest, when in moves[:4]:
        stamp = f"{when:%Y-%m-%d}" if when else "no EXIF date"
        print(f"{f.name:<20}{stamp:<14}-> {dest.relative_to(SOURCE).parent}")
    print(f"... {len(moves)} photos, {len(moves) - no_date} dated by EXIF, "
          f"{no_date} without a date")
    print(f"File modified date would put {wrong} of them in the wrong month")

    if not apply:
        print("Dry run: nothing moved. Add --apply to move the files.")
        return
    with open("moves_log.csv", "w", newline="") as log:
        writer = csv.writer(log)
        for f, dest, _ in moves:
            dest.parent.mkdir(parents=True, exist_ok=True)
            final = free_name(dest)
            f.rename(final)
            writer.writerow([str(f), str(final)])
    print(f"Moved {len(moves)} photos. Undo log: moves_log.csv")


if __name__ == "__main__":
    main()
