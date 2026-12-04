"""The shortcut people try first: same size = duplicate?"""
from collections import Counter
from pathlib import Path
files = [p for p in Path("Shared").rglob("*") if p.is_file()]
sizes = Counter(p.stat().st_size for p in files)
suspects = sum(n for n in sizes.values() if n > 1)
print(f"Files sharing a size with another file: {suspects}")
print("same_size_different.pdf matches file_00 by size:",
      Path("Shared/Downloads/same_size_different.pdf").stat().st_size == next(Path("Shared").rglob("file_00.*")).stat().st_size)
