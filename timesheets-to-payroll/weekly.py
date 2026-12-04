import pandas as pd
exec(open("payroll.py").read().split("pay = weekly")[0])
w = weekly[weekly["Employee"].isin(["Dev Patel", "Felix Wong"])].copy()
w["Week"] = w["Week"].astype(str).str[:10]
print(w.round(2).to_string(index=False))
