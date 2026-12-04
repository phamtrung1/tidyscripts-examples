"""Create a synthetic invoice export (fixed seed) for the aging demo."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(44)
customers = ["Acme Print", "Birch Dental", "Cedar Cafe", "Delta Freight",
             "Elm Studio", "Fjord Foods", "Granite Law", "Harbor Gym"]
N = 120
AS_OF = pd.Timestamp("2025-06-30")

issued = AS_OF - pd.to_timedelta(rng.integers(1, 200, N), unit="D")
terms = rng.choice([15, 30, 45], N)
amount = rng.integers(200, 6000, N).astype(float)
kind = rng.choice(["paid", "part", "open"], N, p=[0.45, 0.15, 0.40])
paid = np.where(kind == "paid", amount,
                np.where(kind == "part", (amount * 0.4).round(2), 0.0))

df = pd.DataFrame({
    "invoice_id": [f"INV-{1001 + i}" for i in range(N)],
    "customer": rng.choice(customers, N),
    "invoice_date": issued.strftime("%Y-%m-%d"),
    "due_date": (issued + pd.to_timedelta(terms, unit="D")).strftime("%Y-%m-%d"),
    "amount": amount,
    "paid": paid,
})
df.to_csv("invoices.csv", index=False)
print(f"Wrote invoices.csv with {len(df)} invoices")
print(f"Report date: {AS_OF:%Y-%m-%d}")
