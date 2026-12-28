import json
TL=json.load(open('voice/lines.json')); L=[l[0] for l in TL['lines']]
def ts(s): s=int(s); return f'{s//60}:{s%60:02d}'
ch=[(0,'Ten grams, ₹50,000 less'),(7,'The case for "gold never falls"'),(12,'Rebuilding the price: three floors'),(21,'Why the world price fell'),(32,'Why India fell less: rupee and duty'),(39,'Three risks'),(48,'World Gold Council scenarios for 2027'),(57,'The verdict')]
D=f"""If gold fell about 29% in India this year, why did it fall about 35% everywhere else?

Gold's price in India dropped from about ₹1.81 lakh per 10 grams at the January 2026 peak to about ₹1.29 lakh on 24 December 2026. This video puts one old line on trial, "gold never really falls", and tests it by rebuilding the price of 10 grams from its three parts: the world price in dollars, the rupee, and tax.

What our own calculation shows (simplified; no dealer premium or making charges):
• 29 Jan 2026: $5,595 an ounce × ₹92 per $ × 6% import duty × 3% GST ≈ ₹1,80,686 per 10 g
• 24 Dec 2026: $3,643 an ounce × ₹93 per $ × 15% import duty × 3% GST ≈ ₹1,29,022 (Delhi reported ₹1,28,800)
• World price: down about 35%. Price in India: down about 29%.
• The gap is mostly the import duty rise from 6% to 15% on 13 May 2026. At 6% duty, 10 g would be about ₹1.19 lakh today.
• Duty on 10 g: about ₹9,900 at the peak, about ₹16,300 now.
• ₹1 lakh of gold at the January top is worth about ₹71,400 at today's price; getting back needs a rise of about 40%.

Reported causes of the fall: higher US bond yields and a stronger dollar (which raise the cost of holding gold, which pays no interest), and, according to the World Gold Council, investor momentum turning after a very fast rise.

Scenarios, not our forecast: on 10 Dec 2026 the World Gold Council described three scenarios for 2027 and said they are not forecasts. Baseline: within ±5%. Downside: a further 10-15% fall if inflation keeps rates high or the dollar stays strong. Upside: 10-20% higher if the economy slows or markets fall. Applied to today's Indian price with the rupee and duty unchanged, that is roughly ₹1.10 lakh to ₹1.55 lakh. For contrast, in February 2026 J.P. Morgan expected $6,300 by the end of 2026; gold is about 42% below that.

Chapters
""" + '\n'.join(f'{ts(L[i]) if i else "0:00"} {n}' for i,n in ch) + """

Narrated by Sharath, a software engineer learning and explaining money in simple words. General education only, not financial advice. Prices, taxes and rules change; dates are given where they matter.

""" + open('sources.txt').read().strip() + """

#personalfinance #money #india #didyouknow #gold #goldprice #importduty #goldrate"""
open('description.txt','w').write(D); print(len(D)); print(D[-600:])
