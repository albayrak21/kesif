import pickle,json,collections
from karar12 import *
ekle,var,sup,gizle,ke,ac=pickle.load(open('s12.pkl','rb'));O=pickle.load(open('o12.pkl','rb'))
yanlis={'Uluhan Camii','Çamkoru Göleti','Geriş Tepesi','Pir Baba Parkı','Niksar Arasta','Akarsu Köyü Mağarası','Görnek Tabiat Parkı','Yeni Kapı','Barutçu Kebap Salonu','Erzurum Bakırcılar Camii','Gölebakan Camii','Kongre ve Kent Müzesi','Uzundere Göl Seyir Kamp Piknik Alanı','Lemon Cafe Avanos & Cave Hotel'}
for y in [y for y in var if y['ad'] in yanlis]: var.remove(y);y['neden']='yakında benzer adlı kayıt var';sup.append(y)
elle_ok={'Grand maksim gazinosu','Gaziantep Yılmaz Usta Baklava & Kadayıf','Konyalı Ömer Usta','Meşhur Dürümcü DURAN EMMİ','Birecik Lezzet Diyarı Et ve Balık Lokantası','Mahrouseh Sweet','Muf Roma kitchen coffee','Osmanlı Ocakbaşı Terbiyesiz Tavuk ve Kuşbaşı','Viane Kahvaltı & Cafe','Şah-ı Tat Van','Van Büyükşehir Belediyesi Sosyal Tesisleri','Kafkasör Yatık Döner','Dumrul'}
for z in [z for z in ke if z['ad'] in elle_ok]: assert z['mes']<200;ke.remove(z);z.pop('neden');gizle.append(z)
zg=[z for z in ke if z['neden']=='zaten gizli'];ke=[z for z in ke if z not in zg]
s=set(y['satir'] for y in ekle+var+sup);kap=[];elle=[]
tekrar={4263,8756,10393,10367};tk=[]
for i,r,C in O:
    n=int(i[1:])
    if r[8][0]!='5' or n in s: continue
    if n in tekrar: tk.append(n);continue
    b=dict(satir=n,ad=r[3],il=r[2],ilce=r[4],tip=r[5])
    if not C: elle.append({**b,'neden':'Google sonucu yok'});continue
    c=C[0];b.update(google=c['g'],gk=c['gk'],lat=c['lat'],lng=c['lng'],durum=c['s'])
    if c['s']=='K' and c['ad']>=3 and c['il']: kap.append(b);continue
    ne='sonuç başka ilde' if c['ad']>=3 and not c['il'] else 'ad uyuşmuyor' if c['ad']<3 else 'sonuç köy, adres ya da başka türde' if c['bad'] else 'ad ya da ilçe tam tutmuyor'
    elle.append({**b,'neden':ne})
D='dal/oneri/54il_1/'
for n,v in dict(ekle=ekle,zaten_var=var,gizle=gizle,elle_bak=elle+sup+ke,kapali_eklenmedi=kap,dosya_kapali_google_acik=ac).items(): json.dump(v,open(D+n+'.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(ekle),len(var),len(gizle),'elle',len(elle+sup+ke),collections.Counter(x['neden'] for x in elle+sup+ke),'kapali',len(kap),'acik',len(ac),'gizli',len(zg),'tekrar',len(tk),'TOP',sum(map(len,(ekle,var,gizle,elle,sup,ke,kap,ac,zg,tk))))
print(collections.Counter(y['kategori'] for y in ekle),len({y['id'] for y in ekle}),sum(bool(y['telefon']) for y in ekle),sum(y['gecici_kapali'] for y in ekle))
