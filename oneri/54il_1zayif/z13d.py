import json,pickle,collections
from karar12 import *
import z13c
var,sor,yeni=pickle.load(open('s13.pkl','rb'));T={y['satir']:y for y in var+sor+yeni}
N=lambda s:set(map(int,s.split()))
yv=N("1687 3194 4303 4585 7628 7938 8043 9430");ev=N("185 1095 2115 2781 4696 4771 5276 5671 6326 6500 9300 9786 10142 10980")
ys=N("244 434 467 589 962 1815 2237 2294 3016 3162 3851 4369 4506 5003 5077 5358 5506 5572 6582 6693 6832 6890 7731 8046 8586 8759 9105 9741 10592 11130");vs=N("5979 7626 11403 11372 1337 9292 11437")
ey=N("660 3404 4324 2050 5153 10163 5584 9353 3915 4527 10216 3931 2197 1769")
V={y['satir'] for y in var};S={y['satir'] for y in sor};Y={y['satir'] for y in yeni}
assert yv|ev<=V and ys|vs<=S and ey<=Y
eY=(Y-ey)|yv|ys;eV=(V-yv-ev)|vs;eE=ev|(S-ys-vs)|ey
assert len(eY)+len(eV)+len(eE)==343
ekle=[T[s] for s in sorted(eY)];vr=[T[s] for s in sorted(eV)];el=[T[s] for s in sorted(eE)]
for y in ekle:y.pop('anahtar',None);y.pop('bizde',None);y.pop('bizde_id',None)
for y in el:y['neden']='bizde benzer adlı kayıt var, aynı yer mi belli değil'
gz=N("346 637 2202 3222 8063 11447");O=z13c.O;W=z13c.W;J=z13c.J;gizle=[];kap=[];K={k['satir'] for k in J['kapali']}
aday=set(T)
for i,r,C in O:
    s=int(i[1:])
    if s in aday:continue
    b=dict(satir=s,ad=r[3],il=r[2],ilce=r[4],tip=r[5],bizde=r[9],bizde_id=r[12])
    if C:c=C[0];b.update(google=c['g'],gk=c['gk'],lat=c['lat'],lng=c['lng'],durum=c['s'])
    if s in gz:
        w=W[s];assert w[7]=='acik' and mes(w[4],w[5],c['lat'],c['lng'])<200 if False else w[7]=='acik';gizle.append(dict(satir=s,id=w[1],ad=r[3],bizde=w[2],kategori=w[3],il=r[2],google=c['g'],gk=c['gk']));continue
    if s in K:b['neden']='Google kalıcı kapalı; bizdeki aday başka yer';kap.append(b);continue
    b['neden']='Google sonucu yok' if not C else 'sinema, ayrı işte ele alındı' if s==5348 else 'sonuç başka ilde' if c['ad']>=3 and not c['il'] else 'ad uyuşmuyor' if c['ad']<3 else 'ad ya da tür tam tutmuyor'
    el.append(b)
D='dal/oneri/54il_1zayif/'
for n,v in dict(ekle=ekle,zaten_var=vr,gizle=gizle,kapali_eklenmedi=kap,elle_bak=el).items():json.dump(v,open(D+n+'.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(ekle),len(vr),len(gizle),len(kap),len(el),'TOP',sum(map(len,(ekle,vr,gizle,kap,el))),collections.Counter(x['neden'] for x in el),collections.Counter(y['kategori'] for y in ekle),sum(bool(y['telefon']) for y in ekle))
import re
d=[(y['ad'],y['bizde'][1],y['bizde'][3]) for y in vr if y['bizde'][3]>150];print('uzak var',d)
print('tel eksik',sum(bool(y['telefon']) and not y['bizde'][4] for y in vr))
