"""LF19 original work: rebuild India's gold price (per 10 g, 24K) from its three layers and test which layer moved.
Inputs (sources in sources.txt):
  29 Jan 2026 peak: spot $5,595.02/oz (ThePrint/PTI), rupee ~92.0 per $ (Business Today: 91.90-92.10), import duty 6%
  24 Dec 2026: spot $3,642.95/oz (Deccan Herald/PTI), rupee 93 per $ (same), import duty 15% since 13 May 2026 (Business Standard)
  GST on gold 3%. Simplified: ignores dealer premium/discount, making charges and local taxes."""
import json
OZ=31.1035
def price(spot,inr,duty,gst=.03): return spot/OZ*10*inr*(1+duty)*(1+gst)
peak=dict(spot=5595.02,inr=92.0,duty=.06); now=dict(spot=3642.95,inr=93.0,duty=.15)
P=price(**peak); N=price(**now)
r={}
r['peak_model']=P; r['now_model']=N; r['fall_pct']=(1-N/P)*100
r['dollar_fall_pct']=(1-now['spot']/peak['spot'])*100
r['rupee_change_pct']=(now['inr']/peak['inr']-1)*100
r['duty_effect_pct']=(1.15/1.06-1)*100
r['now_if_duty_6']=price(now['spot'],now['inr'],.06)
r['now_if_rupee_92_duty_6']=price(now['spot'],92.0,.06)
r['layers_now']=dict(dollar_metal=now['spot']/OZ*10*now['inr'], duty=now['spot']/OZ*10*now['inr']*.15, gst=now['spot']/OZ*10*now['inr']*1.15*.03)
r['layers_peak']=dict(dollar_metal=peak['spot']/OZ*10*peak['inr'], duty=peak['spot']/OZ*10*peak['inr']*.06, gst=peak['spot']/OZ*10*peak['inr']*1.06*.03)
# reported prices (Delhi, all taxes)
r['reported_peak_delhi']=183000; r['reported_now_delhi']=128800
# one lakh at the peak
r['one_lakh_now']=100000*N/P
r['rise_needed_pct']=(P/N-1)*100
# WGC 2027 scenarios (10 Dec 2026), applied to our modelled price, rupee and duty unchanged (illustration, not a forecast)
r['wgc']={k:[round(N*(1+a)),round(N*(1+b))] for k,(a,b) in dict(base=(-.05,.05),down=(-.15,-.10),up=(.10,.20)).items()}
# JP Morgan forecast of 25 Feb 2026 for end-2026: $6,300
r['jpm_vs_actual_pct']=(1-3642.95/6300)*100
for k,v in r.items(): print(k, {a:round(b) for a,b in v.items()} if isinstance(v,dict) and k!='wgc' else (round(v,1) if isinstance(v,float) else v))
json.dump(r,open('working.json','w'),indent=1,default=float)
