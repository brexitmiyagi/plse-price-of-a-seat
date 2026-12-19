# What the company got for its stock this year, against Duggan's cost and the 2024 rights price
from common import inputs
d = inputs()
for k in ('feb', 'aug', 'sep'):
    print(f"{k} ATM: {d['atm_'+k+'_shares']/1e6:.2f}m shares at ${d['atm_'+k+'_net']*1e6/d['atm_'+k+'_shares']:.2f} net")
print(f"9M total ${d['atm_9m_net_proceeds']:.1f}m for {d['atm_9m_shares']/1e6:.2f}m shares, avg ${d['atm_9m_net_proceeds']*1e6/d['atm_9m_shares']:.2f} net")
q3p = d['atm_q3_net_proceeds']*1e6/d['atm_q3_shares']
print(f"Q3 ATM ${q3p:.2f} net vs Q3 VWAP ${d['q3_vwap']:.2f}; ATM = {d['atm_q3_shares']/d['q3_trading_volume']:.1%} of Q3 volume")
print(f"Q3 ATM price / 2024 rights price = {q3p/d['rights_offering_2024_price']:.1f}x; / Duggan avg cost = {q3p/(d['duggan_cost_usd']/d['duggan_shares_2026_05_11']):.1f}x")
runway_q = d['plse_cash_and_securities_2026_09_30']/d['plse_q3_operating_cash_burn']
print(f"cash covers {runway_q:.1f} quarters at the Q3 burn")
