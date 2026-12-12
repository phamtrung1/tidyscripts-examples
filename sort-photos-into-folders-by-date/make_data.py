"""Creates a messy Photos folder with synthetic images (fixed seed)."""
import os
import random
from datetime import datetime, timedelta
from pathlib import Path

from PIL import Image

random.seed(64)
ROOT = Path("Photos")
EXIF_IFD, DATETIME_ORIGINAL, DATETIME = 0x8769, 0x9003, 0x0132
COPY_DAYS = [datetime(2025, 2, 3, 9, 0), datetime(2025, 11, 20, 18, 30)]


def save_jpeg(path, taken):
    """Tiny JPEG with the capture time stored in its EXIF block."""
    img = Image.new("RGB", (64, 48), tuple(random.randrange(40, 220)
                                           for _ in range(3)))
    exif = Image.Exif()
    stamp = taken.strftime("%Y:%m:%d %H:%M:%S")
    exif[DATETIME] = stamp
    exif.get_ifd(EXIF_IFD)[DATETIME_ORIGINAL] = stamp
    img.save(path, exif=exif)


def save_plain(path, fmt):
    """Image without any EXIF (screenshots, chat apps strip it)."""
    Image.new("RGB", (64, 48), (200, 200, 200)).save(path, fmt)


def stamp_file(path):
    """A copy or sync resets the modified time: it says nothing about
    when the photo was taken."""
    day = random.choice(COPY_DAYS)
    os.utime(path, (day.timestamp(), day.timestamp()))


def main():
    (ROOT / "phone_backup").mkdir(parents=True, exist_ok=True)
    start = datetime(2024, 3, 1)
    for i in range(1, 49):
        taken = start + timedelta(days=random.randrange(0, 210),
                                  seconds=random.randrange(28800, 72000))
        save_jpeg(ROOT / f"IMG_{i:04d}.jpg", taken)
    # Camera counters restart: same file name, different photo.
    for name in ("IMG_0001.jpg", "IMG_0002.jpg"):
        taken = start + timedelta(days=random.randrange(0, 210))
        save_jpeg(ROOT / "phone_backup" / name, taken)
    for i in range(1, 7):
        save_plain(ROOT / f"WhatsApp_Image_{i}.jpeg", "JPEG")
    for i in range(1, 5):
        save_plain(ROOT / f"Screenshot_{i}.png", "PNG")
    files = [p for p in ROOT.rglob("*") if p.is_file()]
    for p in files:
        stamp_file(p)
    print(f"Created {len(files)} photos in {ROOT}/")
    print("  50 camera JPEGs with EXIF (2 in a subfolder, same names)")
    print("  6 chat JPEGs and 4 PNG screenshots with no EXIF")
    print("  every file has a modified date of Feb or Nov 2025")


if __name__ == "__main__":
    main()
