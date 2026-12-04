"""Check that dst now matches src for every file that exists in src."""
from pathlib import Path
from compare import scan, sha256

s, d = scan(Path("src")), scan(Path("dst"))
bad = [r for r in s if r not in d or sha256(s[r]) != sha256(d[r])]
extra = [r for r in d if r not in s]
print(f"Files in src: {len(s)}, mismatched in dst: {len(bad)}")
print(f"Extra files left in dst: {len(extra)}")
