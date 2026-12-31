import pickle,json
from karar12 import *
src=open('paket12.py').read();ns={}
# kategori kurallari paket12'den
exec(src[:src.index('Y=[]')].replace("OK=set(","OKx=set("),globals())
O,A=pickle.load(open('oa13.pkl','rb'))
OK=set(map(int,"244 376 441 592 603 677 954 955 1015 1253 1257 1289 1410 1449 2050 2052 2081 2125 2758 3404 3450 3851 3854 3915 4303 4324 4585 4636 4638 4701 4702 4871 5207 5276 5362 5394 5533 5599 5602 5607 5617 5671 5699 5719 5735 5879 5881 6019 6553 6582 6606 6692 6694 6705 6922 7054 7116 7218 7329 7626 7681 7907 8043 8292 8349 8550 8711 8763 9055 9407 9439 10142 10150 10189 10481 10897 11107 11363 11475 11662 11717".split()))
FX={'BELIRSIZ:pub':'bar','DUKKAN':'magaza'}
Z=[]
for i,r,c,fl in A:
    s=int(i[1:])
    if not((c['ad']==5 and not fl) or s in OK) or s==5348:continue
    t=c['t'] or ['']*9;k=kat(r,c);k=FX.get(k,k)
    if k.startswith('BELIRSIZ'):
        T=f(r[5]);k='kultur' if re.search('teleferik|aktivite|merkez|turu|kultur',T) else 'magaza' if re.search('kitap|atoly|urun',T) else 'park_doga' if 'golet' in T else 'restoran' if r[6]=='Yeme-içme' else 'tarihi' if 'kosk' in T else k
    if 'at turu' in (r[5] or ''):k='kultur'
    yer=set(tok(r[2]))|set(tok(r[4]));q=[x for x in tok(r[3]) if x not in GEN and x not in yer and len(x)>2] or [x for x in tok(r[3]) if len(x)>2]
    Z.append(dict(id=f'oneri2-{s}',satir=s,ad=r[3],google=c['g'],gk=c['gk'],tip=r[5],il=r[2],ilce=r[4],kategori=k,liste=1,gecici_kapali=c['s']=='G',lat=c['lat'],lng=c['lng'],telefon=t[3] or None,adres=t[2] or None,web=t[4] or None,bizde_id=r[12],anahtar=sorted(q,key=len)[-2:]))
kap=[dict(satir=int(i[1:]),id=r[12]) for i,r,C in O if C and C[0]['s']=='K' and C[0]['ad']>=3 and C[0]['il']]
print(len(Z),collections.Counter(z['kategori'] for z in Z),'K',len(kap),[ (z['ad'],z['tip']) for z in Z if z['kategori'].startswith('BEL')])
json.dump(dict(aday=Z,kapali=kap),open('dal/oneri/54il_1zayif/aday.json','w'),ensure_ascii=False,separators=(',',':'))
