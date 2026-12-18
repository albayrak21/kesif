import json,sys
K={m['id']:m['ilce'] for m in json.load(open('c.json'))['k']};L=[]
for p in sys.argv[1:]:
    for l in open(p+'.konum'):
        f=l.strip().split('|');a,b=f[1].split(',');L.append("('%s',%s,%s)"%((f[3+1] if len(f)>4 else K[f[0]])+'~'+f[0][-5:],b,a))
print(len(L),','.join(L))
