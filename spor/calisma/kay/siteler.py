import json,sys,re
# acik kayitlarin yazilacak/duran siteleri
K=json.load(open('c.json'))['k'];S=set()
for p in sys.argv[1:]:
    ix={m['id']:m for m in K}
    for l in open(p+'.txt',encoding='utf8'):
        f=l.rstrip('\n').split('|')
        if len(f)<4 or f[3] not in('acik','gecici_kapali'): continue
        w=f[7] if len(f)>7 else ''
        u=w[1:] if w.startswith('+') else '' if w.startswith('-') else (ix[f[0]]['web'] or '')
        m=re.match(r'https?://[^/]+',u)
        if m and not re.search('facebook|instagram',m[0]): S.add(m[0])
print(len(S));print(json.dumps(sorted(S)))
