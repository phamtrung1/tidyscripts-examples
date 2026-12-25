"""Builds the synthetic 'database' that our fake REST API will serve."""
import json
import random

random.seed(46)
PLANS = ["Free", "Pro", "Team", "Enterprise"]
TAGS = ["billing", "login", "export", "bug", "feature", "api"]
NAMES = ["Acme Ltd", "Birch & Co", "Cobalt Inc", "Delta Foods", "Ember Labs",
         "Fjord Travel", "Gale Retail", "Harbor Legal", "Iris Health",
         "Juno Media", "Kite Logistics", "Lumen Energy"]

tickets = []
for i in range(237):
    status = random.choices(["open", "pending", "solved", "closed"],
                            [3, 2, 4, 3])[0]
    done = status in ("solved", "closed")
    tickets.append({
        "id": 1001 + i,
        "created_at": f"2026-{random.choice([10, 11])}-"
                      f"{random.randint(1, 28):02d}",
        "status": status,
        "priority": random.choices(["low", "normal", "high", "urgent"],
                                   [3, 5, 2, 1])[0],
        "hours_to_resolve": round(random.uniform(0.5, 72), 1) if done
        else None,
        "customer": {"id": 500 + random.randint(0, 11),
                     "plan": random.choice(PLANS)},
        "tags": random.sample(TAGS, random.randint(1, 3)),
    })
for t in tickets:
    t["customer"]["name"] = NAMES[t["customer"]["id"] - 500]

with open("api_data.json", "w") as f:
    json.dump(tickets, f)
print(f"Created api_data.json with {len(tickets)} synthetic tickets")
print("First record:")
print(json.dumps(tickets[0], indent=2))
