import csv
import random

random.seed(7)
base = "http://127.0.0.1:8899"
pages = ["Employee handbook", "IT help page", "Onboarding checklist", "Sales wiki", "Policy index"]
paths = [f"/docs/{n}" for n in range(1, 41)]
paths += [f"/old/{n}" for n in (3, 8, 15)]
paths += [f"/gone/{n}" for n in (21, 34, 50, 77)]
paths += ["/error", "/slow"]
paths += [f"/nohead/{n}" for n in (1, 2)]
rows = [[random.choice(pages), base + p] for p in paths]
rows += [[random.choice(pages), base + p] for p in random.sample(paths[:40], 9)]  # same link on 2 pages
random.shuffle(rows)
with open("links.csv", "w", newline="") as f:
    csv.writer(f).writerows([["Page", "URL"]] + rows)
print(f"Wrote links.csv: {len(rows)} links on {len(pages)} pages ({len({r[1] for r in rows})} unique URLs)")
