import json,sys,re
D=json.load(open('c.json'));K=D['k'];a,b=map(int,sys.argv[1:3])
s=lambda t:re.sub(r'\D','',t or '')[-10:]
for i in range(a,b):
    m=K[i]
    if m['id'] not in D['r']: continue
    C=D['r'][m['id']];c=C[0] if C else None
    ok=c and ((c['t'] and (c['b']>=.5 or c['d']<60)) or (c['b']>=.8 and c['d']<60))
    e=(D['d'].get(c['f']) if c else None) or {}
    A=re.sub(r',? ?([^,/]+)?/Çanakkale$','',(m['adres'] or ''))
    G=re.sub(r',? ?\d{5}.*$','',e.get('adr',''))
    if ok:
        x=c['ad'] if c['ad'].lower()!=m['ad'].lower() else '='
        if x!='=' or c['s'] or c['d']>25: print(f"{i} + {m['ad'][:38]} => {x[:48]}{' ('+c['s']+')' if c['s'] else ''} {c['d']}m{'T' if c['t'] else ''}"+(f" | {A[:40]} | {G[:40]}" if c['d']>25 else ''))
    else:
        print(f"{i} ? {m['ad'][:40]} | {A[:42]} {s(m['telefon'])} => "+' ; '.join(f"{x['ad'][:34]}{'('+x['s']+')' if x['s'] else ''} {x['d']}m{'T' if x['t'] else ''}{' '+s(x['tel']) if j==0 else ''}" for j,x in enumerate(C[:3]))+(f" |D {G[:38]}" if G else ''))
