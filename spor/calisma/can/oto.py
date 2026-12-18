import json,re,sys,math,collections
# python3 oto.py <bas> <son> <karar> <cikti.txt>
bas,son,kar,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
D=json.load(open('c.json'));K=D['k'];R=D['r'];DET=D['d']
try: DET.update(json.load(open('ekdet.json')))
except FileNotFoundError: pass
TR=str.maketrans('ıİşŞğĞüÜöÖçÇâî','iissgguuooccai')
nz=lambda s:re.sub(r'[^a-z0-9]','',s.translate(TR).lower())
tl=lambda t:(lambda x:x[2:] if len(x)==12 else x[1:] if len(x)==11 and x[0]=='0' else x)(re.sub(r'\D','',t or ''))
GN={'Pazartesi':0,'Salı':1,'Çarşamba':2,'Perşembe':3,'Cuma':4,'Cumartesi':5,'Pazar':6};G=['Mo','Tu','We','Th','Fr','Sa','Su']
def saat(L):
    h={}
    for x in L:
        m=re.match(r'(Pazartesi|Cumartesi|Pazar|Salı|Çarşamba|Perşembe|Cuma)(.*)',x)
        if not m: return None
        v=m[2]
        if 'Kapalı' in v: h[GN[m[1]]]='off';continue
        if '24 saat' in v: h[GN[m[1]]]='00:00-24:00';continue
        P=re.findall(r'(\d\d:\d\d)\s*[–-]\s*(\d\d:\d\d)',v)
        if not P: return None
        h[GN[m[1]]]=','.join(a+'-'+('24:00' if b=='00:00' else b) for a,b in P)
    if len(h)!=7: return None
    r=[];i=0
    while i<7:
        j=i
        while j<6 and h[j+1]==h[i]: j+=1
        r.append(G[i]+('-'+G[j] if j>i else '')+' '+h[i]); i=j+1
    return ';'.join(r)
def adres(a,ilce):
    a=a.replace('i\u0307','i').replace('|',' ');a=re.sub(r',?\s*Türkiye$','',a);a=re.sub(r'\s*\d{5}\s*[^\W\d_]+/(?=[^/]+/\s*Çanakkale$)','',a)
    m=re.search(r'([^\W\d_]+)\s*/\s*Çanakkale(\s+Province)?$',a); il=m[1] if m else None
    a=re.sub(r',?\s*(\d{5}\s*)?([^\W\d_]+\s*)?/\s*Çanakkale(\s+Province)?$','',a)
    a=re.sub(r',?\s*\d{5}(?=\s*(Çanakkale|[^\W\d_]+$|,|$)).*$','',a)
    a=re.sub(r'[,\s/]*(Çanakkale|'+ilce+r')$','',a);a=re.sub(r'[,\s/]*'+ilce+'$','',a).strip(' ,')
    a=re.sub(r'(Sk|Cd)\. :(?=\d)',r'\1. No:',a);a=re.sub(r'^Mahallesi, ','',a)
    return a,il
def tur(c,ad):
    n=(ad+' '+c.get('ad','')).translate(TR).lower();k=c.get('kat') or c.get('k') or '';t=[]
    def e(x):
        if x not in t: t.append(x)
    if re.search(r'crossfit|cross ?box',n): e('crossfit')
    if re.search(r'personal|coach|\bpt\b|trainer',n): e('pt_studyo')
    if re.search(r'\bems\b',n): e('ems')
    if 'ilates' in n or 'reformer' in n or 'Pilates' in k: e('pilates')
    if 'yoga' in n or 'Yoga' in k: e('yoga')
    if re.search(r'boks|boxing|fight|\bmma\b|muay|judo|karate|taekw|tekvando|kick|jiu|aikido|wing|dovus|capoeira|wushu|kung',n) or re.search(r'Boks|Dövüş|Tekvando|Karate|Judo',k): e('dovus')
    if re.search(r'\bdans|dance|zumba',n) or 'Dans' in k: e('dans')
    if re.search(r'cimnastik|gymnast',n) or 'Cimnastik' in k: e('cimnastik')
    if re.search(r'yuzme|swim|havuz',n) or 'Yüzme' in k: e('yuzme')
    if re.search(r'tenis|tennis',n) or 'Tenis' in k: e('tenis')
    if not t: e('fitness')
    return t
ORTAK={'2422803500','2243687981'}
KAR={}
for l in open(kar,encoding='utf8'):
    l=l.rstrip('\n')
    if l and l[0]!='#':
        f=l.split('|'); assert int(f[0]) not in KAR,l; KAR[int(f[0])]=f[1:]
dom0=lambda u:re.sub(r'^https?://','',u.lower()).split('/')[0]
KUL={};KT=[]
EK={}
for l in open('site.ek',encoding='utf8'):
    f=l.rstrip('\n').split('|')
    if f[0].isdigit(): EK[int(f[0])]=dict(x.split('=',1) for x in f[1:] if x)
