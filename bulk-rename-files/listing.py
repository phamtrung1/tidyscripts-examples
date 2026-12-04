from pathlib import Path
for p in sorted(Path("inbox").iterdir()):
    print(p.name)
