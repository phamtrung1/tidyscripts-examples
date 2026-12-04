import csv, sys
from datetime import datetime
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".svg", ".heic"},
    "Documents": {".pdf", ".docx", ".txt", ".pptx"},
    "Spreadsheets": {".xlsx", ".csv"},
    "Archives": {".zip", ".rar", ".7z"},
    "Installers": {".dmg", ".exe", ".pkg"},
    "Media": {".mp3", ".mp4", ".mov"},
}

def category(path):
    ext = path.suffix.lower()
    for name, exts in CATEGORIES.items():
        if ext in exts:
            return name
    return "Other"

def free_name(target):
    candidate, n = target, 1
    while candidate.exists():
        candidate = target.with_name(f"{target.stem}-{n}{target.suffix}")
        n += 1
    return candidate

def main():
    source = Path("Downloads")
    apply = "--apply" in sys.argv
    moves = []
    for f in sorted(p for p in source.iterdir() if p.is_file()):
        month = datetime.fromtimestamp(f.stat().st_mtime).strftime("%Y-%m")
        dest = source / category(f) / month / f.name
        moves.append((f, dest))

    for f, dest in moves[:6]:
        print(f"{f.name:<36} -> {dest.relative_to(source)}")
    mode = "" if apply else " (dry run, nothing moved)"
    print(f"... {len(moves)} files planned{mode}")

    if apply:
        with open("moves_log.csv", "w", newline="") as log:
            writer = csv.writer(log)
            for f, dest in moves:
                dest.parent.mkdir(parents=True, exist_ok=True)
                final = free_name(dest)
                f.rename(final)
                writer.writerow([str(f), str(final)])
        print(f"Moved {len(moves)} files. Undo log: moves_log.csv")

if __name__ == "__main__":
    main()
