# Original working: one ₹50,000 emergency fund kept three ways, rates checked 24 Dec 2026.
P=50000
cpi=0.0617; food=0.0904           # MoSPI CPI Nov 2026 (released 14 Dec 2026)
sav=0.025                         # regular savings rate SBI/HDFC/ICICI/Axis (Outlook Money, 15 Dec 2026)
fd1=0.065                         # SBI 1y to <2y, w.e.f. 15 Dec 2026 (BusinessWorld)
fd_hdfc=0.066; fd_kotak=0.066     # HDFC w.e.f. 16 Dec 2026 (Upstox); Kotak 1y-<15m (Outlook Money)
r_180_210=0.0565                  # SBI 180-210 days (rate card; not changed on 15 Dec 2026)
pen=0.005                         # SBI penalty, retail TD up to ₹5 lakh
D=200                             # emergency day
q=lambda r,n:(1+r/4)**n
sav_y=P*q(sav,4); fd_y=P*q(fd1,4)
sav_d=P*sav*D/365
fd_brk=P*(r_180_210-pen)*D/365
pen_cost=P*pen*D/365
real=lambda x,i:x/(1+i)
out={
 'savings_1y':sav_y,'fd_1y_sbi':fd_y,'fd_1y_hdfc':P*q(fd_hdfc,4),'fd_1y_kotak':P*q(fd_kotak,4),
 'savings_interest_day200':sav_d,'fd_broken_interest_day200':fd_brk,'penalty_cost':pen_cost,
 'cash_real_1y_cpi':real(P,cpi),'sav_real_1y_cpi':real(sav_y,cpi),'fd_real_1y_cpi':real(fd_y,cpi),
 'cash_real_1y_food':real(P,food),'fd_real_1y_food':real(fd_y,food),
 'cash_real_day200':P/(1+cpi)**(D/365),
 'after_bill_left_fd':P+fd_brk-30000,'after_bill_left_sav':P+sav_d-30000,
}
for k,v in out.items(): print(f'{k:28s} {v:10.0f}')
