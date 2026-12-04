"""Create a cluttered 'Shared' folder with real duplicates under different names (synthetic, fixed seed)."""
import os, random, shutil
from pathlib import Path

random.seed(9)
root = Path("Shared")
for sub in ["Photos", "Downloads", "Projects/2024", "Projects/2025", "Old Laptop Backup"]:
    (root / sub).mkdir(parents=True, exist_ok=True)
originals = []
for i in range(24):
    sub = random.choice(["Photos", "Downloads", "Projects/2024", "Projects/2025"])
    ext = random.choice([".jpg", ".pdf", ".xlsx", ".mp4"])
    size = random.randint(50_000, 400_000) * (6 if ext == ".mp4" else 1)
    p = root / sub / f"file_{i:02d}{ext}"
    p.write_bytes(os.urandom(size))
    originals.append(p)
copies = 0
for p in random.sample(originals, 9):                       # copies with new names
    target = root / "Old Laptop Backup" / f"Copy of {p.name}"
    shutil.copy2(p, target); copies += 1
for p in random.sample(originals, 4):                       # 'final (1)' style copies
    shutil.copy2(p, p.with_name(f"{p.stem} (1){p.suffix}")); copies += 1
twin = root / "Downloads" / "same_size_different.pdf"        # same size, different content
src = originals[0]
twin.write_bytes(os.urandom(src.stat().st_size))
files = [p for p in root.rglob("*") if p.is_file()]
print(f"Created {len(files)} files ({sum(f.stat().st_size for f in files) / 1e6:.1f} MB), {copies} of them are copies")
