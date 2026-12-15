import argparse
from decimal import Decimal

p = argparse.ArgumentParser()
p.add_argument("--total", type=int, required=True)
p.add_argument("--failed", type=int, required=True)
p.add_argument("--target", type=Decimal, required=True, help="percent, e.g. 99.9")
a = p.parse_args()
if a.total <= 0 or not 0 <= a.failed <= a.total or not Decimal(0) < a.target < Decimal(100):
    p.error("invalid counts or target")
error_fraction = Decimal(a.failed) / a.total
allowed_fraction = 1 - a.target / 100
print(f"availability={(1-error_fraction)*100:.3f}%")
print(f"allowed_errors={a.total*allowed_fraction:.3f}")
print(f"burn_rate={error_fraction/allowed_fraction:.3f}x")
