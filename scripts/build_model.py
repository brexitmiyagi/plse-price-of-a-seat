import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "results", "plse_quarterly_model.xlsx")

blue = Font(name="Arial", color="0000FF"); blk = Font(name="Arial"); bold = Font(name="Arial", bold=True)
yel = PatternFill("solid", start_color="FFFF00")
wb = Workbook()

# ---------- Inputs ----------
ws = wb.active; ws.title = "Inputs"
rows = [
 ("Share price 18 Dec 2026", 48.37, "Nasdaq historical"),
 ("Shares outstanding 2 Nov 2026 (m)", 73.548924, "10-Q cover = XBRL dei"),
 ("Cash + short-term investments 30 Sep 2026 ($m)", 189.2, "XBRL CashCashEquivalentsAndShortTermInvestments"),
 ("Q4 2026 operating burn ($m)", 18.0, "Assumption: Q3 was 15.3; guide is costs up 15-25%"),
 ("Q4 2026 ATM to reach ~$200m year-end cash ($m)", 29.0, "Stifel: ~$200m year-end goal; 200-189.2+18"),
 ("Discount rate", 0.12, "Assumption"),
 ("Years end-2026 to end-2030", 4, ""),
 ("Cash floor that triggers a raise ($m)", 75.0, "Assumption"),
 ("Raise size ($m)", 150.0, "Assumption; 2024 rights cap was $60m, 2026 ATM ~$153m"),
]
ws["A1"] = "Inputs (blue = hard-coded input; yellow = key assumption)"; ws["A1"].font = bold
for i, (k, v, s) in enumerate(rows, start=3):
    ws.cell(i, 1, k).font = blk; c = ws.cell(i, 2, v); c.font = blue; ws.cell(i, 3, s).font = blk
    if "Assumption" in s: c.fill = yel
names = {"price": "B3", "shares": "B4", "cash": "B5", "q4burn": "B6", "q4atm": "B7", "disc": "B8", "yrs": "B9", "floor": "B10", "raise": "B11"}

ws["A14"] = "Launch curves, $m of end-market US sales per quarter, by quarter since launch"; ws["A14"].font = bold
ws["A15"] = "k"; ws["B15"] = "Late-entrant curve (Volt acceleration, extrapolated)"; ws["C15"] = "Fast curve (Farapulse US increment x 0.5)"
volt = [10, 20, 29]  # Abbott US EP yoy growth after Volt minus pre-Volt yoy growth (~+30 to +37), rounded
bsx = [47, 160, 255, 350, 400, 476, 496, 495, 492, 495, 445]
for k in range(1, 17):
    r = 15 + k
    ws.cell(r, 1, k)
    vv = volt[k-1] if k <= 3 else volt[-1] + 9 * (k - 3)
    bb = (bsx[k-1] if k <= len(bsx) else 495) * 0.5
    ws.cell(r, 2, vv).font = blue; ws.cell(r, 3, bb).font = blue
ws["A33"] = "Sources: BSX 10-Q/10-K EP US sales 2023-2026; Abbott 10-Q 2025-2026 EP US. Volt curve = Abbott US EP yoy growth after Volt approval (+45,+58,+66) less pre-Volt yoy growth (+30 to +37). Beyond Q+3 extrapolated +9/qtr (assumption)."
ws.column_dimensions["A"].width = 48; ws.column_dimensions["B"].width = 22; ws.column_dimensions["C"].width = 60

