# Reverse the price: what sales does an acquirer need to see in 2033 to pay today's EV and earn its hurdle
# Judgment calls (mine): US launch 2029, valued in 2033 at BSX's current EV/sales, hurdle 10-14%
from common import inputs
d = inputs()
cap = d['plse_close_2026_12_18'] * d['plse_shares_2026_11_02'] / 1e6
ev = cap - d['plse_cash_and_securities_2026_09_30']
years = 7  # end-2026 to end-2033
mult = d['bsx_ev_sales_ttm']
for r in (0.10, 0.12, 0.14):
    need = ev * (1 + r) ** years / mult
    print(f"hurdle {r:.0%}: 2033 sales needed ${need:,.0f}m = {need/d['bsx_ep_2025']:.0%} of BSX's whole 2025 EP sales")
print('value per share by 2033 sales (12% hurdle, BSX multiple, plus Sep cash):')
for s in (150, 300, 500, 800, 1200, 2000):
    v = (s * mult / 1.12 ** years + d['plse_cash_and_securities_2026_09_30']) / (d['plse_shares_2026_11_02'] / 1e6)
    print(f"  ${s:>5,}m -> ${v:6.2f}")
