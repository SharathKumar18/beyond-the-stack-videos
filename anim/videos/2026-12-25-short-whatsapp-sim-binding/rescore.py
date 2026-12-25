"""Re-score stored takes with a fairer normaliser (ordinals, spaced acronyms); pick right words + highest pitch."""
import json, re, difflib, os
V = os.path.expanduser('~/work/short/voice')
S = {l['id']: l for l in json.load(open(os.path.expanduser('~/work/short/script.json')))['lines']}
NUM = {'23000': 'twenty three thousand', '2024': 'twenty twenty four', '22800': 'twenty two thousand eight hundred', '1': 'one', '1st': 'first'}
def norm(s):
    s = s.lower().replace('%', ' percent').replace('₹', ' ').replace(',', '')
    s = re.sub(r'\b4th\b', 'fourth', s)
    s = re.sub(r'\b(\d+)\b', lambda m: NUM.get(m.group(1), m.group(1)), s)
    s = re.sub(r"[^a-z' ]", ' ', s.replace('-', ' ')).replace("'s", 's')
    s = re.sub(r'\baar bee eyes?\b', 'rbi', s); s = re.sub(r'\bee em eye\b', 'emi', s); s = re.sub(r'\b(r\s*b\s*i|rbi)s?\b', 'rbi', s); s = re.sub(r'\b(e\s*m\s*i|emi)\b', 'emi', s); s = re.sub(r'\b(i\s*t)\b', 'it', s)
    s = s.replace('rupees', 'rupee').replace('hundred and', 'hundred').replace('the fourth', 'fourth')
    s = re.sub(r'\bu\s*p\s*i\b', 'upi', s); s = s.replace('whats app', 'whatsapp').replace('signup','sign up').replace('first of january','one january').replace('january first','one january').replace('january one','one january').replace('january 1st','one january')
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
