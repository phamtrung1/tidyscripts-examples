"""Export real numbers from low_stock_alerts.xlsx for the video."""
import json
import pandas as pd

alerts = pd.read_excel("low_stock_alerts.xlsx", sheet_name="Alerts")
print(f"Alerts sheet: {len(alerts)} rows")
print(alerts["status"].value_counts().to_string())

low = alerts[alerts["status"] == "LOW"].sort_values("days_left")
bars = [{"label": f"{r.sku} {r.item}", "value": float(r.days_left)}
        for r in low.itertuples()]
with open("bars_days_left.json", "w") as f:
    json.dump(bars, f)
print(f"Wrote bars_days_left.json ({len(bars)} LOW items)")

preview = alerts[["sku", "item", "on_hand", "reorder_point",
                  "days_left", "status"]].head(9).copy()
for col in ["on_hand", "reorder_point"]:
    preview[col] = preview[col].astype("Int64")
preview.to_csv("alerts_preview.csv", index=False)
print(f"Wrote alerts_preview.csv ({len(preview)} rows)")
