# duz.py dosya : stdin'den satir; ayni indeks varsa degistirir (! ile baslarsa alan ekler)
import sys
p=sys.argv[1]
try: D={l.split('|')[0]:l for l in open(p,encoding='utf8').read().splitlines() if l}
except FileNotFoundError: D={}
for l in sys.stdin.read().splitlines():
    if not l: continue
    if l[0]=='!': i,r=l[1:].split('|',1); D[i]=(D.get(i) or i+'|A')+'|'+r
    else: D[l.split('|')[0]]=l
open(p,'w',encoding='utf8').write('\n'.join(D[k] for k in sorted(D,key=int))+'\n')
