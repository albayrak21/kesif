import json,glob
def coz(p):
    t=json.load(open(p))[0]['text'];t=t[:t.rfind('\n\n(captured')] if '\n\n(captured' in t else t
    try: t=json.JSONDecoder().raw_decode(t)[0]
    except Exception as x: print(p[-14:],x,t[:80])
    return t
R={};EK={}
for p in glob.glob('/tmp/claude-tool-results/*/*javascript_tool*.txt'):
    t=coz(p)
    if t.startswith('EKSONUC'): EK=json.JSONDecoder().raw_decode(t[7:])[0]
    elif t.startswith('['):
        for r in json.loads(t): R[r['i']]=r
g=json.load(open('dal/oneri/girdi12.json'))['k']
print(len(R),len(EK),[x[0] for x in g if x[0] not in R][:5],sum(bool(r['t']) for r in R.values()))
import os;os.makedirs('dal/oneri/54il_1',exist_ok=True)
json.dump({x[0]:R[x[0]] for x in g if x[0] in R},open('dal/oneri/54il_1/sonuc.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(EK,open('dal/oneri/54il_1/ek_arama.json','w'),ensure_ascii=False,separators=(',',':'))
