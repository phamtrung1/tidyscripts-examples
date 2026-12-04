"""Poll an inbox folder and process each new file once it is fully written."""
import hashlib
import shutil
import threading
import time
from pathlib import Path

import pandas as pd
from pypdf import PdfReader
from PIL import Image

POLL = 0.1      # seconds between folder scans
SETTLE = 0.5    # file must stay unchanged this long before we touch it
REQUIRED = {"order_id", "item", "qty", "amount"}

inbox, staging = Path("inbox"), Path("staging")
done, rejected = Path("processed"), Path("rejected")
for d in (inbox, done, rejected):
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir()


def arrivals():
    """Simulate other people dropping files into the inbox."""
    def drop(name):
        shutil.copy(staging / name, inbox / name)

    time.sleep(0.3)
    for n in ("orders_north.csv", "orders_south.csv"):
        drop(n)
    time.sleep(1.2)
    # a big file that is still being written for a while
    data = (staging / "inventory.xlsx").read_bytes()
    third = len(data) // 3
    with open(inbox / "inventory.xlsx", "wb") as f:
        for i in range(3):
            f.write(data[i * third:(i + 1) * third if i < 2 else None])
            f.flush()
            time.sleep(0.25)
    time.sleep(1.2)
    for n in ("orders_south_copy.csv", "broken.csv", "invoice_2041.pdf",
              "photo.png", "notes.xyz"):
        drop(n)


def handle(path):
    """Return a short description; raise ValueError to reject the file."""
    ext = path.suffix.lower()
    if ext in (".csv", ".xlsx"):
        df = pd.read_csv(path) if ext == ".csv" else pd.read_excel(path)
        missing = REQUIRED - set(df.columns)
        if missing:
            raise ValueError(f"missing columns {sorted(missing)}")
        return f"{len(df)} rows, total {df['amount'].sum():,.2f}"
    if ext == ".pdf":
        return f"{len(PdfReader(path).pages)} pages"
    if ext == ".png":
        with Image.open(path) as img:
            size = img.size
            img.thumbnail((200, 200))
            img.save(done / f"thumb_{path.name}")
        return f"{size[0]}x{size[1]} px, thumbnail saved"
    raise ValueError(f"unsupported type {ext}")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    threading.Thread(target=arrivals, daemon=True).start()
    seen = {}        # name -> (size, last_change_time)
    warned = set()
    hashes = {}      # sha256 -> first file name
    counts = {"processed": 0, "duplicate": 0, "rejected": 0}
    idle_since = time.monotonic()
    print("watching inbox/ ...")
    while time.monotonic() - idle_since < 3.5:
        now = time.monotonic()
        for p in sorted(inbox.iterdir()):
            idle_since = now
            size = p.stat().st_size
            old = seen.get(p.name)
            if old is None:
                seen[p.name] = (size, now)
                continue
            if size != old[0]:
                seen[p.name] = (size, now)
                if p.name not in warned:
                    warned.add(p.name)
                    print(f"  {p.name}: still being written, waiting")
                continue
            if now - old[1] < SETTLE:
                continue
            h = digest(p)
            if h in hashes:
                p.rename(rejected / p.name)
                print(f"  {p.name}: duplicate of {hashes[h]} -> rejected")
                counts["duplicate"] += 1
            else:
                try:
                    info = handle(p)
                except ValueError as err:
                    p.rename(rejected / p.name)
                    print(f"  {p.name}: {err} -> rejected")
                    counts["rejected"] += 1
                else:
                    hashes[h] = p.name
                    p.rename(done / p.name)
                    print(f"  {p.name}: {info} -> processed")
                    counts["processed"] += 1
            del seen[p.name]
        time.sleep(POLL)
    print("no new files for 3.5 s, stopping")
    print(counts)
    print("inbox left:", len(list(inbox.iterdir())))


main()
