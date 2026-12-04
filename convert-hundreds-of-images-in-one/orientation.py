"""Shows why a plain resize turns upright phone photos sideways."""
from pathlib import Path

from PIL import Image, ImageOps

ORIENTATION = 0x0112     # standard EXIF tag number


def tag(path):
    try:
        with Image.open(path) as im:
            return im.getexif().get(ORIENTATION)
    except OSError:
        return None


upright = [p for p in sorted(Path("photos").iterdir())
           if p.suffix.lower() in (".jpg", ".jpeg") and tag(p) == 6]
print(f"Photos with EXIF orientation 6 (rotate 90): {len(upright)}")

src = upright[0]
with Image.open(src) as im:
    print(f"{src.name}: pixels stored as {im.width}x{im.height}")
    naive = im.copy()
    naive.thumbnail((1600, 1600))
    fixed = ImageOps.exif_transpose(im)
    fixed.thumbnail((1600, 1600))
print(f"  thumbnail() only        -> {naive.width}x{naive.height} "
      "(sideways once EXIF is gone)")
print(f"  exif_transpose() first  -> {fixed.width}x{fixed.height} "
      "(upright)")
