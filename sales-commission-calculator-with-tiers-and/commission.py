"""Tiered sales commission with a per-rep cap."""
import pandas as pd

# (attainment up to, rate): each rate applies only to the slice in its band
TIERS = [(1.0, 0.06), (1.5, 0.09), (None, 0.12)]
CAP = 25000.00


def commission(sales, quota):
    """Marginal tiers: every dollar earns the rate of the band it falls in."""
    pay, floor = 0.0, 0.0
    for upto, rate in TIERS:
        ceiling = float("inf") if upto is None else upto * quota
        pay += max(0.0, min(sales, ceiling) - floor) * rate
        floor = ceiling
    return round(pay, 2)


def main():
    deals = pd.read_csv("data/deals.csv", parse_dates=["close_date"])
    quotas = pd.read_csv("data/quotas.csv")
    net = deals.groupby("rep", as_index=False)["amount"].sum()
    df = quotas.merge(net, on="rep").rename(columns={"amount": "net_sales"})
    df["attainment"] = df["net_sales"] / df["quota"]
    df["raw"] = [commission(s, q) for s, q in zip(df.net_sales, df.quota)]
    df["paid"] = df["raw"].clip(upper=CAP)
    df["lost_to_cap"] = df["raw"] - df["paid"]

    # sanity checks against numbers worked out by hand
    assert commission(100000, 100000) == 6000.00
    assert commission(120000, 100000) == 7800.00
    assert commission(200000, 100000) == 6000 + 4500 + 6000
    assert commission(-500, 100000) == 0.0

    show = df.sort_values("attainment", ascending=False).copy()
    show["attainment"] = (show["attainment"] * 100).round(0).astype(int)
    print(show[["rep", "quota", "net_sales", "attainment", "raw", "paid"]]
          .to_string(index=False, float_format=lambda x: f"{x:,.2f}"))
    capped = int((df.lost_to_cap > 0).sum())
    print(f"\nReps over cap: {capped} of {len(df)}")
    print(f"Raw total:  ${df.raw.sum():,.2f}")
    print(f"Paid total: ${df.paid.sum():,.2f}")
    print(f"Saved by cap: ${df.lost_to_cap.sum():,.2f}")

    with pd.ExcelWriter("commission_q3.xlsx", engine="openpyxl") as xw:
        df.to_excel(xw, sheet_name="Payout", index=False)
        deals.to_excel(xw, sheet_name="Deals", index=False)
    print("Saved commission_q3.xlsx")


if __name__ == "__main__":
    main()
