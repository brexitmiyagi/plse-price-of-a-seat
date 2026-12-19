import os, csv

HERE = os.path.dirname(os.path.abspath(__file__))

# Scenario tree for Pulse. The probabilities are my judgement, not data.
# Value per share for the sales scenarios reuses the same maths as what_has_to_be_true.py:
# 2033 sales x BSX EV/sales, discounted back 7 years at 12%, plus cash, over today's shares.

inp = {}
with open(os.path.join(HERE, "..", "data", "inputs.csv")) as f:
    for row in csv.DictReader(f):
        inp[row["item"]] = float(row["value"])

price = inp["plse_close_2026_12_18"]
shares = inp["plse_shares_2026_11_02"] / 1e6
cash = inp["plse_cash_and_securities_2026_09_30"]
mult = inp["bsx_ev_sales_ttm"]
disc = 1 / 1.12 ** 7

def per_share_from_sales(sales_2033):
    return (sales_2033 * mult * disc + cash) / shares

# a takeout is priced today-ish (2028), so discount only 1.25 years
def per_share_from_takeout(ev):
    return (ev / 1.12 ** 1.25 + cash) / shares

farapulse_100 = inp["farapulse_upfront_2021"] / (1 - inp["farapulse_prior_stake"])
affera = inp["affera_reported_price_2022"]

scen = [
    ("Strategic buys the whole company in 2028 at $5.0B EV (5.4x Affera)", 0.10, per_share_from_takeout(5000)),
    ("Partner route works, 2033 sales $1.2B", 0.30, per_share_from_sales(1200)),
    ("Approved, slow independent ramp, 2033 sales $500M", 0.35, per_share_from_sales(500)),
    ("Delay or safety problem, 2033 sales $150M", 0.25, per_share_from_sales(150)),
]

print(f"price {price:.2f}  shares {shares:.2f}m  cash ${cash:.1f}m  BSX EV/sales {mult}x")
print(f"precedents: Farapulse 100% implied ${farapulse_100:.0f}m, Affera reported ${affera:.0f}m")
tot = 0
for name, p, v in scen:
    tot += p * v
    print(f"{p:>4.0%}  ${v:6.2f}  {name}")
print(f"probability-weighted value ${tot:.2f} vs price ${price:.2f} ({tot/price-1:+.0%})")
be = (price * shares - cash) / disc / mult
print(f"2033 sales needed to justify today's price at 12%: ${be:,.0f}m")
print("note: no dilution assumed, which flatters every scenario except the takeout")