# ---------- Case sheets ----------
quarters = [f"{y}Q{q}" for y in range(2027, 2031) for q in range(1, 5)]
cases = [
 # name, curve col, scale, launch qtr index (1=2027Q1), pulse take, upfront $m, upfront qtr, opex pre, opex post, raise price, exit multiple, GM 27-30
 ("A Independent", "B", 1.0, 7, 1.00, 0, 0, 24, 35, 30, 5.0),
 ("B Distribution partner", "C", 1.0, 7, 0.50, 100, 6, 24, 26, 40, 5.0),
 ("C Licence + royalty", "C", 1.0, 7, 0.15, 150, 6, 24, 20, 40, 10.0),
 ("D Delay one year", "B", 1.0, 11, 1.00, 0, 0, 24, 35, 15, 5.0),
]
gm = {2027: 0.0, 2028: 0.40, 2029: 0.55, 2030: 0.65}
summary = []
for (nm, curve, scale, launch, take, up, upq, opre, opost, rprice, mult) in cases:
    s = wb.create_sheet(nm[:30])
    s["A1"] = nm; s["A1"].font = bold
    params = [("Curve column on Inputs", curve), ("Scale on curve", scale), ("Launch quarter index (1 = 2027Q1)", launch),
              ("Pulse share of end-market sales", take), ("Upfront / milestone ($m)", up), ("Upfront quarter index", upq),
              ("Opex per quarter before launch ($m)", opre), ("Opex per quarter after launch ($m)", opost),
              ("Raise price ($/share)", rprice), ("Exit EV / annualised revenue", mult)]
    for i, (k, v) in enumerate(params, start=3):
        s.cell(i, 1, k).font = blk; c = s.cell(i, 2, v); c.font = blue; c.fill = yel
    P = {k: f"$B${i}" for i, k in enumerate(["curve","scale","launch","take","up","upq","opre","opost","rprice","mult"], start=3)}
    hdr = 15
    s.cell(hdr, 1, "Quarter").font = bold
    labels = ["Quarter index", "Quarters since launch", "End-market sales ($m)", "Pulse revenue ($m)", "Gross margin %", "Gross profit ($m)",
              "Upfront / milestone ($m)", "Opex ($m)", "Operating cash flow ($m)", "Cash before raise ($m)", "Raise ($m)", "Cash end ($m)",
              "New shares (m)", "Shares end (m)"]
    for i, lab in enumerate(labels, start=hdr+1):
        s.cell(i, 1, lab).font = blk
    R = {lab: hdr+1+i for i, lab in enumerate(labels)}
    for j, q in enumerate(quarters):
        col = j + 2; c = L(col); pc = L(col-1)
        s.cell(hdr, col, q).font = bold
        s.cell(R["Quarter index"], col, j+1)
        s.cell(R["Quarters since launch"], col, f"=MAX(0,{c}{R['Quarter index']}-{P['launch']}+1)")
        s.cell(R["End-market sales ($m)"], col,
               f"=IF({c}{R['Quarters since launch']}=0,0,IF({P['curve']}=\"B\",INDEX(Inputs!$B$16:$B$31,{c}{R['Quarters since launch']}),INDEX(Inputs!$C$16:$C$31,{c}{R['Quarters since launch']}))*{P['scale']})")
        s.cell(R["Pulse revenue ($m)"], col, f"={c}{R['End-market sales ($m)']}*{P['take']}")
        yr = int(q[:4]); s.cell(R["Gross margin %"], col, gm[yr]).font = blue
        s.cell(R["Gross profit ($m)"], col, f"={c}{R['Pulse revenue ($m)']}*{c}{R['Gross margin %']}")
        s.cell(R["Upfront / milestone ($m)"], col, f"=IF({c}{R['Quarter index']}={P['upq']},{P['up']},0)")
        s.cell(R["Opex ($m)"], col, f"=IF({c}{R['Quarters since launch']}=0,{P['opre']},{P['opost']})")
        s.cell(R["Operating cash flow ($m)"], col, f"={c}{R['Gross profit ($m)']}+{c}{R['Upfront / milestone ($m)']}-{c}{R['Opex ($m)']}")
        start_cash = f"(Inputs!{names['cash']}-Inputs!{names['q4burn']}+Inputs!{names['q4atm']})" if j == 0 else f"{pc}{R['Cash end ($m)']}"
        s.cell(R["Cash before raise ($m)"], col, f"={start_cash}+{c}{R['Operating cash flow ($m)']}")
        s.cell(R["Raise ($m)"], col, f"=IF({c}{R['Cash before raise ($m)']}<Inputs!{names['floor']},Inputs!{names['raise']},0)")
        s.cell(R["Cash end ($m)"], col, f"={c}{R['Cash before raise ($m)']}+{c}{R['Raise ($m)']}")
        s.cell(R["New shares (m)"], col, f"={c}{R['Raise ($m)']}/{P['rprice']}")
        start_sh = f"(Inputs!{names['shares']}+Inputs!{names['q4atm']}/Inputs!{names['price']})" if j == 0 else f"{pc}{R['Shares end (m)']}"
        s.cell(R["Shares end (m)"], col, f"={start_sh}+{c}{R['New shares (m)']}")
    last = L(len(quarters)+1)
    out0 = R["Shares end (m)"] + 2
    outs = [
     ("2030 Pulse revenue ($m)", f"=SUM({L(14)}{R['Pulse revenue ($m)']}:{last}{R['Pulse revenue ($m)']})"),
     ("Q4 2030 annualised revenue ($m)", f"={last}{R['Pulse revenue ($m)']}*4"),
     ("Cumulative equity raised 2027-30 ($m)", f"=SUM(B{R['Raise ($m)']}:{last}{R['Raise ($m)']})"),
     ("Shares end-2030 (m)", f"={last}{R['Shares end (m)']}"),
     ("Cash end-2030 ($m)", f"={last}{R['Cash end ($m)']}"),
     ("EV end-2030 ($m)", f"=B{out0+1}*{P['mult']}"),
     ("Equity value per share end-2030 ($)", f"=(B{out0+5}+B{out0+4})/B{out0+3}"),
     ("Per-share value today at discount rate ($)", f"=B{out0+6}/(1+Inputs!{names['disc']})^Inputs!{names['yrs']}"),
     ("vs today's price", f"=B{out0+7}/Inputs!{names['price']}-1"),
    ]
    for i, (k, f) in enumerate(outs):
        s.cell(out0+i, 1, k).font = bold; s.cell(out0+i, 2, f).font = blk
    s.cell(out0+8, 2).number_format = "0%"
    for rr in range(R["Gross margin %"], R["Gross margin %"]+1):
        for cc in range(2, len(quarters)+2): s.cell(rr, cc).number_format = "0%"
    s.column_dimensions["A"].width = 44
    summary.append((nm, out0))

sm = wb.create_sheet("Summary", 1)
sm["A1"] = "Scenario outputs (all values flow from the case sheets)"; sm["A1"].font = bold
heads = ["Case", "2030 revenue $m", "Q4'30 annualised $m", "Equity raised $m", "Shares end-30 m", "Value/share today $", "vs price"]
for i, h in enumerate(heads, 1): sm.cell(3, i, h).font = bold
for r, (nm, o) in enumerate(summary, start=4):
    ref = f"'{nm[:30]}'!"
    sm.cell(r, 1, nm)
    for c, off in zip(range(2, 8), [0, 1, 2, 3, 7, 8]):
        sm.cell(r, c, f"={ref}B{o+off}")
    sm.cell(r, 7).number_format = "0%"
sm.column_dimensions["A"].width = 26
sm["A10"] = "Notes: partnership terms (50% transfer price, 15% royalty, $100-150m upfront) are assumptions, labelled as such. $150m upfront mirrors Janssen-Pharmacyclics 2011 (J&J release). Funding raises are assumed at the stated price; a Duggan loan converting at a lower price would dilute more."
wb.save(OUT); print("saved", OUT)
