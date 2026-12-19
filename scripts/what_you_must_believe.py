import os, csv

HERE = os.path.dirname(os.path.abspath(__file__))

# The "what you must believe" grid.
# Rows: worldwide end-market sales of Pulse's catheter in 2033 (whoever sells it).
# Columns: the share of those sales that reaches Pulse, by deal structure.
# Each cell is a DCF to 2035 with 3% terminal growth, discounted to today, per share.
# Assumptions are deliberately generous to the bull: equity is raised at today's price,
# no upfront or milestone payments are needed to make the grid work (they're noted separately),
# partner columns ramp like half of Farapulse's US launch, the direct column ramps like Abbott's Volt.

inp = {}
with open(os.path.join(HERE, "..", "data", "inputs.csv")) as f:
    for row in csv.DictReader(f):
        inp[row["item"]] = float(row["value"])

price = inp["plse_close_2026_12_18"]
shares0 = inp["plse_shares_2026_11_02"] / 1e6 + 29 / price
cash0 = inp["plse_cash_and_securities_2026_09_30"] - 18 + 29
years = list(range(2027, 2036))
fast = dict(zip(years, [0, 104, 741, 990, 1069, 1155, 1247, 1347, 1455]))  # half of Farapulse's US ramp, $m
slow = dict(zip(years, [0, 30, 170, 314, 420, 500, 560, 600, 630]))      # Volt-like late entrant, $m
# Partners carry the product on the fast ramp; Pulse alone gets the slow ramp. Both are scaled to hit the same 2033 row.
norm_fast = {y: v / fast[2033] for y, v in fast.items()}
norm_slow = {y: v / slow[2033] for y, v in slow.items()}

structures = {
    # name: (share of end sales to Pulse, gross margin at scale, fixed opex $m, variable opex % of Pulse revenue)
    "Royalty 15%":       (0.15, 1.00, 70, 0.00),
    "Royalty 25%":       (0.25, 1.00, 70, 0.00),
    "Distributor 50%":   (0.50, 0.68, 90, 0.05),
    "Distributor 65%":   (0.65, 0.68, 90, 0.05),
    "Sells direct 100%": (1.00, 0.72, 100, 0.30),
}
RAMP = {n: (norm_slow if n.startswith("Sells direct") else norm_fast) for n in structures}

def value(peak, share, gm_cap, fixed, var, wacc, g=0.03, raise_px=price, norm=None):
    cash, pv, new_sh, raised_pv, last = cash0, 0.0, 0.0, 0.0, 0.0
    for i, y in enumerate(years):
        rev = peak * norm[y] * share
        gm = min(gm_cap, 0.40 + 0.08 * max(0, i - 1)) if rev else 0
        opex = 96 if y == 2027 else fixed + var * rev
        fcf = rev * gm - opex
        fcf = fcf * (1 - 0.21) if (fcf > 0 and y >= 2032) else fcf  # NOL shield until 2032
        pv += fcf / (1 + wacc) ** (i + 1)
        cash += fcf
        if cash < 75:
            cash += 150; new_sh += 150 / raise_px; raised_pv += 150 / (1 + wacc) ** (i + 1)
        last = fcf
    tv = last * (1 + g) / (wacc - g) / (1 + wacc) ** len(years)
    return (pv + tv + cash0 + raised_pv) / (shares0 + new_sh)

peaks = [250, 500, 1000, 1500, 2000, 3000]
rows_out = []
for wacc in (0.12, 0.10):
    print(f"\nValue per share today, WACC {wacc:.0%} (price ${price}). * = above today's price")
    print(f"{'2033 end-market sales':<22}" + "".join(f"{n:>19}" for n in structures))
    for pk in peaks:
        cells = []
        for n, (s, gmc, fx, vr) in structures.items():
            v = value(pk, s, gmc, fx, vr, wacc, norm=RAMP[n])
            cells.append(v)
            rows_out.append((wacc, pk, n, round(v, 2)))
        print(f"${pk:>6,}m{'':<14}" + "".join(f"{v:>18.2f}{'*' if v > price else ' '}" for v in cells))

with open(os.path.join(HERE, "..", "results", "what_you_must_believe.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["wacc", "peak_2033_end_market_sales_m", "structure", "value_per_share"]); w.writerows(rows_out)

print("\nFor scale: BSX whole EP business 2025 $3,325m (10-K). Medtronic's own PFA market estimate '>$12B' (Dec 2025 investor handout, no year or geography given).")
print("Upfront and milestone payments are excluded. $400m received in 2028-2031 adds roughly $4 a share at 12%.")
