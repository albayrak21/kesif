import json,re,collections,difflib
TR=str.maketrans('ıİşŞğĞüÜöÖçÇâÂîÎûÛéôÔ','iissgguuooccaaiiuueoo')
def nrm(s): return re.sub(r'[^a-z0-9]+',' ',(s or '').translate(TR).lower()).strip()
G={'cami':'cami camii cami camisi mescid mescidi mescit cam mosque serifi'.split(),
'cesme':'cesme cesmesi cesmeleri sebil sebili sebilleri selsebil fountain sadirvan sadirvani'.split(),
'sarnic':'sarnic sarnici maksem maksemi kemer kemeri bent bendi havuz havuzu cistern'.split(),
'turbe':'turbe turbesi turbeleri kabri mezari hazire haziresi makam makami'.split(),
'hamam':'hamam hamami'.split(),
'konut':'yali yalisi kosk kosku konak konagi saray sarayi kasir kasri villa villasi evi evleri ev apartmani apartman'.split(),
'kilise':'kilise kilisesi sinagog sinagogu ayazma ayazmasi manastir manastiri sapel sapeli church patrikhanesi katedrali'.split(),
'tekke':'tekke tekkesi dergah dergahi zaviye zaviyesi mevlevihanesi mevlevihane'.split(),
'han':'han hani carsi carsisi pasaj pasaji bedesten bedesteni gecidi arastasi arasta'.split(),
'medrese':'medrese medresesi kutuphane kutuphanesi darulkurrasi darulhadis imaret imareti mektebi mektep okulu lisesi sibyan darussifasi daruşşifa'.split(),
'kulliye':'kulliye kulliyesi'.split(),
'muze':'muze muzesi museum galeri galerisi'.split(),
'kale':'kule kulesi kale kalesi sur surlari hisar hisari kapi kapisi burcu burc'.split(),
'meydan':'meydan meydani park parki forumu forum korusu'.split(),
'anit':'anit aniti heykel heykeli bust bustu sutun sutunu dikilitas abidesi abide'.split(),
'diger':'istasyonu gari iskelesi kislasi hastanesi koprusu deniz feneri fabrikasi tophanesi'.split()}
W={w:g for g,l in G.items() for w in l}
GEN=set('tarihi istanbul ve the of hz hazretleri eski ermeni rum ortodoks suryani kadim tc muftulugu kultur turizm bakanligi han saint st'.split())
ROM={'1':'i','2':'ii','3':'iii','4':'iv','5':'v','6':'vi'}
KG=[('cami','cami'),('ibadet','cami'),('kilise','kilise'),('sinagog','kilise'),('hamam','hamam'),('muze','muze'),('mezar','turbe'),('turbe','turbe'),('cesme','cesme'),('kale','kale'),('park','meydan'),('heykel','anit'),('anit','anit')]
KOTU=re.compile(r'kafe|restoran|lokanta|otel|tatli|firin|dukkan|magaza|market|kuafor|guzellik|emlak|insaat|geliştirme|gelistirme|apartman|spor|eczane|avukat|sirket|bar$|pastane|kahve|yayin|dernek|okul|lise|hastane|klinik|pansiyon|konut|site|otopark|oto |servis|ofis|ajans|durak|ulasim|toplu|duragi|metro|tramvay|semt|mahalle|cocuk|satici|toptanci|kiralik|matbaa|kirtasiye|atolye')
ADRES=re.compile(r'\b(sk|cd|cad|sok|bulv|no)\b|\b\d{5}\b|istanbul$')
def parca(s):
    t=nrm(re.sub(r'[,(].*','',s) if len(nrm(re.sub(r'[,(].*','',s)))>4 else s).split()
    t=[ROM.get(x,x) for x in t]
    son=[x for x in t if x in W]
    gs={W[x] for x in son} if (' ve ' in ' '+nrm(s)+' ' or '/' in s) else ({W[son[-1]]} if son else set())
    return [x for x in t if x not in GEN and x not in W and not(x in('t','c'))],gs
ES={'haci':'haci','pasa':'pasa'}
def es(a,b): return a==b or (len(a)>3 and len(b)>3 and (difflib.SequenceMatcher(None,a,b).ratio()>=.8))
ZAY={'pasa','aga','bey','efendi','sultan','hatun','haci','valide','ahmet','ahmed','mehmet','mehmed','mustafa','ali','hasan','huseyin','buyuk','kucuk','yeni','aya','ayios','ayia','hagios','rum','ortodoks','ermeni','ii','iii','i','iv'}
def benz(a,b):
    A,gA=parca(a);B,gB=parca(b)
    if nrm(a)==nrm(b): return 1,1,gA,gB,True
    if not A or not B:
        return (1,1,gA,gB,False) if ''.join(sorted(nrm(a).split()))==''.join(sorted(nrm(b).split())) else (0,0,gA,gB,False)
    w=lambda x:.5 if x in ZAY else 1
    ra=sum(w(x) for x in A if any(es(x,y) for y in B))/sum(map(w,A))
    rb=sum(w(y) for y in B if any(es(x,y) for x in A))/sum(map(w,B))
    ja,jb=''.join(A),''.join(B)
    if difflib.SequenceMatcher(None,ja,jb).ratio()>=.88: ra=max(ra,.95);rb=max(rb,.95)
    guclu=any(x not in ZAY and any(es(x,y) for y in B) for x in A)
    return ra,rb,gA,gB,guclu or ja==jb
