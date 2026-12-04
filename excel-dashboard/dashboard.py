import json
import pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import BarChart, LineChart, Reference

df = pd.read_csv("sales.csv", parse_dates=["Date"])
df["Revenue"] = df["Units"] * df["Unit price"]
df["Month"] = df["Date"].dt.strftime("%Y-%m")
by_month = df.pivot_table(values="Revenue", index="Month", columns="Region", aggfunc="sum", fill_value=0)
by_region = df.pivot_table(values="Revenue", index="Region", aggfunc="sum").sort_values("Revenue", ascending=False)
kpis = pd.DataFrame({"KPI": ["Revenue", "Orders", "Avg order"],
                     "Value": [df["Revenue"].sum(), len(df), df["Revenue"].mean()]})

with pd.ExcelWriter("dashboard.xlsx") as xl:
    kpis.to_excel(xl, sheet_name="Dashboard", index=False)
    by_region.to_excel(xl, sheet_name="Dashboard", startrow=5)
    by_month.to_excel(xl, sheet_name="Dashboard", startrow=12)
    df.to_excel(xl, sheet_name="Data", index=False)

wb = load_workbook("dashboard.xlsx")
ws = wb["Dashboard"]
bar = BarChart(); bar.title = "Revenue by region"; bar.legend = None
bar.add_data(Reference(ws, min_col=2, min_row=6, max_row=6 + len(by_region)), titles_from_data=True)
bar.set_categories(Reference(ws, min_col=1, min_row=7, max_row=6 + len(by_region)))
ws.add_chart(bar, "H2")
line = LineChart(); line.title = "Monthly revenue by region"
line.add_data(Reference(ws, min_col=2, max_col=5, min_row=13, max_row=13 + len(by_month)), titles_from_data=True)
line.set_categories(Reference(ws, min_col=1, min_row=14, max_row=13 + len(by_month)))
ws.add_chart(line, "H18")
for row in ws.iter_rows(min_row=2, max_row=13 + len(by_month), min_col=2, max_col=5):
    for cell in row:
        if isinstance(cell.value, (int, float)):
            cell.number_format = "#,##0"
ws["B4"].number_format = "#,##0.00"
ws.column_dimensions["A"].width = 14
wb["Data"].auto_filter.ref = wb["Data"].dimensions
wb["Data"].freeze_panes = "A2"
wb.save("dashboard.xlsx")

json.dump([{"label": r, "value": round(v)} for r, v in by_region["Revenue"].items()], open("bars_region.json", "w"))
print(f"Orders: {len(df)} · revenue: ${df['Revenue'].sum():,.0f} · months: {len(by_month)}")
print(by_region.round(0).to_string())
print("Saved dashboard.xlsx: Dashboard (KPIs, 2 pivots, 2 charts) + Data (filter, frozen header)")
