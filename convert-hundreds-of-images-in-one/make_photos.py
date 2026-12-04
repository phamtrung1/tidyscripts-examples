"""Creates a messy folder of synthetic product photos (fixed seed)."""
import csv
import random
from pathlib import Path

from PIL import Image, ImageDraw

rng = random.Random(24)
SRC = Path("photos")
SRC.mkdir(exist_ok=True)

PRODUCTS = [
    "Linen Throw Pillow", "Ceramic Pour-Over Set", "Bamboo Cutting Board",
    "Wool Desk Mat", "Glass Storage Jar", "Oak Phone Stand",
    "Cotton Tote Bag", "Enamel Camp Mug", "Copper Plant Mister",
    "Leather Key Ring", "Stoneware Bowl", "Canvas Apron",
    "Marble Coaster Set", "Walnut Serving Tray", "Jute Doormat",
    "Steel Water Bottle", "Felt Laptop Sleeve", "Rattan Basket",
    "Terracotta Planter", "Beeswax Candle", "Cork Notice Board",
    "Brass Bottle Opener", "Waffle Hand Towel", "Pine Wall Shelf",
    "Silk Sleep Mask", "Concrete Bookend", "Hemp Shopping Net",
    "Porcelain Teapot", "Ash Wood Spoon Set", "Recycled Notebook",
    "Bamboo Toothbrush Set", "Ceramic Soap Dish", "Wool Dryer Balls",
    "Linen Napkin Set", "Glass Carafe", "Oak Desk Organizer",
    "Cotton Rope Basket", "Enamel Pie Dish", "Copper Measuring Cups",
    "Leather Card Holder",
]
CAMERA = [(4032, 3024), (3024, 3024), (3000, 2000), (2048, 1536)]
NOISE = Image.frombytes("L", (256, 256), rng.randbytes(256 * 256))


def texture(size):
    """Tile a seeded noise patch so photos compress like real ones."""
    tile = Image.new("L", size)
    for x in range(0, size[0], 256):
        for y in range(0, size[1], 256):
            tile.paste(NOISE, (x, y))
    return tile


def product_shot(size, rgba=False, grain=True):
    w, h = size
    bg = (0, 0, 0, 0) if rgba else tuple(rng.randint(225, 250)
                                         for _ in range(3))
    im = Image.new("RGBA" if rgba else "RGB", size, bg)
    d = ImageDraw.Draw(im)
    color = tuple(rng.randint(40, 200) for _ in range(3))
    box = (w // 4, h // 5, w * 3 // 4, h * 17 // 20)
    if rng.random() < 0.5:
        d.ellipse(box, fill=color)
    else:
        d.rounded_rectangle(box, radius=w // 20, fill=color)
    d.rectangle((w * 7 // 20, h * 2 // 5, w * 13 // 20, h // 2),
                fill="white")
    if grain and not rgba:
        noise = Image.merge("RGB", [texture(size)] * 3)
        im = Image.blend(im, noise, 0.04)
    return im


def messy_name(i):
    style = rng.choice(["img", "img", "dsc", "shot", "final", "image"])
    n = rng.randint(1000, 9999)
    return {
        "img": f"IMG_{n}.JPG",
        "dsc": f"DSC0{n}.jpeg",
        "shot": f"Screenshot 2025-06-{i % 28 + 1:02d} at 10.{i % 60:02d}.png",
        "final": f"product photo final ({i}).png",
        "image": f"image ({i}).webp",
    }[style]


rows, used = [], set()
for i in range(240):
    name = messy_name(i)
    while name in used:
        name = messy_name(i)
    used.add(name)
    product = PRODUCTS[i % len(PRODUCTS)]
    sku = f"HM-{1001 + PRODUCTS.index(product)}"
    ext = Path(name).suffix.lower()
    if ext == ".png":
        im = product_shot((2000, 2000), rgba=rng.random() < 0.6,
                          grain=False)
        im.save(SRC / name)
    else:
        size = rng.choice(CAMERA)
        upright = ext != ".webp" and i % 7 == 0
        if upright:
            size = (3024, 4032)
        elif i % 9 == 0:
            size = (800, 600)                 # small: must not upscale
        im = product_shot(size)
        if ext == ".webp":
            im.save(SRC / name, quality=90)
        elif upright:                         # phone held upright:
            exif = Image.Exif()               # pixels stored sideways,
            exif[0x0112] = 6                  # EXIF says "rotate 90"
            im.rotate(90, expand=True).save(SRC / name, quality=95,
                                            exif=exif)
        else:
            im.save(SRC / name, quality=95)
    if i % 30 != 29:                          # a few photos lack a SKU
        rows.append({"file": name, "sku": sku, "name": product})

# Two things every real folder has: a stray note and a failed download.
(SRC / "notes.txt").write_text("reshoot the teapot\n")
(SRC / "IMG_0000.JPG").write_text("<html>404 Not Found</html>\n")

with open("products.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["file", "sku", "name"])
    w.writeheader()
    w.writerows(rows)

files = sorted(SRC.iterdir())
mb = sum(p.stat().st_size for p in files) / 1e6
print(f"Created {len(files)} files in photos/ ({mb:,.1f} MB)")
print(f"products.csv: {len(rows)} rows, "
      f"{len({r['sku'] for r in rows})} SKUs")
