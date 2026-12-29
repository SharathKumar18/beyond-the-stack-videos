import json,re,glob,sys
T=json.load(open('voice/script.json'))
def nums(s): return [x.replace(',','') for x in re.findall(r'\d[\d,]*(?:\.\d+)?',s)]
bad=[]
for i,l in enumerate(T):
    try: ch=json.load(open(f'voice/takes/{i:02d}_choice.json'))
    except: continue
    exp=nums(l['text']); got=nums(ch['h'].replace('percent','%'))
    miss=[e for e in exp if e not in got and e.rstrip('0').rstrip('.') not in got]
    if miss: bad.append(i); print(i,'EXP',exp,'GOT',got,'|',ch['h'])
print('BAD',bad)
