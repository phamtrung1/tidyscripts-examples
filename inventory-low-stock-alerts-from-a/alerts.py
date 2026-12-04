import json
from email.message import EmailMessage
from pathlib import Path
import pandas as pd
from openpyxl.styles import PatternFill

NUM = ["on_hand", "reorder_point"]
stock = pd.read_excel("inventory.xlsx", sheet_name="Stock",
                      dtype={c: str for c in NUM})
sales = pd.read_excel("inventory.xlsx", sheet_name="Sales")
print(f"Read {len(stock)} SKUs and {len(sales)} sales lines")

for col in NUM:
    text = stock[col].astype(str).str.strip()
    stock[col] = pd.to_numeric(text, errors="coerce")

days = sales["date"].nunique()
use = sales.groupby("sku")["qty"].sum() / days
stock["daily_use"] = stock["sku"].map(use).fillna(0).round(1)
stock["days_left"] = (stock["on_hand"] / stock["daily_use"]).round(1)


def status(row):
    if pd.isna(row.on_hand) or pd.isna(row.reorder_point):
        return "CHECK"
    if row.on_hand <= 0:
        return "OUT"
    if row.on_hand <= row.reorder_point:
        return "LOW"
    return "OK"


stock["status"] = stock.apply(status, axis=1)
stock["rank"] = stock["status"].map({"OUT": 0, "LOW": 1, "CHECK": 2})
alerts = stock[stock["status"] != "OK"].sort_values(["rank", "days_left"])
print(stock["status"].value_counts().to_string())

seen_file = Path("alerted.json")
seen = set(json.loads(seen_file.read_text())) if seen_file.exists() else set()
new = alerts[~alerts["sku"].isin(seen)]
cleared = sorted(seen - set(alerts["sku"]))
seen_file.write_text(json.dumps(sorted(alerts["sku"])))
print(f"New alerts: {len(new)}  still open: {len(alerts) - len(new)}  "
      f"cleared: {len(cleared)} {cleared}")

cols = ["sku", "item", "supplier", "on_hand", "reorder_point",
        "daily_use", "days_left", "reorder_qty", "status"]
fills = {"OUT": "F4B6B6", "LOW": "FCE4B0", "CHECK": "D9D9D9"}
with pd.ExcelWriter("low_stock_alerts.xlsx", engine="openpyxl") as xl:
    alerts[cols].to_excel(xl, sheet_name="Alerts", index=False)
    ws = xl.sheets["Alerts"]
    for row in ws.iter_rows(min_row=2):
        color = fills[row[-1].value]
        for cell in row:
            cell.fill = PatternFill("solid", fgColor=color)
    ws.freeze_panes = "A2"


def action(r):
    if r.status == "CHECK":
        return "recount / fix the sheet"
    return f"order {r.reorder_qty} from {r.supplier}"


if len(new):
    msg = EmailMessage()
    msg["Subject"] = f"Stock alert: {len(new)} new item(s) need action"
    msg["From"] = "stock-bot@example.com"
    msg["To"] = "purchasing@example.com"
    msg.set_content("\n".join(
        f"{r.status:<5} {r.sku} {r.item:<15} {action(r)}"
        for r in new.itertuples()))
    Path("alert.eml").write_bytes(bytes(msg))
    print(f"Drafted alert.eml: {msg['Subject']}")
    print(msg.get_content().rstrip())
else:
    print("Nothing new since last run: no email drafted.")
