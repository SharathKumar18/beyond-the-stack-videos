"""LF20 original work: a live calculation and best/worst-case test on one ₹1,00,000 of silver.
All prices are published figures (sources in sources.txt). MCX = nearest March silver futures, ₹ per kg.
Assumptions: no GST, making charges, brokerage or tax; price-only illustration, not a forecast."""
import json
P=dict(mcx_30dec2025=232486, mcx_peak_jan2026=420048, mcx_23dec2026=145590,
       usd_29dec2025=82.67, usd_29jan2026=121.785, usd_low_25nov2026=38.20, usd_23dec2026=41.29,
       gold_peak_jan2026=180686, gold_24dec2026=129022)
D=dict(ag_total_2025_moz=1130, ag_ind_2025_moz=657.4, ag_pv_2025_moz=186.6, ag_pv_2026f_moz=151,
       au_total_2025_t=5002, au_tech_2025_t=322.8)
r={}
r['grams_for_1lakh']=round(100000/P['mcx_30dec2025']*1000,1)
r['held_full_year']=round(100000*P['mcx_23dec2026']/P['mcx_30dec2025'])
r['sold_at_peak']=round(100000*P['mcx_peak_jan2026']/P['mcx_30dec2025'])
r['bought_at_peak_held']=round(100000*P['mcx_23dec2026']/P['mcx_peak_jan2026'])
r['gold_bought_at_peak_held']=round(100000*P['gold_24dec2026']/P['gold_peak_jan2026'])
r['range_same_coins']=r['sold_at_peak']-r['held_full_year']
r['rise_to_peak_pct']=round((P['mcx_peak_jan2026']/P['mcx_30dec2025']-1)*100,1)
r['fall_from_peak_pct']=round((1-P['mcx_23dec2026']/P['mcx_peak_jan2026'])*100,1)
r['gold_fall_pct']=round((1-P['gold_24dec2026']/P['gold_peak_jan2026'])*100,1)
r['usd_fall_peak_to_low_pct']=round((1-P['usd_low_25nov2026']/P['usd_29jan2026'])*100,1)
r['etf_premium_10pct_vanishes']=round(100000/1.10)
r['etf_premium_5_5pct_vanishes']=round(100000/1.055)
r['ag_industrial_share_pct']=round(D['ag_ind_2025_moz']/D['ag_total_2025_moz']*100,1)
r['ag_pv_share_of_total_pct']=round(D['ag_pv_2025_moz']/D['ag_total_2025_moz']*100,1)
r['ag_pv_drop_2026_pct']=round((1-D['ag_pv_2026f_moz']/D['ag_pv_2025_moz'])*100,1)
r['au_tech_share_pct']=round(D['au_tech_2025_t']/D['au_total_2025_t']*100,1)
r['needed_rise_to_peak_pct']=round((P['mcx_peak_jan2026']/P['mcx_23dec2026']-1)*100,1)
json.dump(dict(prices=P,demand=D,results=r),open('working.json','w'),indent=1,ensure_ascii=False)
for k,v in r.items(): print(k,v)
# market size check: one year of demand at late-December 2026 prices
ag_val=D['ag_total_2025_moz']*1e6*P['usd_23dec2026']; au_oz=D['au_total_2025_t']*1e6/31.1035; au_val=au_oz*3642.95
r2=dict(silver_year_usd_bn=round(ag_val/1e9,1),gold_year_usd_bn=round(au_val/1e9,1),gold_to_silver_value_ratio=round(au_val/ag_val,1))
print(r2); J=json.load(open('working.json')); J['results'].update(r2); J['prices']['gold_spot_usd_24dec2026']=3642.95; json.dump(J,open('working.json','w'),indent=1,ensure_ascii=False)
