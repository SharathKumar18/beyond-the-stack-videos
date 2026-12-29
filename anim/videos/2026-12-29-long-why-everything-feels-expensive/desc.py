import json
TL=json.load(open('voice/lines.json')); L=[l[0] for l in TL['lines']]
def ts(s): s=int(s); return f'{s//60}:{s%60:02d}'
ch=[(0,'Same list, ₹1,113 more'),(8,'The official number'),(15,"Kavya's notebook, line by line"),(26,'Clue 1: where the extra rupees came from'),(33,'Clue 2: prices climb in steps'),(40,'Clue 3: the raise'),(46,'Clue 4: a home'),(52,'What the notebook shows')]
D=f"""If official inflation is about 6%, why does every grocery bill feel so much bigger?

Kavya and Rohan (an example couple in Pune, ₹90,000 take-home a month) track every rupee of one December and set each line against the government's own price numbers for November 2026. This video follows their month and looks at four reasons prices can feel faster than the official number, even when that number is true.

Our own calculation (example household, official CPI division rates for November 2026, year on year):
• Their month: ₹68,000. The same month at last year's prices: about ₹64,477. That's ₹3,523 more for the same things.
• Their own inflation: about 5.46%, lower than the headline 6.17%, because rent is a third of their spending and rent rose only 2.51%.
• Food and eating out are about 31% of their spending, but about 51% of the extra money (₹1,791 of ₹3,523). Food rose 8.64% and restaurants 10.73%.
• Take rent out of the same notebook and the rise becomes about 6.94%.
• Price level: the CPI stood at 110.43 in November 2026 (2024 = 100), so ₹1,000 of 2024 shopping costs about ₹1,104. A lower inflation rate means slower rises, not lower prices.
• Pay: Aon's survey puts the average salary increase in India at 9% in 2026. That is an average across companies; individual raises differ.
• Buying a home: Knight Frank says the average home loan rate rose from 8.50% to 9.25% in 2026. On ₹1 crore over 20 years, the monthly payment goes from about ₹86,782 to ₹91,587. Its 2026 index puts the loan payment at 70% of household income in Mumbai and 28% in Pune.

Assumptions: the couple, their income and their spending split are an illustration, not survey data. "Bills" uses the housing division without rent (about 4.36%, derived from MoSPI's weights). Results change with a different spending mix, a home loan, or more spent on food.

Chapters
""" + '\n'.join(f'{ts(L[i]) if i else "0:00"} {n}' for i,n in ch) + """

Narrated by Sharath, a software engineer learning and explaining money in simple words. General education only, not financial advice. Prices and rates change; dates are given where they matter.

""" + open('sources.txt').read().strip() + """

#personalfinance #money #india #didyouknow #inflation #cpi #costofliving #middleclass"""
open('description.txt','w').write(D); print(len(D))
