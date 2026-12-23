"""Combine every receipt image in a folder into one tidy PDF."""
import csv
import re
import sys
from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "receipts")
OUT = Path("expenses_2025-11.pdf")
EXTS = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tif", ".tiff", ".webp"}
DPI = 150
PAGE = (int(8.5 * DPI), int(11 * DPI))      # US Letter. A4: (1240, 1754)
MARGIN = DPI // 2                           # half an inch


def natural_key(path):
    """receipt_2 before receipt_10, like a human would sort."""
    parts = re.split(r"(\d+)", path.stem.lower())
    return [int(p) if p.isdigit() else p for p in parts]


def to_page(img):
    """Return (Letter-size RGB page, list of fixes applied)."""
    fixes = []
    if img.getexif().get(0x0112, 1) != 1:   # EXIF orientation tag
        fixes.append("rotated")
    img = ImageOps.exif_transpose(img)
    if img.mode in ("RGBA", "LA", "P"):
        rgba = img.convert("RGBA")
        img = Image.new("RGB", rgba.size, "white")
        img.paste(rgba, mask=rgba.getchannel("A"))
        fixes.append("white bg")
    elif img.mode != "RGB":
        img = img.convert("RGB")
    box = (PAGE[0] - 2 * MARGIN, PAGE[1] - 2 * MARGIN)
    if img.width > box[0] or img.height > box[1]:
        img.thumbnail(box, Image.LANCZOS)    # only ever shrinks
        fixes.append("shrunk")
    page = Image.new("RGB", PAGE, "white")
    page.paste(img, ((PAGE[0] - img.width) // 2, MARGIN))
    return page, fixes


files = sorted((p for p in SRC.iterdir() if p.suffix.lower() in EXTS),
               key=natural_key)
pages, index, skipped = [], [], []
for path in files:
    try:
        with Image.open(path) as img:
            img.load()
            page, fixes = to_page(img)
    except (UnidentifiedImageError, OSError) as err:
        skipped.append(path.name)
        print(f"  SKIP {path.name}: {type(err).__name__}")
        continue
    pages.append(page)
    index.append([len(pages), path.name, ", ".join(fixes) or "-"])
    print(f"  p{len(pages):<3}{path.name:<16}{', '.join(fixes) or '-'}")

pages[0].save(OUT, save_all=True, append_images=pages[1:],
              resolution=DPI)
with open("expenses_index.csv", "w", newline="") as f:
    csv.writer(f).writerows([["page", "file", "fixes"], *index])

ignored = len([p for p in SRC.iterdir() if p not in files])
before = sum(p.stat().st_size for p in files) / 1e6
print(f"{len(pages)} pages -> {OUT} ({OUT.stat().st_size / 1e6:.1f} MB,"
      f" images were {before:.1f} MB)")
print(f"Skipped {len(skipped)} unreadable, ignored {ignored} non-image")
