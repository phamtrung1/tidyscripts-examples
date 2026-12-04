"""Builds a one-page weekly PDF report with charts from data/orders.xlsx."""
from pathlib import Path

import pandas as pd
from fpdf import FPDF

from charts import bar_chart, line_chart

df = pd.read_excel("data/orders.xlsx", parse_dates=["date"])
df["week"] = df["date"].dt.to_period("W-SUN")      # Monday to Sunday
weeks = sorted(df["week"].unique())
if weeks[-1].end_time.normalize() > df["date"].max():
    print(f"Skipping partial week starting {weeks[-1].start_time:%a %d %b}")
    weeks = weeks[:-1]
this_wk, last_wk = weeks[-1], weeks[-2]
label = f"{this_wk.start_time:%G-W%V}"
live = df[df["status"] != "cancelled"]


def kpis(week):
    wk = live[live["week"] == week]
    cancelled = (df[df["week"] == week]["status"] == "cancelled").sum()
    return {"Revenue": wk["amount"].sum(), "Orders": len(wk),
            "Avg order": wk["amount"].mean(), "Cancelled": int(cancelled)}


now, before = kpis(this_wk), kpis(last_wk)
change = {k: (now[k] - before[k]) / (before[k] or 1) * 100 for k in now}

out = Path("out")
out.mkdir(exist_ok=True)
daily = live[live["week"] == this_wk].groupby("date")["amount"].sum()
bar_chart([f"{d:%a}" for d in daily.index], list(daily),
          "Revenue by day this week", out / "daily.png")
trend = live[live["week"].isin(weeks)].groupby("week")["amount"].sum()
line_chart([f"W{w.start_time:%V}" for w in trend.index], list(trend),
           "Weekly revenue, last 8 weeks", out / "trend.png")
regions = live[live["week"].isin([this_wk, last_wk])].pivot_table(
    index="region", columns="week", values="amount", aggfunc="sum")


class Report(FPDF):
    def footer(self):
        self.set_y(-12)
        self.set_font("Helvetica", size=8)
        self.cell(0, 5, f"Weekly sales report {label} - page {self.page_no()}",
                  align="C")


pdf = Report()
pdf.add_page()
pdf.set_font("Helvetica", "B", 18)
pdf.cell(0, 10, f"Weekly Sales Report - {label}", new_x="LMARGIN",
         new_y="NEXT")
pdf.set_font("Helvetica", size=10)
pdf.cell(0, 6, f"{this_wk.start_time:%d %b} to {this_wk.end_time:%d %b %Y}"
         " - compared with the previous week", new_x="LMARGIN", new_y="NEXT")
pdf.ln(3)
fmt = {"Revenue": "${:,.0f}", "Orders": "{:,}", "Avg order": "${:,.2f}",
       "Cancelled": "{}"}
for name, value in now.items():                 # four KPI boxes in a row
    x = pdf.get_x()
    pdf.set_font("Helvetica", size=9)
    pdf.cell(45, 6, name, border="LTR", new_x="LEFT", new_y="NEXT")
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(45, 9, fmt[name].format(value), border="LR", new_x="LEFT",
             new_y="NEXT")
    pdf.set_font("Helvetica", size=8)
    pdf.cell(45, 5, f"{change[name]:+.1f}% vs last week", border="LBR")
    pdf.set_xy(x + 47.5, pdf.get_y() - 15)
pdf.ln(22)
pdf.image(str(out / "daily.png"), w=170)
pdf.image(str(out / "trend.png"), w=170)
pdf.ln(3)
pdf.set_font("Helvetica", size=10)
with pdf.table(col_widths=(40, 50, 50, 40), text_align="RIGHT") as table:
    table.row(["Region", "Last week", "This week", "Change"])
    for region, r in regions.iterrows():
        pct = (r[this_wk] - r[last_wk]) / r[last_wk] * 100
        table.row([region, f"${r[last_wk]:,.0f}", f"${r[this_wk]:,.0f}",
                   f"{pct:+.1f}%"])

path = out / f"weekly_report_{label}.pdf"
pdf.output(str(path))
print(f"Report week: {label} ({this_wk.start_time:%d %b} to "
      f"{this_wk.end_time:%d %b})")
for name, value in now.items():
    print(f"  {name:<10} {fmt[name].format(value):>10}  "
          f"{change[name]:+6.1f}% vs last week")
print(f"Saved {path} ({path.stat().st_size / 1024:.0f} KB)")
