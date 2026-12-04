"""Archive files older than 30 days into one zip per month."""
import sys
import zipfile
from datetime import datetime, timedelta
from pathlib import Path

SOURCE = Path("inbox")
ARCHIVE = Path("archive")
TODAY = datetime(2025, 10, 15)
CUTOFF = TODAY - timedelta(days=30)


def plan():
    groups = {}
    for path in sorted(SOURCE.iterdir()):
        modified = datetime.fromtimestamp(path.stat().st_mtime)
        if path.is_file() and modified < CUTOFF:
            groups.setdefault(modified.strftime("%Y-%m"), []).append(path)
    return groups


def archive_month(month, files):
    target = ARCHIVE / f"{month}.zip"
    mode = "a" if target.exists() else "w"
    with zipfile.ZipFile(target, mode, zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            if f.name in zf.namelist():
                raise FileExistsError(f"{f.name} already in {target}")
            zf.write(f, arcname=f.name)
    with zipfile.ZipFile(target) as zf:
        if zf.testzip() is not None:
            raise RuntimeError(f"{target} failed its integrity check")
    for f in files:
        f.unlink()


def main():
    apply = "--apply" in sys.argv
    groups = plan()
    if not groups:
        print("Nothing older than 30 days. Nothing to do.")
        return
    ARCHIVE.mkdir(exist_ok=True)
    done = 0
    for month, files in sorted(groups.items()):
        size = sum(f.stat().st_size for f in files)
        print(f"{month}: {len(files):2d} files, {size / 1024:5.0f} KB")
        if apply:
            archive_month(month, files)
        done += len(files)
    verb = "Archived" if apply else "Would archive"
    print(f"{verb} {done} files into {len(groups)} zips.")
    if not apply:
        print("Dry run only. Add --apply to create the zips.")


if __name__ == "__main__":
    main()
