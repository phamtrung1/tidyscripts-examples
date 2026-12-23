"""Create a folder of fake receipt images, messy like a real one."""
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

random.seed(69)
OUT = Path("receipts")
OUT.mkdir(exist_ok=True)
SHOPS = ["Corner Cafe", "Metro Taxi", "Office Hub", "Grand Hotel",
         "Rail Express", "Print Point", "Noodle Bar", "Fuel Stop",
         "Book Nook", "City Parking", "Cloud Tools Inc"]


def receipt(shop, w=600, h=900, mode="RGB"):
    """Draw a simple receipt with a few random line items."""
    bg = (0, 0, 0, 0) if mode == "RGBA" else "white"
    img = Image.new(mode, (w, h), bg)
    d = ImageDraw.Draw(img)
    if mode == "RGBA":                       # card on a clear background
        d.rectangle([40, 40, w - 40, h - 40], fill="white")
    big = ImageFont.load_default(size=w // 14)
    small = ImageFont.load_default(size=w // 22)
    d.text((w // 10, h // 12), shop, fill="black", font=big)
    day = random.randint(1, 28)
    d.text((w // 10, h // 6), f"2025-11-{day:02d}", fill="black",
           font=small)
    y, total = h // 4, 0.0
    for i in range(random.randint(2, 5)):
        price = round(random.uniform(2, 60), 2)
        total += price
        d.text((w // 10, y), f"Item {i + 1}", fill="black", font=small)
        d.text((w * 2 // 3, y), f"{price:7.2f}", fill="black", font=small)
        y += h // 14
    d.text((w // 10, y + h // 20), f"TOTAL {total:9.2f}", fill="black",
           font=big)
    return img


def photo(img):
    """Make it look like a big, noisy phone photo."""
    big = img.resize((3024, 4032))
    noise = Image.effect_noise(big.size, 40).convert("RGB")
    return Image.blend(big, noise, 0.12)


for n, shop in enumerate(SHOPS, start=1):
    name = f"receipt_{n}"
    if n in (1, 4, 9):                       # phone photos, upright
        photo(receipt(shop)).save(OUT / f"{name}.jpg", quality=92)
    elif n == 2:                             # phone photo stored sideways
        side = photo(receipt(shop)).rotate(90, expand=True)
        exif = Image.Exif()
        exif[0x0112] = 6                     # "rotate 90 to display"
        side.save(OUT / f"{name}.jpg", quality=92, exif=exif)
    elif n == 6:                             # flatbed scan, grayscale
        receipt(shop, 1700, 2550).convert("L").save(OUT / f"scan_{n}.png")
    elif n == 7:                             # broken download
        (OUT / f"{name}.jpg").write_bytes(b"\xff\xd8\xff\xe0 not a jpg")
    elif n == 8:                             # upper-case extension
        receipt(shop).save(OUT / f"{name}.JPG", quality=90)
    elif n == 11:                            # e-receipt screenshot
        receipt(shop, 800, 1100, mode="RGBA").save(OUT / f"{name}.png")
    else:                                    # small web receipts
        receipt(shop).save(OUT / f"{name}.png")
(OUT / "notes.txt").write_text("Trip to Leeds, client visit\n")

files = sorted(OUT.iterdir())
size = sum(p.stat().st_size for p in files)
print(f"Created {len(files)} files in {OUT}/ ({size / 1e6:.1f} MB)")
for p in files:
    print(f"  {p.name:<16} {p.stat().st_size / 1e3:>8,.0f} KB")
