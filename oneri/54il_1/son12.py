import json,glob,re,math,pickle,collections
from karar12 import *
import karar12
def oku(p):
    t=json.load(open(p))['result'];m=re.search(r'<untrusted-data-[^>]+>\n(.*)\n</untrusted',t[t.index('boundaries.')+5:],re.S);return json.loads(m.group(1))
B={};KR=[]
for p in glob.glob('/tmp/claude-tool-results/*/toolu_*.txt'):
    d=oku(p)[0]
    if 'r' in d: B.update(d['r'] or {});print(p[-12:],d['sn'],len(d['r']))
    elif 'l' in d: KR=d['l']
J=json.load(open('dal/oneri/54il_1/aday.json'))
mes=lambda a,b,c,d:round(111320*math.hypot(a-c,(b-d)*math.cos(math.radians(a))))
def es(ad,il,ilce,bz): return adp([0,0,il,ad,ilce],bz)
YE={'restoran','kafe','bar','meyhane','kahvalti','magaza'}
ekle=[];var=[];supheli=[]
for y in J['aday']:
    food=y['kategori'] in YE;L=B.get(str(y['satir']),[]);h=None;u=None
    for id_,ad,k,d,t in L:
        s=max(es(y['ad'],y['il'],y['ilce'],ad),es(y['google'],y['il'],y['ilce'],ad))
        tel=t and y['telefon'] and re.sub(r'\D','',t)[-10:]==re.sub(r'\D','',y['telefon'])[-10:]
        gezik=k not in('ulasim','konaklama','egitim','otopark','market','arac') 
        if (s>=4 and d<=(500 if food else 1000) and (gezik or d<60)) or (s>=3 and d<=100 and (gezik or d<30)) or (tel and d<300): h=h or (id_,ad,k,d,t)
        elif s>=4 and gezik and d<=(1500 if food else 5000) : u=u or (id_,ad,k,d,t)
    y.pop('anahtar',None)
    if h: var.append({**y,'bizde':h})
    elif u: supheli.append({**y,'neden':'yakında aynı adlı kaydımız var','bizde':u})
    else: ekle.append(y)
print('ekle',len(ekle),'var',len(var),'supheli',len(supheli))
print(collections.Counter(y['kategori'] for y in ekle),collections.Counter(y['il'] for y in ekle).most_common(8),sum(y['gecici_kapali'] for y in ekle),sum(bool(y['telefon']) for y in ekle))
print('VAR',[(y['ad'],y['bizde'][1:4]) for y in var]);print('SUP',[(y['ad'],y['bizde'][1:4]) for y in supheli])
kk={k['satir']:k for k in J['kayit']};gizle=[];ke=[];ac=[]
for s,id_,ad,kat,la,ln,tel,du,dt,il,ilce in KR:
    k=kk[int(s)];r=E[int(s)];d=mes(la,ln,k['lat'],k['lng']) if k['lat'] else None
    z=dict(satir=int(s),id=id_,ad=k['ad'],bizde=ad,kategori=kat,il=il,google=k['google'],gk=k['gk'],mes=d,durum=du,grup=k['grup'],dogrulama=dt)
    a1=k['uyum'];a2=es(ad,il,ilce,k['google'])
    if k['s']=='K':
        if du!='acik': z['neden']='zaten gizli';ke.append(z)
        elif a1>=4 and a2>=4 and k['il'] and d<=1000 and k['tip'] in('Yeme-içme','Gece hayatı'): gizle.append(z)
        else: z['neden']='kapalı ama kayıt eşleşmesi zayıf ya da uzak' if k['tip'] in('Yeme-içme','Gece hayatı') else 'gezi yeri, kapalı bilgisine güvenilmez';ke.append(z)
    elif a1>=4 and k['il']: z['neden']='dosya kapalı diyor, Google açık';ac.append(z)
    else: z['neden']='Google sonucu tutmadı';ke.append(z)
print('GIZLE',len(gizle),[(z['ad'],z['bizde'],z['mes'],z['kategori']) for z in gizle])
print('KAPALI ELLE',collections.Counter(z['neden'] for z in ke),[(z['ad'],z['bizde'],z['mes']) for z in ke if 'zayıf' in z['neden']]);print('ACIK',len(ac))
pickle.dump((ekle,var,supheli,gizle,ke,ac),open('s12.pkl','wb'))
