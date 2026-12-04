"""Create a synthetic inbox folder with files spread over 10 months."""
import os
import random
from datetime import datetime, timedelta
from pathlib import Path

SOURCE = Path("inbox")
START = datetime(2025, 1, 1, 12, 0)
END = datetime(2025, 10, 14, 12, 0)
KINDS = [
    ("export", ".csv", True),
    ("notes", ".txt", True),
    ("scan", ".jpg", False),
    ("invoice", ".pdf", False),
]


def make_content(rng, compressible, size):
    if compressible:
        words = ["order", "paid", "north", "south", "total", "draft"]
        text = " ".join(rng.choice(words) for _ in range(size // 5))
        return text.encode()[:size]
    return rng.randbytes(size)


def main():
    rng = random.Random(42)
    SOURCE.mkdir(exist_ok=True)
    days = (END - START).days
    for i in range(1, 73):
        name, ext, compressible = rng.choice(KINDS)
        path = SOURCE / f"{name}_{i:03d}{ext}"
        size = rng.randint(2000, 40000)
        path.write_bytes(make_content(rng, compressible, size))
        when = START + timedelta(days=rng.randint(0, days))
        stamp = when.timestamp()
        os.utime(path, (stamp, stamp))
    total = sum(p.stat().st_size for p in SOURCE.iterdir())
    print(f"Created {len(list(SOURCE.iterdir()))} files in {SOURCE}/")
    print(f"Total size: {total / 1024:.0f} KB")


if __name__ == "__main__":
    main()
