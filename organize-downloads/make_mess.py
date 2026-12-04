"""Create a realistic messy Downloads folder (empty placeholder files, fixed seed)."""
import os, random, time
from pathlib import Path

random.seed(7)
root = Path("Downloads"); root.mkdir(exist_ok=True)
names = (
    [f"IMG_{random.randint(1000, 9999)}.JPG" for _ in range(14)]
    + [f"Screenshot 2025-0{random.randint(1, 9)}-1{random.randint(0, 9)} at 10.{random.randint(10, 59)}.png" for _ in range(8)]
    + [f"invoice-{random.randint(100, 999)}.pdf" for _ in range(9)]
    + ["report.docx", "report (1).docx", "report (2).docx", "budget_2025.xlsx", "budget_2025 (1).xlsx",
       "notes.txt", "todo.txt", "slides_final.pptx", "slides_final_v2.pptx", "contacts.csv", "export.csv",
       "setup.dmg", "installer.exe", "archive.zip", "photos.zip", "song.mp3", "meeting.mp4", "logo.svg",
       "unknown_file", "data.json"]
)
start = time.mktime((2025, 1, 5, 9, 0, 0, 0, 0, -1))
for n in names:
    p = root / n
    p.write_bytes(os.urandom(random.randint(200, 4000)))
    t = start + random.randint(0, 300) * 86400
    os.utime(p, (t, t))
print(f"Created {len(names)} files in {root}/")
