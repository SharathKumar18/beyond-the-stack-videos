"""LF29 original work: an example couple's personal inflation, built from MoSPI's official CPI division rates (Nov 2026, base 2024=100, released 14 Dec 2026).
Assumptions (illustration, not data): Kavya and Rohan, Pune, take-home Rs 90,000 a month combined, December 2026 spending below.
Rates: MoSPI CPI press release Nov 2026 (combined, y/y). 'utilities' = housing division without rent, derived: (3.22*17.66-2.51*10.88)/6.78."""
import json
R=dict(food=8.64,restaurants=10.73,rent=2.51,transport=5.98,clothing=5.70,personal=6.87,furnish=4.60,health=2.47,comm=3.42,recreation=2.98,education=3.86)
R['utilities']=round((3.22*17.66-2.51*10.88)/6.78,2)
S=dict(food=14000,restaurants=7000,rent=22000,utilities=3000,transport=6000,comm=1500,health=2000,clothing=3000,personal=4500,furnish=1500,recreation=2000,education=1500)
tot=sum(S.values()); last={k:v/(1+R[k]/100) for k,v in S.items()}; lt=sum(last.values()); pi=(tot/lt-1)*100
out=dict(spend=tot,last_year=round(lt),extra=round(tot-lt),personal_inflation=round(pi,2),utilities_rate=R['utilities'])
# where the extra rupees came from
ex={k:round(S[k]-last[k]) for k in S}; out['extra_by_item']=dict(sorted(ex.items(),key=lambda x:-x[1]))
fr=S['food']+S['restaurants']; out['food_share_spend']=round(fr/tot*100,1); out['food_share_extra']=round((ex['food']+ex['restaurants'])/(tot-lt)*100,1)
out['rent_share_spend']=round(S['rent']/tot*100,1); out['rent_share_extra']=round(ex['rent']/(tot-lt)*100,1)
# a household that does not rent (no rent line), same other spends
nr={k:v for k,v in S.items() if k!='rent'}; nl=sum(v/(1+R[k]/100) for k,v in nr.items()); out['no_rent_inflation']=round((sum(nr.values())/nl-1)*100,2)
# raise vs prices: Aon 2026 average increase 9%
take=90000; out['raise_9pct_takehome']=round(take*.09); out['savings_now']=take-tot; out['savings_if_no_raise']=round(take/1.09-lt)
# price level: CPI combined 110.43 (Nov 2026) vs 100 (2024 avg) vs 104.01 (Nov 2025)
out['level_since_2024']=round(110.43-100,2); out['rs1000_2024_now']=round(1000*1.1043); out['yoy_check']=round((110.43/104.01-1)*100,2)
# inflation falling vs prices falling: 6% then 3%: level keeps rising
lvl=[1000]; [lvl.append(round(lvl[-1]*(1+r/100))) for r in (6,3,0)]; out['level_path_6_3_0']=lvl
# Knight Frank 2026: Rs 1 crore, 20 y at 8.50% vs 9.25%
def emi(P,r,n): i=r/1200; return P*i*(1+i)**n/((1+i)**n-1)
out['emi_1cr_850']=round(emi(1e7,8.5,240)); out['emi_1cr_925']=round(emi(1e7,9.25,240)); out['emi_diff']=out['emi_1cr_925']-out['emi_1cr_850']
json.dump(dict(rates=R,spend=S,result=out),open('working.json','w'),indent=1); print(json.dumps(out,indent=1))
