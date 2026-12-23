"""Create synthetic open invoices and a messy bank payment export."""
import random
import pandas as pd

rng = random.Random(77)

CUSTOMERS = [
    "Northwind Traders Ltd", "Blue Harbor Logistics Inc",
    "Greenfield Dental Group", "Summit Roofing Co",
    "Oakline Furniture LLC", "Brightpath Tutoring Ltd",
    "Harlow & Finch Accountants", "Redstone Catering",
    "Kite Lane Studios", "Maple Ridge Hardware",
    "Pioneer Print Works", "Silverline Cycles",
]


def mangle(name):
    """Type a customer name the way a bank export might show it."""
    kind = rng.choice(["upper", "limited", "short", "typo", "amp"])
    if kind == "upper":
        return name.upper()
    if kind == "limited":
        return name.replace("Ltd", "Limited").replace("Inc", "Incorporated")
    if kind == "short":
        return " ".join(name.split()[:2])
    if kind == "amp":
        return name.replace("&", "and").upper()
    i = rng.randrange(3, len(name) - 3)
    return name[:i] + name[i + 1] + name[i] + name[i + 2:]


# 60 open invoices; the first two share customer and amount on purpose
rows = []
for n in range(60):
    cust = CUSTOMERS[3] if n < 2 else rng.choice(CUSTOMERS)
    amount = 1200.00 if n < 2 else round(rng.uniform(250, 9500), 2)
    issued = pd.Timestamp("2025-09-01") + pd.Timedelta(days=rng.randrange(60))
    rows.append({"invoice_no": f"INV-2025-{401 + n:04d}", "customer": cust,
                 "issued": issued.date(), "amount": amount})
inv = pd.DataFrame(rows)

# invoice 0 is paid by name only (ambiguous: twin invoice 1 stays open)
others = [i for i in rng.sample(range(60), 60) if i > 1]
plan = [(0, "name")]
kinds = ["ref"] * 28 + ["name"] * 11 + ["short"] * 4 + ["wrongpayer"] * 2
plan += list(zip(others[:45], kinds))

REF_STYLES = ["{no}", "{no}", "inv {y} {s}", "{y}{s}", "TRF 88{k} {no}",
              "Payment for invoice {y}-{s}", "INV{y}{s} thanks"]
NAME_REFS = ["Thanks", "Services Sept", "Monthly payment", "On account"]

pays, truth = [], []
for pid, (i, kind) in enumerate(plan, start=1):
    r = inv.iloc[i]
    no, amount = r["invoice_no"], float(r["amount"])
    y, s = no.split("-")[1:]
    payer = mangle(r["customer"])
    ref = rng.choice(NAME_REFS)
    if kind != "name":
        ref = rng.choice(REF_STYLES).format(no=no, y=y, s=s,
                                            k=rng.randrange(100, 999))
    if kind == "short":
        amount = round(amount * 0.5, 2)
    if kind == "wrongpayer":
        payer = "COBALT HOLDINGS"
    when = pd.Timestamp(r["issued"]) + pd.Timedelta(days=rng.randrange(5, 40))
    pays.append({"payment_id": f"P{pid:03d}", "date": when.date(),
                 "payer": payer, "reference": ref, "amount": amount})
    truth.append({"payment_id": f"P{pid:03d}", "invoice_no": no})

# three payments that belong to no invoice
for payer, ref, amount in [("J SMITH", "refund?", 87.50),
                           ("LUMEN EVENTS", "deposit", 2500.00),
                           ("BANK INTEREST", "interest Q3", 12.34)]:
    pid = len(pays) + 1
    pays.append({"payment_id": f"P{pid:03d}", "date": "2025-10-31",
                 "payer": payer, "reference": ref, "amount": amount})
    truth.append({"payment_id": f"P{pid:03d}", "invoice_no": ""})

inv.to_csv("invoices.csv", index=False)
pd.DataFrame(pays).sample(frac=1, random_state=7).to_csv(
    "payments.csv", index=False)
pd.DataFrame(truth).to_csv("truth.csv", index=False)
print(f"invoices.csv: {len(inv)} open invoices, "
      f"${inv['amount'].sum():,.2f} outstanding")
print(f"payments.csv: {len(pays)} bank payments, "
      f"${sum(p['amount'] for p in pays):,.2f} received")
