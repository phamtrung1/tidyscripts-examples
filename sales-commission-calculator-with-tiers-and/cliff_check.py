"""Shows why marginal tiers beat 'whole amount at the new rate' tiers."""
from commission import TIERS, commission

QUOTA = 100000


def cliff(sales, quota):
    """Naive version: the rate of the band you land in applies to everything."""
    for upto, rate in TIERS:
        if upto is None or sales <= upto * quota:
            return round(sales * rate, 2)


for sales in (99000, 100000, 101000, 150000, 151000):
    c, m = cliff(sales, QUOTA), commission(sales, QUOTA)
    print(f"sales {sales:>7,}: cliff {c:>9,.2f}   marginal {m:>9,.2f}")
print("Cliff pays +%.2f for one extra $1,000 near quota; marginal pays +%.2f"
      % (cliff(101000, QUOTA) - cliff(100000, QUOTA),
         commission(101000, QUOTA) - commission(100000, QUOTA)))
