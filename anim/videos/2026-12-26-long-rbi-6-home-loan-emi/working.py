"""LONG-015 N1 working: own calculation. Example loan Rs 30,00,000, 240 months, 7.5% -> 8.0% at the start (illustration),
and a mid-loan reset (after 5 years). Sources: RBI repo 5.5->6.0 on 4 Dec 2026; SBI EBLR 8.15->8.65, BoB RLLR 8.15->8.65,
ICICI I-EBLR 8.65->9.15, Union Bank EBLR 8.25->8.75 (univest/FPJ, checked 26 Dec 2026); RBI circular 18 Aug 2023 para 2.5."""
import math,json
def emi(P,r,n): i=r/1200; return P*i*(1+i)**n/((1+i)**n-1)
def months(P,r,E):
    i=r/1200
    if E<=P*i: return math.inf
    return -math.log(1-P*i/E)/math.log(1+i)
def bal(P,r,n,k): i=r/1200; E=emi(P,r,n); return P*(1+i)**k-E*((1+i)**k-1)/i
P=3000000; n=240
e75=emi(P,7.5,n); e8=emi(P,8,n)
base_int=e75*n-P; loud_int=e8*n-P
m_sil=months(P,8,e75); sil_int=e75*m_sil-P
R={}
R['emi_7_5']=e75; R['emi_8']=e8; R['emi_rise']=e8-e75
R['interest_7_5']=base_int; R['interest_loud']=loud_int; R['extra_loud']=loud_int-base_int
R['months_silent']=m_sil; R['extra_months']=m_sil-n; R['interest_silent']=sil_int; R['extra_silent']=sil_int-base_int
# first EMI split at 8%
R['first_interest_8']=P*0.08/12; R['first_principal_silent']=e75-P*0.08/12; R['first_principal_loud']=e8-P*0.08/12
R['first_principal_7_5']=e75-P*0.075/12
# breaking point: rate where the old EMI only covers interest
R['break_rate']=e75*1200/P
for r in (8.5,9.0,9.5): R[f'months_silent_{r}']=months(P,r,e75); R[f'emi_{r}']=emi(P,r,n)
# mid-loan reset after 60 months
B=bal(P,7.5,n,60); R['bal_after_5y']=B
R['mid_emi_8']=emi(B,8,180); R['mid_emi_rise']=emi(B,8,180)-e75
mm=months(B,8,e75); R['mid_months_silent']=mm; R['mid_extra_months']=mm-180
R['mid_extra_loud']=emi(B,8,180)*180-e75*180; R['mid_extra_silent']=e75*mm-e75*180
# repo 0.75 point total (Oct + Dec): 7.25 -> 8.0 view
R['benchmarks']={'SBI EBLR':(8.15,8.65),'Bank of Baroda RLLR':(8.15,8.65),'ICICI Bank I-EBLR':(8.65,9.15),'Union Bank EBLR':(8.25,8.75)}
for k,v in R.items(): print(k, v if isinstance(v,dict) else round(v,2))
json.dump({k:(v if isinstance(v,dict) else round(v,2)) for k,v in R.items()},open('/root/work/n1/out/working.json','w'),indent=1)
