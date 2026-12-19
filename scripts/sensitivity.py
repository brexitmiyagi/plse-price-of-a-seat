import os, csv

HERE = os.path.dirname(os.path.abspath(__file__))

# Two grids so nobody has to trust one cell.
# Grid 1: 2033 sales needed to justify today's price, by exit multiple and discount rate.
# Grid 2: value per share for a given 2033 sales level, same axes.
# Multiples: BSX today (3.65x), a midpoint, BSX 5-year average (6.74x), and a 9x "hot medtech" case.

inp = {}
with open(os.path.join(HERE, "..", "data", "inputs.csv")) as f:
    for row in csv.DictReader(f):
        inp[row["item"]] = float(row["value"])

price = inp["plse_close_2026_12_18"]
shares = inp["plse_shares_2026_11_02"] / 1e6
cash = inp["plse_cash_and_securities_2026_09_30"]
years = 7  # end 2026 to 2033

mults = [inp["bsx_ev_sales_ttm"], 5.0, inp["bsx_ev_sales_5y_avg"], 9.0]
rates = [0.10, 0.12, 0.14]

ev_today = price * shares - cash
print(f"EV today ${ev_today:,.0f}m at ${price}")
print("\n2033 sales needed ($m) to justify today's price")
print("disc   " + "".join(f"{m:>9.2f}x" for m in mults))
for r in rates:
    print(f"{r:.0%}   " + "".join(f"{ev_today*(1+r)**years/m:>10,.0f}" for m in mults))

for s in [500, 1000]:
    print(f"\nvalue per share if 2033 sales = ${s:,}m (no dilution)")
    print("disc   " + "".join(f"{m:>9.2f}x" for m in mults))
    for r in rates:
        print(f"{r:.0%}   " + "".join(f"{(s*m/(1+r)**years+cash)/shares:>10.2f}" for m in mults))

print(f"\nfor scale: one published 2033 estimate exists, ${334}m (Seeking Alpha consensus, 1 analyst)")
print(f"BSX whole EP business 2025: ${inp['bsx_ep_2025']:,.0f}m")
