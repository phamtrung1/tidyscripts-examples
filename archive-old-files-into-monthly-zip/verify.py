"""Report what is in the archive folder and what is left in the inbox."""
import zipfile
from pathlib import Path

ARCHIVE = Path("archive")
SOURCE = Path("inbox")


def main():
    zips = sorted(ARCHIVE.glob("*.zip")) if ARCHIVE.exists() else []
    packed = stored = 0
    for z in zips:
        with zipfile.ZipFile(z) as zf:
            infos = zf.infolist()
            raw = sum(i.file_size for i in infos)
            disk = z.stat().st_size
            packed += disk
            stored += raw
            print(f"{z.name}: {len(infos):2d} files, "
                  f"{raw / 1024:5.0f} KB -> {disk / 1024:5.0f} KB")
    left = len([p for p in SOURCE.iterdir() if p.is_file()])
    print(f"Zips: {len(zips)}, still in inbox: {left} files")
    if stored:
        print(f"Space used: {stored / 1024:.0f} KB -> "
              f"{packed / 1024:.0f} KB "
              f"({100 - packed * 100 / stored:.0f}% smaller)")


if __name__ == "__main__":
    main()
