# SHORT-012 SF32 working: MCX silver futures, Rs per kg (one series for both ends)
peak = 420048   # record, Jan 2026 (Free Press Journal, 11 Dec 2026)
now = 145590    # 23 Dec 2026, ~11:00 IST (DSIJ, 23 Dec 2026)
fall = 1 - now / peak
print(f"fall {fall*100:.1f}%")
buy = 100000
print(f"Rs 1 lakh at the top -> Rs {buy*now/peak:,.0f}")
print(f"rise needed to get back: {(peak/now-1)*100:.1f}%  (x{peak/now:.2f})")
# cross-check, international spot USD/oz: 121.785 (29 Jan 2026, Business Today) -> 41.29 (23 Dec 2026, DSIJ)
print(f"USD series fall {(1-41.29/121.785)*100:.1f}%")
# January 2026 jump: 73.8% (Business Today, 29 Jan 2026)