UY=[{'cesme','sarnic'},{'cami','tekke','kulliye','turbe'},{'medrese','kulliye'},{'cami','kilise'},{'muze','konut'},{'muze','medrese'},{'muze','tekke'},{'muze','hamam'},{'muze','cami'},{'muze','kilise'},{'kale','anit'},{'kale','muze'},{'konut','medrese'}]
def uyum(gA,ad,kat,gB):
    k=nrm(kat)
    if gB: g=gB
    else: g={v for p,v in KG if p in k}
    if not gA or not g: return 1   # bilinmiyor
    if gA&g: return 2
    if {'cami'}==gA and g=={'cesme'} or {'cesme'}==gA: return 2 if g&{'cesme','sarnic'} else 0
    return 1 if any(gA&u and g&u for u in UY) and not (gA=={'turbe'} and g=={'cami'}) and not(gA=={'cami'} and g=={'turbe'}) else 0
def degerlendir(ad,c):
    """c=[ad,lat,lng,kat,durum,_,d,_] -> (sinif,neden)"""
    d=c[6]; ra,rb,gA,gB,gu=benz(ad,c[0])
    R=set('i ii iii iv v vi'.split()); pa=set(parca(ad)[0])&R; pb=set(parca(c[0])[0])&R
    if pa and pb and pa!=pb: return 'hayir',0
    sayi=set(re.findall(r'\d+',re.sub(r'\(.*?\)','',ad)))-set('123456')
    if sayi and not sayi<=set(re.findall(r'\d+',c[0])): return 'hayir',0
    cz=200 if (gA&{'cesme','sarnic'} or ',' in ad or '(' in ad) else 500
    u=uyum(gA,ad,c[3],gB); k=nrm(c[3]); ayni=nrm(ad)==nrm(c[0]) or (ra>=.95 and rb>=.95 and u==2)
    sokak=bool(re.search(r'\b(sk|sokak|cd|caddesi|cad|mah|mahallesi|duragi|otopark\w*)$',nrm(c[0])))
    kotu=bool(KOTU.search(k)) or sokak or (bool(ADRES.search(k)))
    if u==0 or sokak: return 'hayir',(ra+rb)/2
    if kotu and not(ayni and d<=100 and u==2): return ('belirsiz' if ra>=.9 and d<=150 and u==2 else 'hayir'),(ra+rb)/2
    if not gu and not ayni and not(ra>=.9 and rb>=.9): return ('belirsiz' if ra>=.8 and d<=100 else 'hayir'),(ra+rb)/2
    if ayni and d<=cz: return 'kesin',1
    if ayni and d<=3000: return 'uzak',1
    if ra>=.8 and rb>=.45 and d<=150 : return 'kesin',(ra+rb)/2
    if ra>=.5 and rb>=.8 and d<=60: return 'kesin',(ra+rb)/2
    if ra>=.8 and rb>=.6 and d<=3000: return ('belirsiz' if d<=500 else 'uzak'),(ra+rb)/2
    if ra>=.5 and rb>=.4 and d<=100: return 'belirsiz',(ra+rb)/2
    return 'hayir',(ra+rb)/2
SI={'kesin':3,'uzak':2,'belirsiz':1,'hayir':0}
def main():
    o=json.load(open('sonuc.json'));g={r[0]:r for r in json.load(open('girdi_tarihi.json'))['k']};h=json.load(open('kimlik.json'))
    try:
        import math
        for i,L in json.load(open('ek.json')).items():
            for q in L:
                for c in q[2]:
                    if i in o and not o[i]['c']:
                        r=g[i];d=round(111320*math.hypot(c[1]-r[2],(c[2]-r[3])*math.cos(math.radians(r[2]))))
                        o[i]['c'].append([c[0],c[1],c[2],'' if c[3]=='bina' else c[3],c[4],0,d,0]);o[i]['bina']=c[3]=='bina';break
    except FileNotFoundError: print('ek yok')
    A={r['id']:r for r in json.load(open('hepsi.json'))}
    out={}
    for i,r in g.items():
        x=o[i];en=None
        for n,c in enumerate(x['c']):
            s,b=degerlendir(A[h[i]]['ad'],c)
            s2,b2=degerlendir(r[1],c)
            if SI[s2]>SI[s]: s,b=s2,b2
            p=(SI[s],b-c[6]/3000-(.3 if c[4]=='K' else 0),n)
            if en is None or p[:2]>en[0][:2]: en=(p,s,n,c)
        adr=bool(re.search(r',.*,\s*\d+[\w/ ]*$',A[h[i]]['ad']))
        out[i]={'i':i,'id':h[i],'ad':A[h[i]]['ad'],'ilce':r[4],'sinif':en[1] if en else 'hayir','n':en[2] if en else None,'c':en[3] if en else None,'t':x['t'] if en and en[2]==0 else None,'adres_adli':adr}
    # ayni Google yerine dusen birden cok kayit
    y=collections.defaultdict(list)
    for v in out.values():
        if v['sinif']=='kesin': y[(round(v['c'][1],6),round(v['c'][2],6),v['c'][0])].append(v)
    for k,L in y.items():
        if len(L)>1:
            L.sort(key=lambda v:(nrm(v['ad'])!=nrm(k[2]),not(parca(v['ad'])[1]&parca(k[2])[1]),v['c'][6]))
            for v in L[1:]: v['sinif']='ayni_yer'; v['es']=L[0]['id']; v['es_ad']=L[0]['ad']
    json.dump(list(out.values()),open('sinif.json','w'),ensure_ascii=False)
    return out
if __name__=='__main__':
    import random;random.seed(7)
    out=main();c=collections.Counter(v['sinif'] for v in out.values());print(c)
    for s in c:
        L=[v for v in out.values() if v['sinif']==s];print('##',s,len(L))
        for v in random.sample(L,min(45 if s!='hayir' else 40,len(L))):
            q=v['c'];print('  ',v['i'],v['ad'],'=>',q and (q[0],q[3],q[4],q[6]),v.get('es_ad',''))
