import pickle,json
from karar12 import *
Y=pickle.load(open('y12.pkl','rb'));K=pickle.load(open('k12.pkl','rb'))
FX={'BELIRSIZ:bar':'bar','BELIRSIZ:dükkan':'magaza','BELIRSIZ:hediyelik eşya dükkanı':'magaza','DUKKAN':'magaza','BELIRSIZ:at turu (ATV/at)':'kultur','BELIRSIZ:ilginç yapı':'diger','BELIRSIZ:stadyum':'spor_tesisi','BELIRSIZ:cemevi':'ibadet','BELIRSIZ:tiyatro/sahne':'kultur'}
cik={4263,8756,10393,10367}
Z=[]
for y in Y:
    y['kategori']=FX.get(y['kategori'],y['kategori'])
    if y['ad'] in('Kitirti',) or y['ad'].startswith('Yöresel Peynir'): y['kategori']='restoran'
    if y['ad']=='BC ZONE PİLATES STUDİO': y['kategori']='spor_salonu'
    if y['satir'] in cik: continue
    yer=set(tok(y['il']))|set(tok(y['ilce']))
    q=[t for t in tok(y['ad']) if t not in GEN and t not in yer and len(t)>2] or [t for t in tok(y['ad']) if len(t)>2]
    y['anahtar']=sorted(q,key=len)[-2:];Z.append(y)
json.dump(dict(aday=Z,kayit=[dict(satir=k[0],ad=k[1],tip=k[2],id=k[5],grup=k[6],google=k[7],gk=k[8],s=k[9],uyum=k[10],il=k[11],lat=k[13],lng=k[14]) for k in K if k[5]]),open('dal/oneri/54il_1/aday.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(Z),len(K))
