import pandas as pd

df = pd.read_csv("tickets_week47.csv", parse_dates=["Created", "Resolved"])
df["Hours"] = (df["Resolved"] - df["Created"]).dt.total_seconds() / 3600
open_count = df["Resolved"].isna().sum()
within_24h = (df["Hours"] <= 24).mean() * 100

by_cat = (df.groupby("Category")
            .agg(Tickets=("TicketID", "count"),
                 Median_hours=("Hours", "median"),
                 Open=("Resolved", lambda s: s.isna().sum()))
            .sort_values("Tickets", ascending=False).round(1))

CELL = "padding:6px 10px"
BOX = ("display:inline-block;margin:0 12px 12px 0;padding:12px 16px;"
       "background:#F4F6FA;border-radius:8px")

def kpi(value, label, color="#222"):
    return (f'<div style="{BOX}"><b style="font-size:22px;color:{color}">'
            f"{value}</b><br>{label}</div>")

def bar(value, top):
    width = int(220 * value / top)
    return (f'<div style="background:#3DD6C4;height:14px;'
            f'width:{width}px;border-radius:3px"></div>')

rows = "".join(
    f"<tr><td style='{CELL}'>{r.Index}</td><td style='{CELL}'>{r.Tickets}</td>"
    f"<td style='{CELL}'>{bar(r.Tickets, by_cat.Tickets.max())}</td>"
    f"<td style='{CELL}'>{r.Median_hours}</td>"
    f"<td style='{CELL};color:{'#C0392B' if r.Open else '#333'}'>{r.Open}</td></tr>"
    for r in by_cat.itertuples())

head = "".join(f"<th style='{CELL}'>{h}</th>"
               for h in ["Category", "Tickets", "", "Median h", "Open"])
html = (
    '<html><body style="font-family:Arial,sans-serif;color:#222;max-width:640px">'
    "<h2>Support report · week 47</h2>"
    '<p style="color:#666">16–22 Nov 2026 · from tickets_week47.csv</p>'
    + kpi(len(df), "tickets")
    + kpi(f"{within_24h:.0f}%", "resolved in 24 h")
    + kpi(open_count, "still open", "#C0392B")
    + '<table style="border-collapse:collapse;font-size:14px">'
    + f'<tr style="background:#1B2B44;color:#fff">{head}</tr>{rows}'
    + "</table></body></html>")

open("report_week47.html", "w").write(html)
print(f"{len(df)} tickets · {within_24h:.1f}% within 24 h · {open_count} open")
print(by_cat.to_string())
print("Saved report_week47.html")
