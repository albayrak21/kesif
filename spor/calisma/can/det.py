import json,sys;D=json.load(open('c.json'));K=D['k']
for a in sys.argv[1:]:
  i=int(a);m=K[i];C=D['r'].get(m['id'])
  print(f"\n#{i} {m['ad']} | {m['ilce']} | {m['adres']} | {m['telefon']} | {m['web']} | {m['lat']:.5f},{m['lng']:.5f}")
  for j,c in enumerate((C or [])[:5]):
    e=D['d'].get(c['f']) or {}
    print(f"   c{j} {c['ad']} [{c['k']}] s={c['s']} b={c['b']} d={c['d']} t={c['t']} tel={c['tel']} | {e.get('adr','')[:70]} | w={e.get('web','')[:60]} | {e.get('durum','')}")
