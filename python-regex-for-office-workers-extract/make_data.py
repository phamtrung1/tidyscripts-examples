"""Create a synthetic pile of messy office notes (fixed seed)."""
import random
from datetime import date, timedelta

random.seed(82)
people = ["Dana", "Mo", "Priya", "Luis", "Grace", "Tom"]
vendors = ["Acme Supply", "Brightline", "Cedar Print", "Delta Freight"]
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def fmt_date(d):
    style = random.choice(["iso", "us", "long"])
    if style == "iso":
        return d.strftime("%Y-%m-%d")
    if style == "us":
        return d.strftime("%m/%d/%Y")
    return f"{d.day} {months[d.month - 1]} {d.year}"


def fmt_money(x):
    style = random.choice(["dollar", "usd", "plain"])
    if style == "dollar":
        return f"${x:,.2f}"
    if style == "usd":
        return f"USD {x:,.0f}"
    return f"{x:,.2f} dollars"


lines = []
planted = {"invoices": 0, "amounts": 0, "dates": 0}
for i in range(60):
    who = random.choice(people)
    vendor = random.choice(vendors)
    due = date(2025, 1, 1) + timedelta(days=random.randint(0, 330))
    amount = random.randint(80, 9000) + random.choice([0, 0.5, 0.99])
    inv = f"INV-2025-{random.randint(1, 9999):04d}"
    kind = random.random()
    if kind < 0.75:
        lines.append(f"{who}: {vendor} sent {inv} for {fmt_money(amount)},"
                     f" due {fmt_date(due)}. Call 555-0142 if wrong.")
        for k in planted:
            planted[k] += 1
    elif kind < 0.9:
        lines.append(f"{who}: lunch order moved, nothing to pay this week.")
    else:
        lines.append(f"{who}: {vendor} reminder about {inv}, "
                     f"no amount given, due {fmt_date(due)}.")
        planted["invoices"] += 1
        planted["dates"] += 1

with open("inbox_notes.txt", "w") as f:
    f.write("\n".join(lines) + "\n")
print(f"Wrote inbox_notes.txt with {len(lines)} lines")
print("Planted:", ", ".join(f"{v} {k}" for k, v in planted.items()))
