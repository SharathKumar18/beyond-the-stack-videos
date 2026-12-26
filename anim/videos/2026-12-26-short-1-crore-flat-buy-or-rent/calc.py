P=1_00_00_000; loan=75_00_000; dp=P-loan; fees=6_00_000+30_000
def emi(L,r,n): i=r/12; return L*i*(1+i)**n/((1+i)**n-1)
for rate in (0.08,0.085):
  E=emi(loan,rate,240); print(f"rate {rate}: EMI {E:,.0f} total interest {E*240-loan:,.0f}")
rate=0.085; E=emi(loan,rate,240)
r=0.07; im=(1+r)**(1/12)-1   # monthly compounding equiv of 7% annual
up=dp+fees; bal=up; contrib=0; rent=25000; diffs=[]
for m in range(240):
  if m and m%12==0: rent*=1.05
  d=E-rent; diffs.append(d); bal=bal*(1+im)+d; contrib+=d
print(f"upfront {up:,} -> grows alone {up*(1+r)**20:,.0f}")
print(f"first diff {diffs[0]:,.0f} last diff {diffs[-1]:,.0f} last rent {rent:,.0f} total monthly invested {contrib:,.0f}")
print(f"renter portfolio after 20y {bal:,.0f}")
rent_total=sum(25000*1.05**(m//12) for m in range(240)); print(f"total rent paid {rent_total:,.0f}")
for g in (0.03,0.05,0.07): print(f"flat at {g}: {P*(1+g)**20:,.0f}")
# with 8%
E8=emi(loan,0.08,240); bal=up; rent=25000
for m in range(240):
  if m and m%12==0: rent*=1.05
  bal=bal*(1+im)+(E8-rent)
print(f"renter at 8% loan: {bal:,.0f}")
