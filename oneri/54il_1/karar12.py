import json,re,collections
from rapidfuzz import fuzz
T=str.maketrans('ıİşŞğĞüÜöÖçÇâîûÂÎ','iissgguuooccaiuai')
f=lambda s:re.sub(r'[^a-z0-9]+',' ',(s or '').translate(T).lower()).strip()
SY={'camii':'cami','camisi':'cami','muzesi':'muze','kalesi':'kale','koprusu':'kopru','hani':'han','hamami':'hamam','kilisesi':'kilise','magarasi':'magara','golu':'gol','goleti':'golet','selalesi':'selale','yaylasi':'yayla','parki':'park','kanyonu':'kanyon','vadisi':'vadi','baraji':'baraj','turbesi':'turbe','medresesi':'medrese','konagi':'konak','evi':'ev','hoyugu':'hoyuk','kumbeti':'kumbet','manastiri':'manastir','tepesi':'tepe','dagi':'dag','carsisi':'carsi','bedesteni':'bedesten','cesmesi':'cesme','kulesi':'kule','restoran':'restaurant','lokantasi':'lokanta','kafe':'cafe','kaplicalari':'kaplica','kaplicasi':'kaplica','plaji':'plaj','sahili':'sahil','ormani':'orman','kenti':'kent','anıti':'anit','aniti':'anit','harabeleri':'oren','oreni':'oren','ormanlari':'orman','magaralari':'magara','selaleleri':'selale','golleri':'gol','kaleler':'kale','deresi':'dere','irmagi':'irmak','cayi':'cay','adasi':'ada','koyu':'koy','mezarlari':'mezar','zirvesi':'zirve','otel':'hotel','castle':'kale','mosque':'cami','museum':'muze','church':'kilise','waterfall':'selale','lake':'gol','cave':'magara','bridge':'kopru','plateau':'yayla'}
tok=lambda s:[SY.get(t,t) for t in f(re.sub(r'\([^)]*\)|\[[^\]]*\]','',s or '')).split()]
GEN=set('ve ile the and of restaurant cafe lokanta kahvalti tarihi antik kent oren yeri milli park tabiat turistik tesisleri tesis salonu merkezi merkez ev kebap et pide bistro bar pub coffee house hotel butik cami muze kale kopru han hamam kilise magara gol golet selale yayla kanyon vadi baraj turbe medrese konak hoyuk kumbet manastir tepe dag carsi bedesten cesme kule kaplica plaj sahil orman anit dere irmak cay ada koy mezar zirve'.split())
TIP=['cami','muze','kale','kopru','han','hamam','kilise','magara','gol','golet','selale','yayla','kanyon','vadi','baraj','turbe','medrese','konak','hoyuk','kumbet','manastir','bedesten','cesme','kaplica','plaj','orman','anit','dere','irmak','cay','ada','zirve','dag','park']
BAD=re.compile(r'^\d{5}|/|mahalle|muhtarl|dernek|okul|yurt|emlak|durağ|istasyon|market|şirket|sokak|cadde|^bina$|sendika|eczane|hastane|sağlık|tamir|benzin|kurs|apartman|site(si)?$|resmi kurum|belediye',re.I)
kutu=json.load(open('/home/claude/kesif/sinirlar.json'))['iller']
E={r[0]:r for r in json.load(open('eslesme_54il.json'))}
R=json.load(open('dal/oneri/54il_1/sonuc.json'));EK=json.load(open('dal/oneri/54il_1/ek_arama.json'))
ILN={f(i):i for i in kutu}
def ilde(il,la,ln,adr):
    m=re.findall(r'/\s*([^/,]+?)\s*$',adr or '')
    if m and f(m[0]) in ILN: return ILN[f(m[0])]==il
    b=kutu[il]['kutu'];return b[0]-.02<=ln<=b[2]+.02 and b[1]-.02<=la<=b[3]+.02
def adp(r,g):
    a,b=tok(r[3]),tok(g);yer=set(tok(r[2]))|set(tok(r[4]))
    if not a or not b:return 0
    A=set(a);B=set(b);q=(A-GEN-yer)or(A-GEN)
    ta={t for t in TIP if t in A};tb={t for t in TIP if t in B}
    if ta and tb and not ta&tb:return 1
    j=fuzz.ratio(' '.join(a),' '.join(b))
    if A-yer==B-yer or j>=94:return 5
    if not q: return 1
    ek=B-A-yer-GEN
    if q<=B and not ek:return 4
    if q<=B and len(ek)<=1 and len(q)>=2:return 3
    if j>=86 and not (ta and not tb):return 3
    if B-GEN-yer and (B-GEN-yer)<=A and not(q-B):return 3
    return 1
if __name__=='__main__':
    O=[]
    for i,x in R.items():
        r=E[int(i[1:])];C=[]
        for n,c in enumerate(x['c']):
            t=x['t'] if n==0 and x['t'] else None
            C.append(dict(g=c[0],lat=c[1],lng=c[2],gk=(t and t[1]) or c[3],s=c[4],t=t))
        if not C:
            for q,tp,L in EK.get(i,[]):
                for l in L: C.append(dict(g=l[0],lat=l[1],lng=l[2],gk=l[3],s=l[4],t=None,ek=1))
        for c in C:
            c['ad']=adp(r,c['g']);c['il']=bool(c['lat']) and ilde(r[2],c['lat'],c['lng'],c['t'] and c['t'][2]);c['bad']=bool(BAD.search(c['gk'] or ''))
        C.sort(key=lambda c:-(c['ad']+(3 if c['il'] else 0)-(2 if c['bad'] else 0)))
        O.append((i,r,C))
    k=collections.Counter()
    for i,r,C in O:
        c=C[0] if C else None
        k[(r[8][:1],'yok' if not c else ('ad%d'%c['ad'],'il' if c['il'] else 'il-','bad' if c['bad'] else '',c['s']))]+=1
    for a,b in sorted(k.items(),key=lambda z:-z[1])[:60]:print(b,a)
    import pickle;pickle.dump(O,open('o12.pkl','wb'))
