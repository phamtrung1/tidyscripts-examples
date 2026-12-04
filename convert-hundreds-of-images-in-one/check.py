"""Re-opens every output file and checks it really meets the rules."""
from collections import Counter
from pathlib import Path

from PIL import Image

MAX_SIDE = 1600
outs = sorted(Path("web").glob("*.jpg"))
problems, shapes, small = [], Counter(), 0
for p in outs:
    with Image.open(p) as im:
        if im.format != "JPEG" or im.mode != "RGB":
            problems.append(f"{p.name}: {im.format} {im.mode}")
        if max(im.size) > MAX_SIDE:
            problems.append(f"{p.name}: {im.width}x{im.height}")
        small += max(im.size) < MAX_SIDE
        shapes[("landscape" if im.width > im.height else
                "portrait" if im.height > im.width else "square")] += 1

originals = [p for p in Path("photos").iterdir() if p.is_file()]
print(f"Checked {len(outs)} files in web/: "
      f"{len(problems)} problems")
print("  " + ", ".join(f"{k} {v}" for k, v in shapes.most_common()))
print(f"  left smaller than {MAX_SIDE} px (never upscaled): {small}")
print(f"  originals still in photos/: {len(originals)}")
for line in problems[:5]:
    print("  !", line)
