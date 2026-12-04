import re
import pandas as pd

df = pd.read_csv("customers_merged.csv", dtype=str, keep_default_na=False)

def clean_name(raw):
    name = " ".join(raw.split())
    if "," in name:
        last, first = [part.strip() for part in name.split(",", 1)]
        name = f"{first} {last}"
    if name.islower():
        return name.title()
    return " ".join(w.title() if w.isupper() else w for w in name.split())

def clean_phone(raw):
    digits = re.sub(r"\D", "", raw)
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]
    if len(digits) != 10:
        return None
    return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"

EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$")

df["Name"] = df["Name"].map(clean_name)
df["Phone"] = df["Phone"].map(clean_phone)
df["Email"] = df["Email"].str.strip().str.lower()
df["Email valid"] = df["Email"].str.match(EMAIL)

needs_review = df[df["Phone"].isna() | ~df["Email valid"]]
clean = df.drop(index=needs_review.index).drop_duplicates(subset="Email")

print(f"Rows in: {len(df)} · clean unique customers: {len(clean)}"
      f" · needs review: {len(needs_review)}")
print(clean.head(6).to_string(index=False))
print("NEEDS REVIEW:")
print(needs_review.to_string(index=False))
clean.drop(columns="Email valid").to_csv("customers_clean.csv", index=False)
needs_review.to_csv("customers_review.csv", index=False)