HO=set(open('ho.txt').read().split())|{'fitlablifeclub.com','www.medsports.com.tr','www.nefestaichi.com','www.gymartcoaching.com.tr','www.gymkong.com.tr','www.xfitness.com.tr'}
OLU=set(open('olu.txt').read().split())
for j,e in EK.items():
    if j in KAR and KAR[j][0] in('A','E','AC'):
        v=dict(x.split('=',1) for x in KAR[j][1:])
        for a,b in e.items():
            if a=='not' and v.get('not'): v['not']=v['not']+' '+b
            elif a=='web' or a not in v: v[a]=b
        KAR[j]=[KAR[j][0]]+[f'{a}={b}' for a,b in v.items()]
YALIN=[];T=[];KO=[];BAK=[];AD=[];WB=[];TASI=[];ILC=[]
for i in range(bas,son):
    m=K[i];id=m['id'];ad=m['ad'];t0=tl(m['telefon']);w0=m['web'] or '';C=R.get(id)
    if not T or sonil!=m['ilce']: sonil=m['ilce'];T.append('## '+sonil)
    if C is None: BAK.append(f'{i} {ad}: taranmadı');continue
    k=KAR.get(i);c=C[0] if C else None;o={}
    if k is None:
        ok=c and ((c['t'] and (c['b']>=.5 or c['d']<60)) or (c['b']>=.8 and c['d']<60))
        if not ok: BAK.append(f"{i} {ad} [{t0}|{w0[:60]}|{(m['adres'] or '')[:60]}] => "+' ; '.join(f"{x['ad'][:50]}{'('+x['s']+')' if x['s'] else ''} {x['k']} {x['d']}m {tl(x['tel'])}{' T' if x['t'] else ''}" for x in C[:4]));continue
        kod='A';o=dict(EK.get(i,{}))
    else:
        kod=k[0]
        for x in k[1:]:
            a,_,b=x.partition('=');o[a]=b
    adk=ad.replace('|','¦')
    if kod[0] in 'BISO' or kod=='KP0':
        d={'B':'bulunamadi','I':'kurum_ici','S':'salon_degil','O':'kopya'}.get(kod[0],'kapali')
        n=o.get('not','')
        if kod[0]=='O': n='>'+(K[int(o['ana'])]['id'] if o['ana'].isdigit() else o['ana'])+' '+n
        T.append('|'.join([id,adk,t0,d,o.get('tur','kurum_ici' if d=='kurum_ici' else ''),'',n]))
        if o.get('tasi')=='1':
            c=C[int(o.get('c',0))];e=DET.get(c['f'],{});KO.append(f"{id}|{e.get('lat') or c['lat']},{e.get('lng') or c['lng']}|{m['lat']},{m['lng']}|{o['ger']}")
        continue
    n=int(o.get('c',0))
    kk=C[n].get('k') or (DET.get(C[n]['f']) or {}).get('kat','') if n<len(C) else ''
    if 'tur' not in o and not re.search(r'[Ss]por|[Ff]it|ilates|[Yy]oga|Boks|Dövüş|Dans|Tekvando|Karate|Cimnastik',kk): KT.append(f'{i} {ad} -> {C[n]["ad"]} [{kk}]')
    if kod=='E': c=None;e={}
    else:
        c=C[n];e=DET.get(c['f'])
        if not e and (kod=='KP' or c['s']=='K'): e={'ad':c['ad']}
        if not e: e={'ad':c['ad'],'lat':c['lat'],'lng':c['lng'],'tel':c['tel']};YALIN.append(i)
        if not e: BAK.append(f"{i} {ad}: DET yok -> {c['ad']} {c['f']}");continue
    s=(c or {}).get('s','') or ''
    if c: KUL.setdefault(c['f'],[]).append(i)
    d={'K':'kapali','G':'gecici_kapali'}.get(s[:1],'acik') if kod=='A' else {'E':'acik','AC':'acik','KP':'kapali','GK':'gecici_kapali'}[kod]
    dx=e.get('durum','') if e else ''
    if d=='acik' and dx and 'apalı' in dx and kod=='A': d='gecici_kapali' if 'eçici' in dx else 'kapali'
    gad=re.sub(r'\s+',' ',e.get('ad','')).strip()
    yad=o.get('ad','')
    if yad=='G': yad=gad
    if not yad and gad and nz(gad)!=nz(ad) and d!='kapali' and 'ad' not in o: AD.append(f'{i} {ad}  ->  {gad}')
    tt='' if o.get('tur')=='-' else o.get('tur') or ','.join(tur({**(c or {}),**e},ad))
    if d=='kapali': T.append('|'.join([id,adk,t0,d,tt,'',o.get('not','') or (f"Google'da '{gad}'." if nz(gad)!=nz(ad) else '')]));continue
    t1=tl(e.get('tel',''));yt=o.get('tel',t1 if t1!=t0 else '')
    if yt=='0':yt=''
    if yt and not re.fullmatch(r'\d{10}|444\d{4}',yt): BAK.append(f'{i} tel? {yt}');yt=''
    gw=re.sub(r'[?#].*$','',e.get('web',''));ig=o.get('ig','')
    if ig and not ig.startswith('http'): ig='https://www.instagram.com/'+ig
    if 'instagram.com' in gw:
        if not ig:
            z=re.search(r'instagram\.com/([^/]+)',gw); ig='https://www.instagram.com/'+z[1] if z and z[1] not in('p','reel') else ''
        gw=''
    w=o.get('web')
    dom=lambda u:re.sub(r'^(https?://)?(www\.)?','',u.lower()).split('/')[0]
    if w is None:
        w=''
        if gw and not w0: 
            if re.search(r'google\.|wa\.me|whatsapp|facebook|linktr|g\.co$|youtube|youtu\.be|goo\.gl|bit\.ly',dom(gw)): WB.append(f'{i} {ad}: bos, G {gw}')
            else: w='+'+gw
        elif gw and w0 and dom(gw)!=dom(w0): WB.append(f'{i} {ad}: biz {w0[:80]} | G {gw}')
    elif w=='G': w='+'+gw
    elif w=='0': w=''
    ar,il=adres(e.get('adr',''),m['ilce']) if e else ('',None)
    if 'adr' in o: ar=o['adr'];il=None if ar else il
    if il and il!=m['ilce']: ILC.append(f"{i} {ad}: {e['adr']} {c['d']}m")
    if not re.search(r'\d|Cd|Cad|Sk|Sok|Blv|Sit',ar) and 'adr' not in o: ar=''
    st=o.get('saat') or (saat(e.get('saat',[])) if e.get('saat') else '') or ''
    if e.get('saat') and not st: BAK.append(f"{i} saat? {e['saat']}")
    if st=='0': st=''
    eg='';E0=e.get('eng') or []
    if E0: eg='H' if E0[0].endswith('yok') else 'E'
    ek=';'.join(f'{a}={o[a]}' for a in('kimlere','dersler','site','havuz','mac','zincir','pt','eposta','epsil') if a in o)
    if 'pt_studyo' in tt and 'pt=' not in ek: ek=(ek+';' if ek else '')+'pt=1'
    if 'pt_studyo' in tt and ek.startswith('pt=1'): pass
    if ek.startswith('pt=')  or re.match(r'(kimlere|dersler|site|havuz|mac|zincir|eposta|epsil)=',ek) or not ek: pass
    else: raise SystemExit(ek)
    nt0=''
    if w.startswith('+') and dom0(w[1:]) in OLU|HO: nt0=f"Google'daki site ({dom0(w[1:])}) "+('yalnız http ile açılıyor' if dom0(w[1:]) in HO else 'açılmıyor')+', yazılmadı.'; w=''
    if w.startswith('+http://'): w='+https://'+w[8:]
    son_web=w[1:] if w.startswith('+') else '' if w.startswith('-') else w0
    nt=' '.join(x for x in(o.get('not',''),nt0) if x)
    if son_web and dom0(son_web) in OLU: nt=(nt+' ' if nt else '')+f'Sitesi ({dom0(son_web)}) 18.12.2026 kontrolünde açılmadı.'
    row=[id,adk,t0,d,tt,(yad if yad!=ad else '').replace('|','¦'),yt,w,ar,st,eg,ig,nt,ek]
    while row and not row[-1]: row.pop()
    if len(row)<9: row+=['']*(9-len(row))
    T.append('|'.join(row))
    if c and o.get('tasi')!='0':
        la,ln=e.get('lat') or c['lat'],e.get('lng') or c['lng']
        mt=111320*math.hypot(la-m['lat'],(ln-m['lng'])*math.cos(math.radians(la)))
        wy=re.search(r'-w\d+$',id)
        if mt>(60 if wy else 25) or 'ilce' in o:
            ger='aynı ad ve telefon' if c['t'] else o.get('ger','aynı ad')
            TASI.append(f"{i} {ad} {mt:.0f}m {'T' if c['t'] else '-'} b{c['b']} {d} | biz: {(m['adres'] or '')[:60]} | G: {ar}")
            KO.append(f"{id}|{la},{ln}|{m['lat']},{m['lng']}|{o.get('ger',ger)}"+(f"|{o['ilce']}|{o['tamadr']}" if 'ilce' in o else ''))
open(out,'w',encoding='utf8').write('\n'.join(T)+'\n');open(out.replace('.txt','.konum'),'w',encoding='utf8').write('\n'.join(KO)+('\n' if KO else ''))
json.dump(KUL,open(out.replace('.txt','.kul'),'w'))
import glob
TUM={}
for g in glob.glob('p*.kul'):
    for f,v in json.load(open(g)).items(): TUM.setdefault(f,set()).update(v)
BAK+=[f'IKIZ {sorted(v)} {[K[x]["ad"] for x in sorted(v)]}' for v in TUM.values() if len(v)>1]
print('YALIN',YALIN)
for b,L in(('BAK',BAK),('KAT',KT),('AD',AD),('WEB',WB),('ILCE',ILC),('TASI',TASI)): print(f'\n== {b} {len(L)}');print('\n'.join(L))
print(sum(not t.startswith('##') for t in T))
