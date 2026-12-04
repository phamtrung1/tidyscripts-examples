"""Next run times for a few cron expressions, from a fixed start time.

Simplified on purpose: numbers, *, ranges, lists and steps only. Real
cron also accepts names (MON, JAN), and when both day-of-month and
day-of-week are restricted it runs when EITHER matches.
"""
import csv
from datetime import datetime, timedelta

START = datetime(2026, 12, 4, 16, 0)        # a Friday afternoon
RANGES = [(0, 59), (0, 23), (1, 31), (1, 12), (0, 6)]
EXAMPLES = [
    ("30 7 * * 1-5", "weekdays at 07:30"),
    ("0 9 1 * *", "1st of the month, 09:00"),
    ("*/15 9-17 * * 1-5", "every 15 min, 9-17 weekdays"),
    ("0 18 * * 5", "Fridays at 18:00"),
]


def field(text, lo, hi):
    values = set()
    for part in text.split(","):
        rng, _, step = part.partition("/")
        if rng == "*":
            a, b = lo, hi
        elif "-" in rng:
            a, b = map(int, rng.split("-"))
        else:
            a = b = int(rng)
        values.update(range(a, b + 1, int(step or 1)))
    return values


def next_runs(expr, n=2):
    m, h, dom, mon, dow = (field(t, *r)
                           for t, r in zip(expr.split(), RANGES))
    t, found = START, []
    for _ in range(366 * 24 * 60):          # look at most a year ahead
        t += timedelta(minutes=1)
        if (t.minute in m and t.hour in h and t.day in dom
                and t.month in mon and (t.weekday() + 1) % 7 in dow):
            found.append(t)
            if len(found) == n:
                break
    return found


fmt = "%a %d %b %H:%M"
print(f"Starting from {START:{fmt}}")
with open("cron_preview.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["cron expression", "meaning", "next run", "then"])
    for expr, meaning in EXAMPLES:
        runs = [f"{r:{fmt}}" for r in next_runs(expr)]
        w.writerow([expr, meaning, *runs])
        print(f"  {expr:<18}{meaning:<29}{runs[0]}")
