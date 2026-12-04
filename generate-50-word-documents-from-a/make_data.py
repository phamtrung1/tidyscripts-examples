"""Creates a synthetic new-hire spreadsheet (fixed seed) with real snags."""
import random
from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook

rng = random.Random(22)
FIRST = ["Amara", "Ben", "Carla", "Dev", "Elena", "Femi", "Grace", "Hugo",
         "Isla", "Jonah", "Kira", "Liam", "Maya", "Noah", "Priya", "Rosa",
         "Sam", "Tariq", "Uma", "Victor", "Wen", "Yara", "Zoe", "Omar"]
LAST = ["Okafor", "Patel", "Quinn", "Reyes", "Santos", "Tanaka", "Walsh",
        "Underwood", "Vasquez", "Young", "Zimmer", "Brennan", "Moreau",
        "Lindgren", "Haddad", "Novak", "Mensah", "Fischer", "Costa"]
JOBS = {"Finance": ["Accounts Payable Clerk", "Financial Analyst"],
        "Operations": ["Logistics Coordinator", "Operations Analyst"],
        "People": ["HR Assistant", "Recruiter"],
        "R&D": ["Lab Technician", "Product Engineer"],
        "Sales": ["Account Executive", "Sales Coordinator"]}
MANAGERS = {"Finance": "Ruth Lindqvist", "Operations": "Tomas Mbeki",
            "People": "Hannah Cole", "R&D": "Ines Duarte",
            "Sales": "Marco Ferri"}
HEADER = ["employee_id", "first_name", "last_name", "department",
          "job_title", "start_date", "manager", "salary"]
ROWS = 52

wb = Workbook()
ws = wb.active
ws.title = "New hires"
ws.append(HEADER)
for i in range(ROWS):
    dept = rng.choice(sorted(JOBS))
    first, last = rng.choice(FIRST), rng.choice(LAST)
    if i == 7:
        first, last = "Siobhan", "O'Brien"   # apostrophe in a name
        dept = "R&D"                         # ampersand in a value
    if i in (12, 40):
        first, last = "Alex", "Kim"          # two people, same name
    start = date(2026, 2, 2) + timedelta(weeks=rng.randint(0, 8))
    row = [f"E{1001 + i}", first, last, dept, rng.choice(JOBS[dept]),
           start, MANAGERS[dept], rng.randrange(42_000, 98_000, 500)]
    if i == 19:
        row[5] = None                        # snag: start date missing
    if i == 33:
        row[7] = None                        # snag: salary missing
    ws.append(row)

for r in range(2, ws.max_row + 1):
    ws.cell(r, 6).number_format = "yyyy-mm-dd"
    ws.cell(r, 8).number_format = "#,##0"

Path("data").mkdir(exist_ok=True)
wb.save("data/new_hires.xlsx")
depts = sorted({ws.cell(r, 4).value for r in range(2, ws.max_row + 1)})
print(f"Wrote data/new_hires.xlsx: {ROWS} rows, {len(HEADER)} columns")
print("Departments:", ", ".join(depts))
print("Planted snags: 1 missing start date, 1 missing salary,")
print("  1 apostrophe in a name, 2 people both named Alex Kim")
