from pathlib import Path
root = Path("Shared")
live = [p for p in root.rglob("*") if p.is_file() and "_duplicates" not in p.parts]
quar = [p for p in (root / "_duplicates").rglob("*") if p.is_file()] if (root / "_duplicates").exists() else []
print(f"Remaining files: {len(live)} ({sum(p.stat().st_size for p in live) / 1e6:.1f} MB)")
print(f"In _duplicates: {len(quar)} ({sum(p.stat().st_size for p in quar) / 1e6:.1f} MB) — review, then delete if you agree")
