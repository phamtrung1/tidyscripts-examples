"""Show what a size + modified-time comparison gets wrong."""
from pathlib import Path
from compare import scan, differs

s, d = scan(Path("src")), scan(Path("dst"))
common = [r for r in s if r in d]


def quick(a, b):
    sa, sb = a.stat(), b.stat()
    return sa.st_size != sb.st_size or int(sa.st_mtime) != int(sb.st_mtime)


q = {r for r in common if quick(s[r], d[r])}
h = {r for r in common if differs(s[r], d[r])}
print(f"Size+mtime says changed: {len(q)}")
print(f"Content check says changed: {len(h)}")
print(f"Needless copies (touched only): {len(q - h)}")
print(f"Missed real edits: {len(h - q)}")
for r in sorted(h - q):
    print(f"  missed: {r}")
