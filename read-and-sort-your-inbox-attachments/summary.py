"""Summarizes the sorted folder and exports the video's chart/table data."""
import csv
import json
from collections import Counter, defaultdict
from email import message_from_bytes, policy
from pathlib import Path

files = sorted(p for p in Path("Attachments").rglob("*") if p.is_file())
months = defaultdict(Counter)
for p in files:
    vendor, month = p.parts[1], p.parts[2]
    months[vendor][month] += 1

print(f"Attachments/  ({len(files)} files)")
for vendor in sorted(months):
    cells = "  ".join(f"{m}: {n}" for m, n in sorted(months[vendor].items()))
    print(f"  {vendor:<11} {cells}")

json.dump([{"label": v, "value": sum(c.values())}
           for v, c in sorted(months.items(), key=lambda x: -x[1].total())],
          open("bars_vendor.json", "w"))

rows = list(csv.DictReader(open("attachments_log.csv", encoding="utf-8")))
pick = [r for r in rows if r["status"] == "saved"][:3]
pick += [r for r in rows if r["status"] != "saved"]
with open("log_preview.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["date", "vendor", "attachment", "status"])
    for r in pick:
        w.writerow([r["date"], r["vendor"], r["attachment"], r["status"]])

mails = sorted(Path("mailbox").glob("*.eml"))
before = [f"INBOX/  ({len(mails)} emails)"]
for p in mails[:8]:
    msg = message_from_bytes(p.read_bytes(), policy=policy.default)
    n = sum(1 for part in msg.iter_attachments()
            if part.get_content_disposition() == "attachment")
    before.append(f"├── {msg['Subject'][:34]}  [{n} file(s)]")
before.append(f"└── … {len(mails) - 8} more")
after = ["Attachments/"]
for i, vendor in enumerate(sorted(months)):
    last = i == len(months) - 1
    after.append(f"{'└──' if last else '├──'} {vendor}/")
    for j, month in enumerate(sorted(months[vendor])):
        pipe = "    " if last else "│   "
        end = "└──" if j == len(months[vendor]) - 1 else "├──"
        after.append(f"{pipe}{end} {month}/ ({months[vendor][month]})")
json.dump({"before": before, "after": after},
          open("tree.json", "w"), indent=1, ensure_ascii=False)
