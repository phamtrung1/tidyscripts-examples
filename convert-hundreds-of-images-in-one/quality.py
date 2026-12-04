"""Saves one resized photo at several settings and compares file sizes."""
import io
import json
from pathlib import Path

from PIL import Image, ImageOps


def big_photo():
    for p in sorted(Path("photos").iterdir()):
        if p.suffix.lower() not in (".jpg", ".jpeg"):
            continue
        try:
            with Image.open(p) as im:
                if im.size == (4032, 3024) and not im.getexif().get(0x0112):
                    return p
        except OSError:
            continue


src = big_photo()
with Image.open(src) as im:
    im = ImageOps.exif_transpose(im)
    im.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
    im = im.convert("RGB")

print(f"{src.name}: {src.stat().st_size / 1024:,.0f} KB original, "
      f"resized to {im.width}x{im.height}")
bars = []
for fmt, q in [("JPEG", 95), ("JPEG", 82), ("JPEG", 60), ("WEBP", 82)]:
    buf = io.BytesIO()
    extra = {"optimize": True} if fmt == "JPEG" else {"method": 6}
    im.save(buf, fmt, quality=q, **extra)
    kb = buf.tell() / 1024
    bars.append({"label": f"{fmt} q{q}", "value": round(kb)})
    print(f"  {fmt:<4} quality {q:>2}: {kb:>6,.0f} KB")
json.dump(bars, open("bars_quality.json", "w"))
