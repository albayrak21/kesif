import json,sys,re,collections,hashlib
src,ilce,out=sys.argv[1:4]
G=['Mo','Tu','We','Th','Fr','Sa','Su'];T=dict(zip(G,['Pzt','Sal','Çar','Per','Cum','Cmt','Paz']))
def tel(t):
    if not t: return None
    if re.fullmatch(r'444\d{4}',t): return f'444 {t[3:5]} {t[5:]}'
    assert re.fullmatch(r'\d{10}',t),t
    return f'+90 {t[:3]} {t[3:6]} {t[6:8]} {t[8:]}'
def saat(s):
    gun=set();tr=[];osm=[]
    for x in s.split(';'):
        g,v=x.split(' ',1); a,_,b=g.partition('-'); i=G.index(a); k=G.index(b) if b else i
        for z in range(i,k+1): assert z not in gun,s; gun.add(z)
        gt=T[a]+('-'+T[b] if b else '')
        if v=='off': tr.append(gt+' kapalı'); osm.append(g+' off')
        else:
            P=[w.split('-') for w in v.split(',')]
            for w in P: assert len(w)==2 and all(re.fullmatch(r'\d\d:\d\d',q) for q in w),s
            tr.append(gt+' '+', '.join(f'{p} - {"00:00" if q=="24:00" else q}' for p,q in P)); osm.append(g+' '+','.join(f'{p} - {q}' for p,q in P))
    assert len(gun)==7,s
    return '; '.join(tr),'; '.join(osm)
K={'acik':"Google Haritalar'da açık",'bulunamadi':"Google Haritalar'da bulunamadı",'kapali':"Google Haritalar'da kalıcı olarak kapalı",'gecici_kapali':"Google Haritalar'da geçici olarak kapalı"}
TUR={'fitness','pilates','yoga','pt_studyo','ems','crossfit','dovus','dans','cimnastik','yuzme','tenis','spor_okulu','kurum_ici','spor_tesisi'}
import os,math
KON={}
kf=src.replace('.txt','.konum')
if os.path.exists(kf):
    for l in open(kf,encoding='utf8'):
        l=l.strip()
        if l: KON[l.split('|')[0]]=l.split('|')[1:]
OUT=[];NOT=[];DIS=set(m['id'] for m in json.load(open('c.json'))['k'])|{'spor-salonu-ov-f7e031cce5b347f3b924f0553d507bf9','diger-ov-552a56f76d4f42478ff010f113256d62'}
for l in open(src,encoding='utf8'):
    l=l.rstrip('\n')
    if l.startswith('## '): ilce=l[3:].strip(); continue
    if not l or l[0]=='#': continue
    f=[x.replace('¦','|') for x in l.split('|')]
    tam=f[3] in('acik','gecici_kapali','yanlis_ilce')
    bas=f[:9] if tam else f[:5]+['']*4
    bas+=['']*(9-len(bas)); son=['','','','']; ek={}
    for x in (f[9:] if tam else f[5:]):
        if not x: continue
        if re.match(r'(Mo|Tu)\b',x): z=0
        elif x in('E','H'): z=1
        elif x.startswith('https://www.instagram.com/'): z=2
        elif re.match(r'^(kimlere|dersler|site|havuz|mac|zincir|pt|eposta|epsil)=',x): ek=dict(y.split('=',1) for y in x.split(';')); continue
        else: z=3
        assert not son[z],l; son[z]=x
    f=bas+son
    i,ad,et,d,tur,yad,yt,web,adr,s,eng,ig,nt=f
    ana=None; bil=nt
    if d=='kopya':
        m=re.match(r'>(\S+) (.*)',nt); assert m,l; ana=m[1]; bil='aynı yer: '+m[2]
    p={}
    if tur:
        tt=tur.split(','); assert set(tt)<=TUR,l; p['tur']=tt
    if ek.get('mac'): p['zincir']=['macfit'];p['marka']='MACFit'
    if ek.get('zincir'): p['zincir']=[ek['zincir'].split(':')[0]];p['marka']=ek['zincir'].split(':')[1]
    if ek.get('pt'): p['kisisel_antrenor']=True
    if ek.get('eposta'): p['eposta']=ek['eposta'].split('>')[1]
    if ek.get('kimlere'): p['kimlere']=ek['kimlere']
    if ek.get('dersler'): p['dersler']=ek['dersler'].split(',')
    if ek.get('havuz'): p['havuz']=True
    if s: p['calisma_saatleri'],p['calisma_saatleri_osm']=saat(s);p['yirmi_dort_saat']=(s=='Mo-Su 00:00-24:00')
    if eng: p['engelli_erisimi']={'E':True,'H':False}[eng]
    if ig: assert ig.startswith('https://www.instagram.com/'),l; p['instagram']=ig
    if d=='kapali': p['faaliyet']='Kalıcı olarak kapalı görünüyor'
    if d=='gecici_kapali': p['faaliyet']='Geçici olarak kapalı görünüyor'
    o={'id':i,'durum_notu':d,'google':d in('acik','kapali','gecici_kapali','yanlis_ilce'),'site':[ek['site']] if ek.get('site') else [],'p':p,'sil':[],'dg':[]}
    ekle=lambda k,b,a=None:NOT.append({'id':i,'konu':k,'bilgi':b,'ana':a})
    ekle(d,(K[d]+('. '+bil if bil else '')) if d in K else bil,ana)
    if yad and yad!=ad: o['ad']=yad; ekle('ad_degisti','eski ad: '+ad)
    if yt and yt!=et: o['telefon']=tel(yt); ekle('telefon_degisti',f'eski: {tel(et) or "boş"} → yeni: {tel(yt)} (Google Haritalar)')
    if web.startswith('+'): o['web']=web[1:]; ekle('site_notu','web adresi Google Haritalar kaydından yazıldı: '+web[1:])
    elif web.startswith('-'): o['web']=None; ekle('web_silindi','eski: '+web[1:])
    if ek.get('eposta'): ekle('eposta_degisti','eski: '+(ek['eposta'].split('>')[0] or 'boş')+' → yeni: '+ek['eposta'].split('>')[1]+' (resmi site)')
    if ek.get('epsil'): o['sil']=['eposta']; ekle('eposta_degisti','silindi, eski: '+ek['epsil'])
    if adr: o['adres']=f'{adr}, {ilce}/Çanakkale'
    if i in KON:
        k=KON.pop(i); a,b=map(float,k[0].split(',')); c,e=map(float,k[1].split(','))
        mt=round(111320*math.hypot(a-c,(b-e)*math.cos(math.radians(a))))
        o['lat']=a;o['lng']=b
        ekle('konum_degisti',f'eski: {k[1]} → yeni: {k[0]} (Google Haritalar, {mt} m; {k[2]})')
        if len(k)>3: o['ilce']=k[3];o['adres']=k[4];ekle('ilce_degisti',f'eski: {ilce} → yeni: {k[3]}')
    OUT.append(o)
assert not KON,KON
ids=[o['id'] for o in OUT]; assert len(ids)==len(set(ids)); 
for n in NOT: assert n['ana'] is None or n['ana'] in ids or n['ana'] in DIS,n
b=json.dumps({'OUT':OUT,'NOT':NOT},ensure_ascii=False).encode(); open(out,'wb').write(b)
print(len(OUT),len(NOT),collections.Counter(o['durum_notu'] for o in OUT)); print('saat',sum('calisma_saatleri' in o['p'] for o in OUT),'adres',sum('adres' in o for o in OUT),'tel',sum('telefon' in o for o in OUT),'ad',sum('ad' in o for o in OUT))
print(hashlib.sha256(b).hexdigest())
