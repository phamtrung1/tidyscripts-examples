"""Create a synthetic CRM export with messy full names (fixed seed)."""
import csv
import random

rng = random.Random(56)

FIRST = ["John", "Maria", "Wei", "Aisha", "James", "Olivia", "Liam", "Sofia",
         "Noah", "Emma", "Carlos", "Priya", "Daniel", "Grace", "Omar", "Hannah",
         "Lucas", "Chloe", "Ethan", "Mia", "Samuel", "Ivy", "Felix", "Nora"]
MIDDLE = ["Ann", "Marie", "Lee", "Jean", "Rose", "James"]
LAST = ["Smith", "Johnson", "Brown", "Taylor", "Wilson", "Clark", "Lewis",
        "Walker", "Hall", "Young", "King", "Wright", "Scott", "Green", "Baker",
        "Adams", "Nelson", "Carter", "Mitchell", "Perez", "Garcia-Lopez"]
PARTICLE = ["de la Cruz", "van der Berg", "da Silva", "del Rio", "von Braun"]
CASE_LAST = ["O'Neil", "McDonald", "McGrath", "de la Cruz", "Garcia-Lopez",
             "van der Berg", "D'Angelo", "Smith"]
SINGLE = ["Madonna", "Prince", "Cher"]
TITLES = ["Dr.", "Mr.", "Mrs.", "Ms.", "Prof."]
SUFFIXES = ["Jr.", "Sr.", "III"]
CREDS = ["PhD", "MD", "CPA", "MBA"]
KINDS = {"plain": 30, "comma": 14, "middle": 12, "particle": 8, "title": 9,
         "suffix": 6, "credential": 6, "caps": 9, "spaces": 4, "single": 2}


def build(kind):
    first, last = rng.choice(FIRST), rng.choice(LAST)
    if kind == "plain":
        return f"{first} {last}", first, last
    if kind == "comma":
        return f"{last}, {first}", first, last
    if kind == "middle":
        first = f"{first} {rng.choice(MIDDLE)}"
        return f"{first} {last}", first, last
    if kind == "particle":
        last = rng.choice(PARTICLE)
        return f"{first} {last}", first, last
    if kind == "title":
        return f"{rng.choice(TITLES)} {first} {last}", first, last
    if kind == "suffix":
        return f"{first} {last} {rng.choice(SUFFIXES)}", first, last
    if kind == "credential":
        return f"{first} {last}, {rng.choice(CREDS)}", first, last
    if kind == "caps":
        last = rng.choice(CASE_LAST)
        text = f"{first} {last}"
        shout = text.upper() if rng.random() < 0.5 else text.lower()
        return shout, first, last
    if kind == "spaces":
        return f"  {first}   {last} ", first, last
    one = rng.choice(SINGLE)
    return one, one, ""


names = list(KINDS)
weights = list(KINDS.values())
with open("contacts.csv", "w", newline="") as f_c, \
        open("truth.csv", "w", newline="") as f_t:
    wc, wt = csv.writer(f_c), csv.writer(f_t)
    wc.writerow(["id", "full_name", "email"])
    wt.writerow(["id", "first", "last", "kind"])
    for i in range(1, 401):
        kind = rng.choices(names, weights)[0]
        raw, first, last = build(kind)
        email = f"contact{i}@example.com"
        wc.writerow([i, raw, email])
        wt.writerow([i, first, last, kind])

print("Wrote contacts.csv (400 rows) and truth.csv (answer key)")
