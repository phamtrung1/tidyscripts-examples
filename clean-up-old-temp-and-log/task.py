"""Delete old temp and log files safely: dry run first, --apply to delete."""
import csv
import sys
import time
from pathlib import Path

DAY = 86400
RULES = [  # (folder, allowed extensions, max age in days)
    ("temp", {".tmp", ".bak", ".cache"}, 14),
    ("logs", {".log", ".gz"}, 30),
]
PROTECTED = ("audit",)  # names starting with this are never deleted


def check_root(root):
    """Refuse to run unless the folder carries our marker file."""
    if not (root / ".cleanup-ok").is_file():
        print(f"Refusing to clean '{root}': no .cleanup-ok marker file")
        return False
    return True


def find_old(root, now):
    """Return (path, size, age_days, folder) for every deletable file."""
    found, skipped = [], {"protected": 0, "symlink": 0}
    for folder, exts, max_days in RULES:
        for p in sorted((root / folder).rglob("*")):
            if p.is_symlink():
                skipped["symlink"] += 1
            elif not p.is_file() or p.suffix.lower() not in exts:
                continue
            elif p.name.startswith(PROTECTED):
                skipped["protected"] += 1
            else:
                age = (now - p.stat().st_mtime) / DAY
                if age > max_days:
                    found.append((p, p.stat().st_size, int(age), folder))
    return found, skipped


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    root = Path(args[0] if args else "workspace")
    apply = "--apply" in sys.argv
    if not check_root(root):
        return
    found, skipped = find_old(root, time.time())
    if not found:
        print("Nothing to delete: every file is inside its age limit.")
        return
    for p, size, age, folder in found[:5]:
        print(f"{str(p.relative_to(root)):<32} {size // 1024:>4} KB {age:>3} d")
    print(f"... {len(found)} files match the rules")
    mb = sum(f[1] for f in found) / 1024 / 1024
    print(f"Skipped: {skipped['protected']} protected, "
          f"{skipped['symlink']} symlink")
    if not apply:
        print(f"DRY RUN: {mb:.1f} MB would be freed. Add --apply to delete.")
        return
    with open("deleted_log.csv", "w", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["path", "size_kb", "age_days", "rule"])
        for p, size, age, folder in found:
            writer.writerow([p.relative_to(root), size // 1024, age, folder])
            fh.flush()
            p.unlink()
    print(f"Deleted {len(found)} files, freed {mb:.1f} MB.")
    print("Log written: deleted_log.csv")


if __name__ == "__main__":
    main()
