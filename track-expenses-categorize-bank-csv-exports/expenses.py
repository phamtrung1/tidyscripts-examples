"""Load bank CSV exports and categorize them with keyword rules."""
from pathlib import Path

import pandas as pd


def load_exports(folder="bank"):
    frames = []
    for path in sorted(Path(folder).glob("checking_*.csv")):
        df = pd.read_csv(path)
        df["date"] = pd.to_datetime(df["Date"], format="%m/%d/%Y")
        df["amount"] = df["Amount"]          # already signed: out < 0
        df["account"] = "Checking"
        frames.append(df)
    for path in sorted(Path(folder).glob("card_*.csv")):
        df = pd.read_csv(path)
        df["date"] = pd.to_datetime(df["Trans. Date"], format="%Y-%m-%d")
        debit = df["Debit"].fillna(0)
        df["amount"] = df["Credit"].fillna(0) - debit   # charge = out
        df["account"] = "Card"
        frames.append(df)
    df = pd.concat(frames, ignore_index=True)
    df["description"] = df["Description"].str.strip()
    cols = ["date", "account", "description", "amount"]
    return df[cols].sort_values("date", ignore_index=True), len(frames)


def apply_rules(df, rules):
    """First matching rule wins, so put specific patterns first."""
    df = df.copy()
    df["category"] = pd.NA
    df["group"] = pd.NA
    text = df["description"].str.upper()
    for rule in rules.itertuples():
        hit = text.str.contains(rule.pattern.upper(), regex=False)
        hit &= df["category"].isna()
        if hit.any():
            df.loc[hit, "category"] = rule.category
            df.loc[hit, "group"] = rule.group
    return df


def merchant_key(description):
    """'TRADER JOE'S #5521' -> 'TRADER JOE'S' (drop store numbers)."""
    words = [w for w in description.split()
             if not any(ch.isdigit() for ch in w)]
    return " ".join(words) or description
