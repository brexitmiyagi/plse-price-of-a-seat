# Market cap, EV, the float, and who sets the price
from common import inputs
d = inputs()
cap = d['plse_close_2026_12_18'] * d['plse_shares_2026_11_02'] / 1e6
ev = cap - d['plse_cash_and_securities_2026_09_30']
print(f"market cap ${cap:,.0f}m, EV ${ev:,.0f}m")
print(f"YTD move {d['plse_close_2026_12_18']/d['plse_close_2025_12_31']-1:.0%}")
duggan_pct = d['duggan_shares_2026_05_11'] / d['plse_shares_2026_11_02']
float_sh = d['plse_shares_2026_11_02'] - d['duggan_shares_2026_05_11']
print(f"Duggan {duggan_pct:.1%} of Nov shares; shares not held by Duggan {float_sh/1e6:.1f}m (${float_sh*d['plse_close_2026_12_18']/1e9:.2f}bn)")
avg = d['duggan_cost_usd'] / d['duggan_shares_2026_05_11']
print(f"Duggan average cost ${avg:.2f}; stake worth ${d['duggan_shares_2026_05_11']*d['plse_close_2026_12_18']/1e9:.2f}bn; gain ${(d['duggan_shares_2026_05_11']*d['plse_close_2026_12_18']-d['duggan_cost_usd'])/1e9:.2f}bn")
adv = d['q3_trading_volume'] / 63
print(f"Q3 average daily volume {adv/1e3:.0f}k; Duggan stake = {d['duggan_shares_2026_05_11']/adv:.0f} Q3 trading days")
print(f"short interest {d['short_interest_2026_11_30']/1e6:.2f}m = {d['short_interest_2026_11_30']/float_sh:.1%} of non-Duggan shares, {d['days_to_cover_2026_11_30']:.1f} days to cover")
print(f"EV / 9M revenue annualised: {ev/(d['plse_9m_revenue']/0.75):,.0f}x")
