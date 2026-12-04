"""Proves free_name() never overwrites: two different files with the same name end up side by side."""
from pathlib import Path
from organize import free_name

box = Path("collision_demo"); box.mkdir(exist_ok=True)
for i, text in enumerate(["first report", "second report", "third report"]):
    target = free_name(box / "report.docx")
    target.write_text(text)
    print(f"file {i + 1} saved as {target.name}")
