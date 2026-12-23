"""The quick version you often see first. Watch what goes wrong."""
from pathlib import Path

from PIL import Image

files = [p for p in sorted(Path("receipts").iterdir())
         if p.suffix in (".jpg", ".png")]
print("Order:", ", ".join(p.stem for p in files))
images = [Image.open(p).convert("RGB") for p in files]
images[0].save("naive.pdf", save_all=True, append_images=images[1:])
