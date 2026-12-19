import os, csv

HERE = os.path.dirname(os.path.abspath(__file__))

# Same deal, two holders. Duggan's cost is his 13D Item 3 figure over his 13D share count.
# Today's buyer pays the 18 Dec 2026 close. A deal is valued on enterprise value plus cash.

inp = {}
with open(os.path.join(HERE, "..", "data", "inputs.csv")) as f:
    for row in csv.DictReader(f):
        inp[row["item"]] = float(row["value"])

price = inp["plse_close_2026_12_18"]
shares = inp["plse_shares_2026_11_02"]
cash = inp["plse_cash_and_securities_2026_09_30"] * 1e6
d_cost = inp["duggan_cost_usd"] / inp["duggan_shares_2026_05_11"]

breakeven_ev = d_cost * shares - cash
print(f"Duggan cost per share ${d_cost:.2f}")
print(f"company value at which Duggan breaks even: equity ${d_cost*shares/1e6:,.0f}m, EV ${breakeven_ev/1e6:,.0f}m")
far = inp["farapulse_upfront_2021"] / (1 - inp["farapulse_prior_stake"])
print(f"Farapulse 100% implied ${far:,.0f}m, Affera reported ${inp['affera_reported_price_2022']:,.0f}m")
print(f"today's EV ${(price*shares-cash)/1e6:,.0f}m")
print()
print(f"{'deal EV':>10} {'per share':>10} {'Duggan':>8} {'buyer at $' + format(price,'.2f'):>16}")
for ev in [616, 925, 1500, 2000, 2500, 3000, 3366, 4000, 5000]:
    ps = (ev * 1e6 + cash) / shares
    print(f"${ev:>8,}m ${ps:>9.2f} {ps/d_cost:>7.1f}x {ps/price-1:>+15.0%}")
