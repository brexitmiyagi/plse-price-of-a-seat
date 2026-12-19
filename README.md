# plse-price-of-a-seat

This is the model and data behind my Seeking Alpha piece on Pulse Biosciences (PLSE), "Pulse Biosciences Stock Prices In A Partner Deal Nobody Has Offered" (December 2026). My call there is SELL, with a 24-month target of $30.

The question I wanted to answer is simple. At $48.37, what do you have to believe about the catheter and about who sells it. Everything here is there so you can check my numbers or change the inputs and see what moves.

## How to run it

You need Python 3 and openpyxl (only for the spreadsheet). From any folder:

```
python scripts/what_you_must_believe.py
```

Each script reads from data/ and prints to the screen. The results/ folder is the output from my run on 19 December 2026, so you can diff yours against mine.

## What each script does

- what_you_must_believe.py prints the main grid in the piece (Exhibit 1). Value per share today by 2033 catheter sales and by how much of those sales reach Pulse, at 12% and 10%. Partner columns ramp at half of Farapulse's US curve, the direct column ramps like Abbott's Volt.
- what_the_price_is.py prints market cap ($3,558m), EV ($3,368m), Duggan's share of today's share count and the short interest numbers.
- sellside_teardown.py prints what the $60, $67.20 and $77 targets need in 2033 sales at 6.74x, 9.3x and 17.9x, and the five takeover multiples (Abiomed, Shockwave, Axonics, Silk Road, Inari).
- dcf_2035.py is the cash flow model the grid is built on, one deal structure at a time, with every operating input printed.
- what_has_to_be_true.py reverses today's price into the 2033 sales an acquirer would need at a 10% to 14% hurdle.
- sensitivity.py prints two grids, sales needed by multiple and discount rate, and value per share for a given sales level.
- scenarios.py is a probability tree. The probabilities are my judgement, not data.
- whose_deal_is_it.py compares the same deal from Duggan's side (his 13D cost) and from a buyer at today's price.
- precedents.py lists what strategics paid for PFA platforms before approval.
- atm_prices.py shows what Pulse got for the stock it sold this year.
- build_model.py writes a quarterly model spreadsheet to results/plse_quarterly_model.xlsx when you run it.

## Data

- data/inputs.csv has the market and filing numbers the scripts use, one per row, each with its source.
- data/launch_curves.csv is the Farapulse and Volt launch shapes. Farapulse is Boston Scientific's US EP sales minus its last quarter before approval. Volt is my estimate, Abbott's US EP growth above its pre-launch pace.
- data/street.csv is the Seeking Alpha consensus targets and revenue estimates as of 19 December 2026.
- data/takeovers.csv is the five deals with the value and revenue I used.

## Sources

- Pulse Q3 2026 10-Q: https://www.sec.gov/Archives/edgar/data/1625101/000143774926035267/plse20260930_10q.htm
- Pulse 2025 10-K: https://www.sec.gov/Archives/edgar/data/1625101/000143774926004724/plse20251231_10k.htm
- Duggan Schedule 13D/A, May 2026: https://www.sec.gov/Archives/edgar/data/1625101/000119312526222151/xslSCHEDULE_13D_X02/primary_doc.xml
- Boston Scientific Q3 2026 10-Q: https://www.sec.gov/Archives/edgar/data/885725/000088572526000070/bsx-20260930.htm
- Abbott Q3 2026 10-Q: https://www.sec.gov/Archives/edgar/data/1800/000162828026070154/abt-20260930.htm
- Medtronic Q2 FY27 results: https://news.medtronic.com/2026-11-24-Medtronic-reports-second-quarter-fiscal-2027-results-performance-reflects-consistent-execution-across-the-portfolio
- JACC Clinical Electrophysiology first-in-human paper: https://www.jacc.org/doi/10.1016/j.jacep.2026.04.012
- Takeover releases: Abiomed https://www.sec.gov/Archives/edgar/data/815094/000119312522274497/d395522dex991.htm, Shockwave https://www.sec.gov/Archives/edgar/data/1642545/000119312524087890/d819714dex991.htm, Axonics https://www.sec.gov/Archives/edgar/data/885725/000088572524000003/pressreleasedatedjanuary82.htm, Inari https://www.sec.gov/Archives/edgar/data/1531048/000119312525002249/d871947dex991.htm, Silk Road https://www.sec.gov/Archives/edgar/data/1397702/000110465924072846/tm2417405d1_ex99-1.htm

## Things to be careful with

- Nobody discloses PFA-only revenue. The launch curves are pulled out of whole electrophysiology lines and the Volt one is my estimate. Abbott also moved Amulet into its EP line in 2026, which muddies it.
- The deal-structure split (15% and 25% royalty, 50% and 65% distributor) is my assumption. No terms have been announced.
- Margins, fixed costs, sales force cost and tax are assumptions, printed by dcf_2035.py. Change them.
- I leaned bullish on purpose. New equity is raised at today's price and there are no upfront or milestone payments in the grid. $400m of milestones adds about $4 a share at 12%.
- The 2033 Street estimate is one analyst.
- The scenario probabilities are opinion.

## Corrections

None so far. If you find something wrong, open an issue and I'll fix it here and say so.
