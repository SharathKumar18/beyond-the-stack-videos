"""SF35 working: gold fall vs inflation, and what a 6.5% FD pays on the same money (illustration)."""
peak_inr, now_inr = 183000, 127300          # Delhi 24K 10 g: 29 Jan 2026 record (ThePrint/PTI); 29 Dec 2026 (Goodreturns via Eastern Herald)
peak_usd, now_usd = 5594.82, 3602.22        # spot gold $/oz: 29 Jan 2026 record; 29 Dec 2026 (Discovery Alert / Reuters data)
cpi = 6.17; fd = 6.5; repo_old, repo_new = 5.5, 6.0
drop = peak_inr - now_inr
print(f"India fall: Rs {drop:,} = {drop/peak_inr*100:.1f}%")
print(f"Dollar fall: {(peak_usd-now_usd)/peak_usd*100:.1f}%")
print(f"Rise needed to get back to the January price: {(peak_inr/now_inr-1)*100:.1f}%")
print(f"FD at {fd}% on today's price of 10 g (Rs {now_inr:,}) for one year: Rs {now_inr*fd/100:,.0f}; gold pays Rs 0")
print(f"FD at {fd}% on the January price (Rs {peak_inr:,}): Rs {peak_inr*fd/100:,.0f} a year")
print(f"Real FD rate after {cpi}% CPI: {((1+fd/100)/(1+cpi/100)-1)*100:.2f}%  (simple: {fd-cpi:.2f} points)")
print(f"Prices up {cpi}% while 10 g of gold buys {(now_inr/peak_inr)*100:.1f}% of what it did in January")
