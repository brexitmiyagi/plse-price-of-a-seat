# What strategics paid for PFA platforms before approval, against what PLSE's EV is now
from common import inputs
d = inputs()
cap = d['plse_close_2026_12_18'] * d['plse_shares_2026_11_02'] / 1e6
ev = cap - d['plse_cash_and_securities_2026_09_30']
fara = d['farapulse_upfront_2021'] / (1 - d['farapulse_prior_stake'])
print(f"Farapulse implied 100% upfront ${fara:.0f}m (2021); PLSE EV = {ev/fara:.1f}x")
print(f"Affera reported ${d['affera_reported_price_2022']:.0f}m incl ${d['affera_contingent_on_fda']:.0f}m on FDA (2022); PLSE EV = {ev/d['affera_reported_price_2022']:.1f}x")
print(f"BSX EP 2025 sales ${d['bsx_ep_2025']:,.0f}m; PLSE EV / that = {ev/d['bsx_ep_2025']:.2f}x")
print(f"BSX EP growth: 2024 {d['bsx_ep_2024']/d['bsx_ep_2023']-1:.0%}, 2025 {d['bsx_ep_2025']/d['bsx_ep_2024']-1:.0%}, 9M26 {d['bsx_ep_9m_2026']/d['bsx_ep_9m_2025']-1:.1%}, Q3 26 {d['bsx_ep_q3_2026']/d['bsx_ep_q3_2025']-1:.1%} (US {d['bsx_ep_us_q3_2026']/d['bsx_ep_us_q3_2025']-1:.1%})")
print(f"MDT EPT Q2 FY27 {d['mdt_ept_q2fy27']/d['mdt_ept_q2fy26']-1:.0%}")
print(f"BSX EV/sales {d['bsx_ev_sales_ttm']}x vs 5y avg {d['bsx_ev_sales_5y_avg']}x ({d['bsx_ev_sales_ttm']/d['bsx_ev_sales_5y_avg']-1:.0%})")
