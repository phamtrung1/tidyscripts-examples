"""Creates a synthetic new-hire spreadsheet (fixed seed) with real snags."""
import random
from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook

rng = random.Random(16)
FIRST = ["Amara", "Ben", "Carla", "Dev", "Elena", "Femi", "Grace", "Hugo",
         "Isla", "Jonah", "Kira", "Liam", "Maya", "Noah"]
LAST = ["Okafor", "Patel", "Quinn", "Reyes", "Santos", "Tanaka", "Walsh",
        "Underwood", "Vasquez", "Young", "Zimmer", "Brennan", "Moreau"]
JOBS = {"Finance": ["Accounts Payable Clerk", "Financial Analyst"],
        "Operations": ["Logistics Coordinator", "Operations Analyst"],
        "People": ["HR Assistant", "Recruiter"],
        "Sales": ["Account Executive", "Sales Coordinator"]}
MANAGERS = {"Finance": "Ruth Lindqvist", "Operations": "Tomas Mbeki",
            "People": "Hannah Cole", "Sales": "Marco Ferri"}
LONG_TITLE = ("Senior Regional Health, Safety and Environmental "
              "Compliance Coordinator")
HEADER = ["Employee ID", "First name", "Last name", "Department",
          "Job title", "Start date", "Manager", "Salary", "Email"]

firsts = rng.sample(FIRST, 12)
lasts = rng.sample(LAST, 12)
ids = sorted(rng.sample(range(100, 2000), 12))

wb = Workbook()
ws = wb.active
ws.title = "New hires"
ws.append(HEADER)
for i in range(12):
    dept = rng.choice(sorted(JOBS))
    start = date(2026, 1, 5) + timedelta(weeks=rng.randint(0, 5))
    row = [ids[i], firsts[i], lasts[i], dept, rng.choice(JOBS[dept]),
           start, MANAGERS[dept], rng.randrange(42_000, 98_000, 500),
           f"{firsts[i]}.{lasts[i]}@example.com".lower()]
    if i == 2:
        row[5] = None                 # snag 1: start date not entered yet
    if i == 5:
        row[4] = LONG_TITLE           # snag 2: title too long for the box
    if i == 6:
        row[6] = None                 # snag 3: manager left blank
    ws.append(row)

for r in range(2, ws.max_row + 1):
    ws.cell(r, 1).number_format = "00000"    # Excel shows 00417, stores 417
    ws.cell(r, 6).number_format = "yyyy-mm-dd"
    ws.cell(r, 8).number_format = "#,##0"

Path("data").mkdir(exist_ok=True)
wb.save("data/new_hires.xlsx")
print(f"Wrote data/new_hires.xlsx: {ws.max_row - 1} new hires, "
      f"{len(HEADER)} columns")
print("Planted snags: 1 missing start date, 1 missing manager, "
      "1 very long job title")
