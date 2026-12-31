import json,re,collections,os
from karar12 import f
D='dal/oneri/54il_1zayif/';ekle=json.load(open(D+'ekle.json'));gizle=json.load(open(D+'gizle.json'))
RT=[('kebap|ocakbasi','kebap'),('doner','doner'),('balik','balik'),('kofte(?!.*cig)','kofte'),('pide|lahmacun|etliekmek','pide_lahmacun'),('esnaf','ev_yemekleri'),('corba','corba'),('borek|gozleme','borek_gozleme'),('pizza','pizza'),('burger','burger')]
def tur(y):
    k,t=y['kategori'],f(y['tip']);g=f(y['gk']);n=f(y['ad'])
    def ilk(L,s):
        for a,b in L:
            if re.search(a,s):return [b]
    if k=='restoran':
        if re.search('cig ?kofte',n+' '+g):return['cigkofte']
        if re.search('kokorec|tantuni|kumpir',n):return['sokak_lezzetleri']
        return ilk(RT,t) or ilk([('pizza','pizza'),('hamburger','burger'),('doner','doner'),('kebap','kebap'),('pide','pide_lahmacun')],g)
    if k=='kafe':return ilk([('nargile','nargile'),('cay bahcesi','cay_bahcesi'),('kahvehane','kahvehane'),('pastane|tatli|baklava|katmer|kunefe','pastane'),('dondurma','dondurma'),('firin|simit','firin'),('kahveci','kahve')],t) or ['kafe']
    if k=='bar':return['bar']
    if k=='kultur':return ilk([('muze','muze'),('galeri','galeri'),('kutuphane','kutuphane'),('tiyatro','tiyatro')],t)
    if k=='spor_tesisi':return['stadyum']
    if k=='ibadet':return ['cami'] if 'cami' in t or 'kulliye' in t else ['kilise'] if re.search('kilise|manastir',t) else ['ibadethane']
    if k=='park_doga':return ilk([('mesire|piknik|kamp','piknik_alani'),('seyir|manzara','seyir_noktasi'),('^park','park'),('plaj','plaj_sahil'),('tarim','bahce'),('bungalov','piknik_alani')],t) or ['doga_alani']
    if k=='tarihi':return ilk([('kale|kule|burc|sur|tabya','kale_sur'),('kopru|cesme','su_yapisi'),('oren|antik kent|hoyuk|kaya|yeralti|tumulus','arkeoloji'),('anit','anit'),('hamam','hamam'),('han|carsi|bedesten','carsi_han'),('turbe|kumbet','turbe'),('saray','saray_kosk')],t) or ['tarihi_yapi']
def tel(t):
    d=re.sub(r'\D','',t or '')[-10:]
    return f'+90 {d[:3]} {d[3:6]} {d[6:8]} {d[8:]}' if len(d)==10 else (t or None)
Y=[]
for y in ekle:
    p={'liste_sayisi':1};x=tur(y)
    if x:p['tur']=x
    if y['gecici_kapali']:p['ek_bilgi']="Google'da geçici olarak kapalı görünüyor (31.12.2026)"
    if len(y['ad'])>90: print('uzun',y['ad'])
    w=y['web'];w=w if w and w.startswith('http') and 'google.' not in w else None
    o=dict(id=y['id'],kategori=y['kategori'],ad=y['ad'],lat=y['lat'],lng=y['lng'],p=p,satir=y['satir'],il=y['il'],ilce=None if y['ilce'] in(None,'belirsiz','Merkez') else y['ilce'])
    for k,v in dict(adres=y['adres'],telefon=tel(y['telefon']),web=w).items():
        if v:o[k]=v
    Y.append(o)
P=dict(KAPAT=[{'id':z['id'],'ad':z['bizde']} for z in gizle],YENI=Y)
assert len({z['id'] for z in gizle})==6 and len({y['id'] for y in Y})==107
c=collections.defaultdict(collections.Counter)
for y in Y:c[y['kategori']][str(y['p'].get('tur'))]+=1
print(dict(c));print('web',sum('web' in y for y in Y),'tel',sum('telefon' in y for y in Y),[y['web'] for y in Y if 'web' in y][:5],[y['telefon'] for y in Y if 'telefon' in y and not re.match(r'^\+90 \d{3} \d{3} \d\d \d\d$',y['telefon'])])
os.makedirs('dal/oneri/yazma_3112b',exist_ok=True);json.dump(P,open('dal/oneri/yazma_3112b/yazilan.json','w'),ensure_ascii=False)
