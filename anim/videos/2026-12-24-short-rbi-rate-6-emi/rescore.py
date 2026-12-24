"""Re-score stored takes with a fairer normaliser (ordinals, spaced acronyms); pick right words + highest pitch."""
import json, re, difflib, os
V = os.path.expanduser('~/work/short/voice')
S = {l['id']: l for l in json.load(open(os.path.expanduser('~/work/short/script.json')))['lines']}
NUM = {'1': 'one', '925': 'nine hundred twenty five', '30': 'thirty', '6': 'six', '4': 'four', '2': 'two'}
def norm(s):
    s = s.lower().replace('%', ' percent').replace('₹', ' ').replace(',', '')
    s = re.sub(r'\b4th\b', 'fourth', s)
    s = re.sub(r'\b(\d+)\b', lambda m: NUM.get(m.group(1), m.group(1)), s)
    s = re.sub(r"[^a-z' ]", ' ', s.replace('-', ' ')).replace("'s", 's')
    s = re.sub(r'\baar bee eyes?\b', 'rbi', s); s = re.sub(r'\bee em eye\b', 'emi', s); s = re.sub(r'\b(r\s*b\s*i|rbi)s?\b', 'rbi', s); s = re.sub(r'\b(e\s*m\s*i|emi)\b', 'emi', s); s = re.sub(r'\b(i\s*t)\b', 'it', s)
    s = s.replace('rupees', 'rupee').replace('hundred and', 'hundred').replace('the fourth', 'fourth')
    s = s.replace('path to ', 'path two ')
    return re.sub(r'\s+', ' ', s).strip()
rep = json.load(open(V + '/report.json'))
for k, r in rep.items():
    ref = norm(S[int(k)]['tts'])
    for tk in r['takes']:
        tk['ratio2'] = round(difflib.SequenceMatcher(None, norm(tk['text']).split(), ref.split()).ratio(), 3)
    ok = [t for t in r['takes'] if t['ratio2'] >= 0.95]
    r['chosen'] = max(ok, key=lambda t: t['pitch'])['file'] if ok else None
    print(k, [(t['ratio2'], t['pitch']) for t in r['takes']], 'OK' if ok else 'REVOICE')
json.dump(rep, open(V + '/report.json', 'w'), indent=1)
