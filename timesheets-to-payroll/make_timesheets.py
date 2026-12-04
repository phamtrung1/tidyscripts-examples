import csv
import random
from datetime import date, timedelta

random.seed(11)
people = {"Ana Silva": 24.50, "Ben Carter": 19.00, "Chloe Martin": 31.25,
          "Dev Patel": 22.00, "Emma Brooks": 27.75, "Felix Wong": 18.50}
start = date(2026, 11, 2)                                   # Monday: pay period Nov 2-15
rows = []
for name in people:
    for d in range(14):
        day = start + timedelta(days=d)
        if day.weekday() >= 5:
            continue
        t_in = 8 * 60 + random.choice([0, 0, 5, 10, 15, 30])
        length = random.choice([450, 465, 480, 480, 495])
        if name == "Dev Patel" and d < 7:
            length = 660                                    # heavy first week
        if name == "Dev Patel" and d >= 7:
            length = 300                                    # light second week
        t_out = t_in + length + 30
        fmt = (lambda m: f"{m // 60 % 24:02d}:{m % 60:02d}") if name != "Ben Carter" else \
              (lambda m: f"{(m // 60 - 1) % 12 + 1}:{m % 60:02d} {'AM' if m // 60 % 24 < 12 else 'PM'}")
        rows.append([name, day.isoformat(), fmt(t_in), fmt(t_out), 30])
rows.append(["Felix Wong", "2026-11-07", "22:00", "06:00", 30])   # Saturday night shift
rows.append(["Emma Brooks", "2026-11-12", "09:00", "", 30])       # forgot to clock out
rows.sort(key=lambda r: (r[1], r[0]))
with open("timesheets.csv", "w", newline="") as f:
    csv.writer(f).writerows([["Employee", "Date", "In", "Out", "Break min"]] + rows)
with open("rates.csv", "w", newline="") as f:
    csv.writer(f).writerows([["Employee", "Hourly rate"]] + [[n, f"{r:.2f}"] for n, r in people.items()])
print(f"Wrote timesheets.csv ({len(rows)} shifts, {len(people)} people) and rates.csv")
