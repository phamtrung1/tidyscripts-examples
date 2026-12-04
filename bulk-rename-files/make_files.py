from pathlib import Path

names = [f"Scan {n}.PDF" for n in (1, 2, 3, 9, 10, 11, 12)] + [
    "Meeting Notes 11-5-2026.txt", "meeting notes 2026.11.12.txt", "Meeting notes 19 Nov 2026.txt",
    "Invoice  ACME 10-28-2026.pdf", "invoice acme 2026-10-28.pdf",
    "Budget FINAL (2).xlsx", "budget final.xlsx", "photo.JPG",
]
folder = Path("inbox")
folder.mkdir(exist_ok=True)
for name in names:
    (folder / name).write_text(f"demo file: {name}\n")
print(f"Created {len(names)} files in inbox/")
