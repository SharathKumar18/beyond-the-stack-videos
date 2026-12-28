"""SF25 working: savings account vs inflation (rates: SBI/HDFC/ICICI savings 2.50% p.a., Outlook Money 15 Dec 2026; CPI Nov 2026 6.17% YoY, food CFPI 9.04%, MoSPI 14 Dec 2026)."""
P=100000; sav=0.025; cpi=0.0617; food=0.0904
bal=P*(1+sav); cost=P*(1+cpi)
print(f"balance after 1 year (simple 2.5%): Rs {bal:,.0f}")
print(f"cost of the same basket after prices rise 6.17%: Rs {cost:,.0f}")
print(f"shortfall: Rs {cost-bal:,.0f}")
print(f"interest added Rs {P*sav:,.0f} vs price rise Rs {P*cpi:,.0f} -> prices grew {cpi/sav:.2f}x faster")
real=(1+sav)/(1+cpi)-1; print(f"real return: {real*100:.2f}%  (buying power of Rs 1,02,500 in today's money: Rs {P*(1+real):,.0f})")
print(f"food: Rs 1,00,000 of food now Rs {P*(1+food):,.0f}; 9.04/2.5 = {food/sav:.2f}x")
q=(1+sav/4)**4-1; print(f"if interest credited quarterly: {q*100:.3f}% -> Rs {P*(1+q):,.0f} (still Rs {cost-P*(1+q):,.0f} short)")
print(f"rate needed just to keep pace: {cpi*100:.2f}% = {cpi/sav:.1f} times the savings rate")
