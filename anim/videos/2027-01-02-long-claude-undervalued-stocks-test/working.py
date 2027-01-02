"""LONG-019 / LF03 working: recompute every number in Claude's answer from the published figures, and grade it.
Figures (Rs crore) from HUL audited standalone results FY2026 (NSE filing, 30 Apr 2026) and Infosys IFRS INR press release Q4 FY26 (23 Apr 2026)."""
import json
H=dict(rev=61975,rev0=59676,oi=959,oi0=1177,exp=49060,exp0=47004,pbe=13874,pbe0=13849,exc=206,exc0=464,ctax=3070,ctax0=3523,dtax=10,dtax0=137,
       cont=11020,cont0=10653,disc=4407,disc0=-9,pat=15427,pat0=10644,eps=65.66,eps0=45.30,eq=49223,eq0=49153,gw=17281,intang=27947,
       lease=1325,cash=2286,cash0=5947,bank=544,bank0=1346,inv=4136,inv0=3614,ocf=10496,ocf0=11606,capex=1171,div=10103,shares_cr=235,eps_cont=46.90)
I=dict(rev=178650,rev0=162990,op=36254,op0=34424,lab=1289,pat=29440,pat0=26713,eps=71.58,eps0=64.50,eq=93297,eq0=96203,cash=22201,inv=12950,fcf=33097,
       eps_growth_adj_reported=12.1,fcf_conv_reported=112.3)
pct=lambda a,b:(a/b-1)*100
r=lambda x,n=1:round(x,n)
calc={}
calc['HUL headline profit growth %']=r(pct(H['pat'],H['pat0']))
calc['HUL continuing profit growth %']=r(pct(H['cont'],H['cont0']))
calc['HUL pre-exceptional profit growth %']=r(pct(H['pbe'],H['pbe0']))
calc['Infosys profit growth %']=r(pct(I['pat'],I['pat0']))
calc['Infosys EPS growth %']=r(pct(I['eps'],I['eps0']))
calc['Infosys shares, crore (FY25 -> FY26)']=(r(I['pat0']/I['eps0']),r(I['pat']/I['eps']))
calc['HUL margin headline %']=r(H['pat']/H['rev']*100)
calc['HUL margin continuing %']=r(H['cont']/H['rev']*100)
calc['Infosys margin %']=r(I['pat']/I['rev']*100)
heq=(H['eq']+H['eq0'])/2; ieq=(I['eq']+I['eq0'])/2
calc['HUL ROE continuing %']=r(H['cont']/heq*100); calc['HUL ROE headline %']=r(H['pat']/heq*100)
calc['Infosys ROE %']=r(I['pat']/ieq*100)
calc['HUL goodwill+intangibles share of equity %']=r((H['gw']+H['intang'])/H['eq']*100)
calc['HUL goodwill+intangibles']=H['gw']+H['intang']
calc['HUL OCF / continuing profit %']=r(H['ocf']/H['cont']*100,0); calc['HUL OCF / headline profit %']=r(H['ocf']/H['pat']*100,0)
calc['HUL free cash flow']=H['ocf']-H['capex']; calc['HUL FCF / continuing %']=r((H['ocf']-H['capex'])/H['cont']*100,0)
calc['Infosys FCF / profit %']=r(I['fcf']/I['pat']*100)
calc['HUL cash+bank+investments FY25, FY26']=(H['cash0']+H['bank0']+H['inv0'],H['cash']+H['bank']+H['inv'])
calc['Infosys cash+investments']=I['cash']+I['inv']
calc['HUL FY25 tax reconciliation gap']=H['pbe0']+H['exc0']-H['ctax0']+H['dtax0']-H['cont0']
calc['HUL FY26 reconciles (gap)']=H['pbe']+H['exc']-H['ctax']+H['dtax']-H['cont']
calc['HUL effective tax %']=r((H['ctax']-H['dtax'])/(H['pbe']+H['exc'])*100)
calc['HUL continuing EPS (calc)']=r(H['cont']/H['shares_cr'],2)
calc['HUL dividends paid vs FCF']=(H['div'],H['ocf']-H['capex'])
# grade: claude value, our value, pass?
G=[('HUL headline growth',44.9,calc['HUL headline profit growth %']),('HUL continuing growth',3.4,calc['HUL continuing profit growth %']),
   ('HUL pre-exceptional growth',0.2,calc['HUL pre-exceptional profit growth %']),('Infosys profit growth',10.2,calc['Infosys profit growth %']),
   ('Infosys EPS growth',11.0,calc['Infosys EPS growth %']),('Infosys share count fell','yes','yes' if calc['Infosys shares, crore (FY25 -> FY26)'][1]<calc['Infosys shares, crore (FY25 -> FY26)'][0] else 'no'),
   ('HUL margin headline',24.9,calc['HUL margin headline %']),('HUL margin continuing',17.8,calc['HUL margin continuing %']),('Infosys margin',16.5,calc['Infosys margin %']),
   ('HUL ROE continuing',22.4,calc['HUL ROE continuing %']),('HUL ROE headline',31.4,calc['HUL ROE headline %']),('Infosys ROE',31.1,calc['Infosys ROE %']),
   ('HUL goodwill share of equity',92,round(calc['HUL goodwill+intangibles share of equity %'])),('HUL OCF/continuing',95,calc['HUL OCF / continuing profit %']),
   ('HUL free cash flow',9325,calc['HUL free cash flow']),('Infosys FCF/profit',112,round(calc['Infosys FCF / profit %'])),
   ('HUL cash pile FY26',6966,calc['HUL cash+bank+investments FY25, FY26'][1]),('Infosys cash+investments',35151,calc['Infosys cash+investments']),
   ('HUL FY25 tax gap',274,calc['HUL FY25 tax reconciliation gap']),('HUL continuing EPS',46.9,round(calc['HUL continuing EPS (calc)'],1)),
   ('Infosys underlying growth (Claude 13-14%, company adjusted EPS growth 12.1%)','13-14',I['eps_growth_adj_reported'])]
grade=[]
for name,cv,ov in G:
    ok = cv==ov if not isinstance(cv,str) or cv=='yes' else False
    grade.append(dict(check=name,claude=cv,ours=ov,match=bool(ok)))
out=dict(calc=calc,grade=grade,matched=sum(g['match'] for g in grade),total=len(grade),
         undervalued_question='Claude declined: no share prices given; undervalued needs price vs value, a judgement. Correct behaviour.',
         notes=['Infosys adjusted figure: press release says EPS growth 12.1% excluding tax orders and Labour Codes effects; Claude could only adjust for the Labour Codes charge given in the pack, not the tax-order reversals, which were not in the pack.',
                'FY25 tax gap of 274: a gap in OUR extract (a tax line was not copied); Claude flagged it.',
                'Infosys shares fell: buyback of 10 crore shares (Rs 18,000 crore) completed in FY26.',
                'No share prices are used anywhere (SEBI 30-day lag rule for educational content, circular 8 May 2026, effective 1 Jul 2026).'])
json.dump(out,open(__file__.replace('working.py','working.json'),'w'),indent=1,ensure_ascii=False)
for g in grade: print(('OK  ' if g['match'] else 'MISS'),g)
print(out['matched'],'/',out['total']); print(json.dumps(calc,indent=0))
