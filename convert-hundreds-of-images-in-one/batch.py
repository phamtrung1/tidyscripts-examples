"""Resize, rename and compress every photo in photos/ into web/."""
import csv
import re
import time
from pathlib import Path

from PIL import Image, ImageOps

SRC, OUT = Path("photos"), Path("web")
MAX_SIDE = 1600          # longest edge in pixels
QUALITY = 82             # JPEG quality, 1-95
EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def flatten(im):
    """JPEG has no transparency: put see-through pixels on white."""
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, "white")
        bg.paste(im, mask=im.getchannel("A"))
        return bg
    return im.convert("RGB")


def convert(src, dest):
    with Image.open(src) as im:
        icc = im.info.get("icc_profile")
        im = ImageOps.exif_transpose(im)        # honor phone rotation
        im.thumbnail((MAX_SIDE, MAX_SIDE), Image.Resampling.LANCZOS)
        im = flatten(im)
        im.save(dest, "JPEG", quality=QUALITY, optimize=True,
                progressive=True, icc_profile=icc)
    return im.size


def main():
    with open("products.csv", newline="") as f:
        lookup = {r["file"]: r for r in csv.DictReader(f)}
    OUT.mkdir(exist_ok=True)
    counts, log, failed, skipped, unmapped = {}, [], [], [], 0
    t0 = time.perf_counter()
    for src in sorted(SRC.iterdir()):
        if src.suffix.lower() not in EXTS:
            skipped.append(src.name)
            continue
        row = lookup.get(src.name)
        base = f"{row['sku']}-{slug(row['name'])}" if row else slug(
            src.stem)
        n = counts.get(base, 0) + 1
        dest = OUT / f"{base}-{n:02d}.jpg"
        try:
            w, h = convert(src, dest)
        except OSError as err:                  # unreadable or not an image
            failed.append(f"{src.name} ({type(err).__name__})")
            continue
        counts[base] = n
        unmapped += row is None
        log.append([src.name, dest.name, f"{w}x{h}",
                    src.stat().st_size, dest.stat().st_size])

    with open("rename_log.csv", "w", newline="") as f:
        csv.writer(f).writerows(
            [["original", "new_name", "size", "bytes_in", "bytes_out"]]
            + log)
    mb_in = sum(r[3] for r in log) / 1e6
    mb_out = sum(r[4] for r in log) / 1e6
    print(f"Converted {len(log)} images in "
          f"{time.perf_counter() - t0:.1f} s")
    print(f"  {mb_in:,.1f} MB -> {mb_out:,.1f} MB "
          f"({1 - mb_out / mb_in:.0%} smaller)")
    print(f"  no SKU in products.csv (kept a cleaned name): {unmapped}")
    print(f"  skipped, not an image type: {', '.join(skipped)}")
    print(f"  failed: {', '.join(failed) or 'none'}")


if __name__ == "__main__":
    main()
