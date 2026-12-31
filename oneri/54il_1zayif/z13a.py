import json,glob,pickle,collections,re
from karar12 import *
from aday2 import gida
R={};EK={}
K13=[x[0] for x in json.load(open('dal/oneri/girdi13.json'))['k']]
def coz(sfx):
    t=json.load(open(glob.glob(f'/tmp/claude-tool-results/*/*{sfx}.txt')[0]))[0]['text'];return json.JSONDecoder().raw_decode(t)[0]
for s in('2097c106','9f288be9'):
    for r in json.loads(coz(s)):R[r['i']]=r
EK=json.JSONDecoder().raw_decode(coz('227c92a2')[7:])[0]
D='dal/oneri/54il_1zayif/'
assert set(R)==set(K13);json.dump(R,open(D+'sonuc.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(EK,open(D+'ek_arama.json','w'),ensure_ascii=False)
O=[]
for i,x in R.items():
    r=E[int(i[1:])];C=[]
    for n,c in enumerate(x['c']):
        t=x['t'] if n==0 and x['t'] else None
        C.append(dict(g=c[0],lat=c[1],lng=c[2],gk=(t and t[1]) or c[3],s=c[4],t=t))
    if not C:
        for q,tp,L in EK.get(i,[]):
            for l in L:C.append(dict(g=l[0],lat=l[1],lng=l[2],gk=l[3],s=l[4],t=None))
    for c in C:c['ad']=adp(r,c['g']);c['il']=bool(c['lat']) and ilde(r[2],c['lat'],c['lng'],c['t'] and c['t'][2]);c['bad']=bool(BAD.search(c['gk'] or ''))
    C.sort(key=lambda c:-(c['ad']+(3 if c['il'] else 0)-(2 if c['bad'] else 0)));O.append((i,r,C))
A=[]
for i,r,C in O:
    if not C:continue
    c=C[0]
    if c['ad']<3 or not c['il'] or c['bad'] or c['s']=='K':continue
    adr=(c['t'] or ['']*3)[2];ic=r[4] if r[4] not in(None,'belirsiz','Merkez') else None;ic=re.sub(r'\s*\[.*','',ic) if ic else None;fl=[]
    if ic and adr and f(ic) not in f(adr):fl.append('ilce')
    if r[6]=='Yeme-içme' and not gida(c['gk']) and c['gk'] and 'yeme' not in f(c['gk']):fl.append('tur')
    if r[6]!='Yeme-içme' and gida(c['gk']) and not gida(r[5]):fl.append('tur')
    if not c['t']:fl.append('ayrinti yok')
    if len(tok(r[3]))==1:fl.append('tek')
    A.append((i,r,c,fl))
pickle.dump((O,A),open('oa13.pkl','wb'))
if __name__=='__main__':
    print(len(O),len(A),sum(a[2]['ad']==5 and not a[3] for a in A),collections.Counter((C[0]['ad'],C[0]['il'],C[0]['s']) if C else 0 for _,_,C in O))
    for i,r,c,fl in A:
        if c['ad']<5 or fl:print(i[1:],r[3][:36],'|',r[2],r[4],'|',r[5][:14],'>',c['g'][:36],'|',c['gk'][:18],'|',' '.join(f((c['t'] or ['']*3)[2]).split()[-2:]),c['ad'],','.join(fl))
