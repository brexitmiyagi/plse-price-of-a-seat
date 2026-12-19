# What the Street's own price targets need, in 2033 sales, and the takeover multiples I compare them with.
# Target -> equity -> EV, grow EV forward to 2030 or 2033 at the discount rate, divide by the Street's own revenue.
import csv, os, statistics
from common import inputs, HERE

inp = inputs()
st = {r['item']: float(r['value']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'street.csv')))}
shares = inp['plse_shares_2026_11_02']
cash = inp['plse_cash_and_securities_2026_09_30']
multiples = [inp['bsx_ev_sales_5y_avg']]

deals = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'takeovers.csv'))))
for d in deals:
    d['x'] = float(d['value_m']) / float(d['revenue_m'])
median = statistics.median(d['x'] for d in deals)
shockwave = [d['x'] for d in deals if d['deal'].startswith('Shockwave')][0]
multiples += [round(median, 1), round(shockwave, 1)]

for key in ('target_low', 'target_avg', 'target_high'):
    t = st[key]
    equity = t * shares / 1e6
    ev = equity - cash
    print(f"target ${t:.2f}: equity ${equity:,.0f}m, EV ${ev:,.0f}m")
    for yr, n in (('2030', 4), ('2033', 7)):
        rev = st['street_rev_' + yr]
        for r in (0.10, 0.12):
            print(f"   needs {ev*(1+r)**n/rev:5.1f}x Street's own {yr} revenue (${rev}m) as EV/sales in {yr}, at {r:.0%}")
    for m in multiples:
        need = ev * 1.12**7 / m
        print(f"   2033 sales needed at {m}x and 12%: ${need:,.0f}m vs Street 2033 ${st['street_rev_2033']:.0f}m")

print("comps (EV or equity at announcement / last fiscal-year revenue):")
for d in deals:
    print(f"   {d['deal']:<28} {d['basis']:<6} ${float(d['value_m']):,.0f}m / ${float(d['revenue_m']):,.0f}m = {d['x']:4.1f}x  ({d['revenue_period']}{'; ' + d['note'] if d['note'] else ''})")
print(f"   median {median:.1f}x, mean {statistics.mean(d['x'] for d in deals):.1f}x")
