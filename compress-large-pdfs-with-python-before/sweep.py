"""Try several size/quality settings on one scan and compare the results."""
import csv
from pathlib import Path

from task import compress, size_mb

SRC = Path("scans/signed_contract.pdf")
PAGE_HEIGHT_IN = 11.69  # A4 height in inches
SETTINGS = [(3508, 85), (2400, 75), (1600, 60), (1200, 45), (800, 30)]

rows = []
print(f"{SRC.name}: {size_mb(SRC):.2f} MB to start")
for max_side, quality in SETTINGS:
    dst = Path(f"try_{max_side}_q{quality}.pdf")
    compress(SRC, dst, max_side=max_side, quality=quality)
    dpi = round(max_side / PAGE_HEIGHT_IN)
    rows.append([max_side, quality, dpi, f"{size_mb(dst):.2f}"])
    print(f"max {max_side:>4} px  quality {quality:>2}  ~{dpi:>3} dpi"
          f"  -> {size_mb(dst):5.2f} MB")

with open("sweep.csv", "w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["longest side (px)", "JPEG quality", "approx dpi", "MB"])
    wr.writerows(rows)
