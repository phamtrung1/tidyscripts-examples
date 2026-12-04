"""A messy customer list merged from three sources (synthetic people, fixed seed)."""
import random
import pandas as pd

random.seed(12)
people = [("Maria", "Gonzalez"), ("James", "O'Neill"), ("Aisha", "Rahman"), ("Tom", "Van der Berg"),
          ("Lena", "McAllister"), ("Kenji", "Watanabe"), ("Sara", "Lind"), ("David", "Okoro"),
          ("Priya", "Nair"), ("Lucas", "Moreau"), ("Emma", "Schultz"), ("Noah", "Becker")]
def messy_name(f, l):
    return random.choice([f"{f} {l}", f"{l.upper()}, {f}", f"  {f.lower()} {l.lower()} ", f"{f}  {l}"])
def messy_phone(n):
    d = f"{n:010d}"
    return random.choice([f"({d[:3]}) {d[3:6]}-{d[6:]}", f"{d[:3]}.{d[3:6]}.{d[6:]}", f"+1 {d[:3]} {d[3:6]} {d[6:]}",
                          f"{d[:3]}-{d[3:6]}-{d[6:]}", f"{d}", f"{d[3:6]}-{d[6:]}"])
rows = []
for i, (f, l) in enumerate(people):
    phone = 2125550100 + i
    email = f"{f.lower()}.{l.lower().replace(' ', '').replace(chr(39), '')}@example.com"
    for _ in range(random.choice([1, 1, 2])):          # some customers appear twice
        rows.append({"Name": messy_name(f, l), "Phone": messy_phone(phone),
                     "Email": random.choice([email, email.upper(), f" {email} "])})
rows.append({"Name": "Test Customer", "Phone": "n/a", "Email": "test@@example"})
pd.DataFrame(rows).to_csv("customers_merged.csv", index=False)
print(f"Wrote customers_merged.csv: {len(rows)} rows from 3 sources")
