import os, csv

HERE = os.path.dirname(os.path.abspath(__file__))

# Steady-state DCF to 2035 for each deal structure, so the answer doesn't hang on a 2030 exit multiple.
# Every operating input below is an assumption and is printed. Change them and rerun.
# Revenue curves come from the launch analogs in data/launch_curves.csv:
#   slow = Abbott Volt-like late entrant; fast = half of Farapulse's US ramp, then market growth.

inp = {}
with open(os.path.join(HERE, "..", "data", "inputs.csv")) as f:
    for row in csv.DictReader(f):
        inp[row["item"]] = float(row["value"])

price = inp["plse_close_2026_12_18"]
shares0 = inp["plse_shares_2026_11_02"] / 1e6 + 29 / price  # plus the assumed Q4 2026 ATM
cash0 = inp["plse_cash_and_securities_2026_09_30"] - 18 + 29

years = list(range(2027, 2036))
slow = dict(zip(years, [0, 30, 170, 314, 420, 500, 560, 600, 630]))
fast = dict(zip(years, [0, 104, 741, 990, 1069, 1155, 1247, 1347, 1455]))
delay = dict(zip(years, [0, 0, 30, 170, 314, 420, 500, 560, 600]))

def run(name, curve, take, gm_end, opex_start, opex_growth, upfronts, wacc, g, raise_price, tax=0.21, nol_years=6):
    cash, raised, fcf_pv, nol_left = cash0, 0.0, 0.0, nol_years
    fcfs = []
    for i, y in enumerate(years):
        rev = curve[y] * take
        gm = min(gm_end, 0.40 + 0.08 * max(0, i - 1)) if rev else 0
        opex = 96 if y <= 2027 else opex_start * (1 + opex_growth) ** (y - 2028)
        ebit = rev * gm - opex + upfronts.get(y, 0)
        t = 0 if (ebit <= 0 or nol_left > 0) else tax
        if ebit > 0 and nol_left > 0: nol_left -= 1
        fcf = ebit * (1 - t)
        fcfs.append(fcf)
        fcf_pv += fcf / (1 + wacc) ** (i + 1)
        cash += fcf
        if cash < 75:
            cash += 150; raised += 150 / (1 + wacc) ** (i + 1)
            raised_nom = 150
        else:
            raised_nom = 0
        shares_add = raised_nom / raise_price
        run.new_shares = getattr(run, "new_shares", 0) + shares_add
    tv = fcfs[-1] * (1 + g) / (wacc - g)
    tv_pv = tv / (1 + wacc) ** len(years)
    firm = fcf_pv + tv_pv + cash0
    ps = (firm + raised) / (shares0 + run.new_shares)
    out = (name, curve[2033] * take, fcfs[-1], tv_pv, run.new_shares, ps)
    run.new_shares = 0
    return out

def show(rows, title):
    print(title)
    print(f"{'case':<46}{'2033 rev':>9}{'2035 FCF':>10}{'PV TV':>8}{'new sh':>8}{'$/share':>9}{'vs px':>7}")
    for n, r33, f35, tv, ns, ps in rows:
        print(f"{n:<46}{r33:>9,.0f}{f35:>10,.0f}{tv:>8,.0f}{ns:>8.1f}{ps:>9.2f}{ps/price-1:>+7.0%}")
    print()

for wacc in (0.12, 0.10):
    for rp in (30, price):
        rows = [
            run("A independent, slow curve", slow, 1.0, 0.72, 140, 0.05, {}, wacc, 0.03, rp),
            run("B distribution 50%, fast curve, $100m up", fast, 0.50, 0.68, 104, 0.04, {2028: 100}, wacc, 0.03, rp),
            run("B' distribution 65%, fast curve, $100m up", fast, 0.65, 0.68, 110, 0.04, {2028: 100}, wacc, 0.03, rp),
            run("C licence 15% + $150m up + $250m miles", fast, 0.15, 0.98, 80, 0.00, {2028: 150, 2029: 125, 2031: 125}, wacc, 0.03, rp),
            run("C' licence 25% + $150m up + $250m miles", fast, 0.25, 0.98, 80, 0.00, {2028: 150, 2029: 125, 2031: 125}, wacc, 0.03, rp),
            run("D delay one year, slow, independent", delay, 1.0, 0.72, 140, 0.05, {}, wacc, 0.03, rp),
            run("E bull: independent on fast curve", fast, 1.0, 0.72, 160, 0.06, {}, wacc, 0.03, rp),
        ]
        show(rows, f"WACC {wacc:.0%}, terminal growth 3%, equity raised at ${rp:.2f}")
print("assumptions: opex $96m in 2027; gross margin ramps 40% +8pts/yr to the cap; tax 21% after six profitable years of NOL shield;")
print("licence income treated as ~98% margin; raises of $150m whenever cash < $75m. Curves: see comments at top.")
