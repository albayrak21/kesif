import json,collections,re,urllib.parse,os
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.datavalidation import DataValidation
v=json.load(open('sinif.json'));A={r['id']:r for r in json.load(open('hepsi.json'))}
DD=json.load(open('dd.json')) if os.path.exists('dd.json') else {}
DUS='t98 t1599 t1208 t256 t239 t726 t779 t1523 t996 t2390 t1724 t597 t1847 t1821'.split()
for x in v:
    if x['i'] in DUS and x['sinif']=='kesin': x['sinif']='belirsiz'
    if x['sinif']=='kesin' and not x['t'] and x['i'] in DD: x['t']=DD[x['i']]
json.dump(v,open('sinif_son.json','w'),ensure_ascii=False)
TA={'muze':'Müze','dini':'Dini yapı','saray_kosk':'Saray, köşk, yalı','kale_sur':'Kale, sur, kule','anit':'Anıt ve heykel','carsi_han':'Çarşı, han, pasaj','su_yapisi':'Çeşme, sebil, sarnıç','hamam':'Hamam','turbe':'Türbe','arkeoloji':'Arkeolojik alan','tarihi_yapi':'Diğer tarihi yapı','park_meydan':'Park ve meydan'}
def tur(r):
    t=r['ozellikler'].get('tur') or [];t=t if isinstance(t,list) else [t];return ', '.join(TA.get(a,a) for a in t)
def har(a,b): return f'https://www.google.com/maps/search/?api=1&query={a},{b}'
def ara(r): return 'https://www.google.com/maps/search/?api=1&query='+urllib.parse.quote(f"{r['ad']} {r['ilce'] or ''} İstanbul")
def saat(s):
    if not s: return ''
    s=re.sub(r'[\ue000-\uf8ff]','',s);p=[a.strip() for a in s.split(' ; ')]
    return '; '.join(re.sub(r'^(Pazartesi|Salı|Çarşamba|Perşembe|Cumartesi|Cuma|Pazar)(\(.*?\))?',r'\1 ',a).strip() for a in p if 'Yılbaşı' not in a and 'farklı olabilir' not in a)
wb=Workbook();F='Arial'
def sayfa(ad,bas,sat,gen,karar=None,link=()):
    ws=wb.create_sheet(ad);ws.append(bas)
    for s in sat:ws.append(s)
    for c in ws[1]:c.font=Font(name=F,bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='333333');c.alignment=Alignment(vertical='center',wrap_text=True)
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.font=Font(name=F,size=10);c.alignment=Alignment(vertical='top',wrap_text=False)
            if bas[c.column-1] in link and c.value:c.hyperlink=c.value;c.value='Haritada aç';c.font=Font(name=F,size=10,color='0563C1',underline='single')
    for i,g in enumerate(gen):ws.column_dimensions[ws.cell(1,i+1).column_letter].width=g
    ws.freeze_panes='C2';ws.auto_filter.ref=ws.dimensions;ws.row_dimensions[1].height=30
    if karar and sat:
        k=bas.index('Karar')+1;L=ws.cell(1,k).column_letter
        dv=DataValidation(type='list',formula1='"'+','.join(karar)+'"',allow_blank=True);ws.add_data_validation(dv);dv.add(f'{L}2:{L}{len(sat)+1}')
        for r in range(2,len(sat)+2):ws.cell(r,k).fill=PatternFill('solid',fgColor='FFFF00')
    return ws
S=lambda *a:[x for x in v if x['sinif'] in a]
R=lambda x:A[x['id']]
kes=S('kesin')
kap=[[R(x)['ad'],tur(R(x)),R(x)['ilce'],{'K':'Kalıcı kapalı','G':'Geçici kapalı'}[x['c'][4]],x['c'][0],x['c'][6],har(*x['c'][1:3]),'',x['id']] for x in kes if x['c'][4]]
kap.sort(key=lambda s:(s[3]!='Kalıcı kapalı',s[1],s[0]))
bul=[[R(x)['ad'],tur(R(x)),R(x)['ilce'],'Evet' if x['adres_adli'] else '',har(R(x)['lat'],R(x)['lng']),ara(R(x)),'',x['id']] for x in S('hayir')];bul.sort(key=lambda s:(s[1],s[0]))
ad=lambda x:[R(x)['ad'],tur(R(x)),R(x)['ilce'],x['c'][0],x['c'][3] if x['c'][3]!='bina' else '',{'K':'Kalıcı kapalı','G':'Geçici kapalı'}.get(x['c'][4],''),x['c'][6],har(R(x)['lat'],R(x)['lng']),har(*x['c'][1:3]),'',x['id']]
uz=sorted(map(ad,S('uzak')),key=lambda s:s[6]);be=sorted(map(ad,S('belirsiz')),key=lambda s:(s[1],s[0]))
ay=[[R(x)['ad'],tur(R(x)),R(x)['ilce'],x['es_ad'],x['c'][0],har(R(x)['lat'],R(x)['lng']),'',x['id'],x['es']] for x in S('ayni_yer')]
ya=[]
for x in kes:
    r=R(x);T=x['t'] or ['']*9;z=saat(T[8])
    w=T[4] if T[4].startswith('https://') else ''
    ya.append([r['ad'],tur(r),r['ilce'],x['c'][0],{'K':'Kalıcı kapalı','G':'Geçici kapalı'}.get(x['c'][4],'Açık'),x['c'][6],T[2],T[3],r['telefon'] or '',w,z,har(*x['c'][1:3]),x['id']])
o=wb.active;o.title='Özet'
sayfa('Kapalı görünen',['Ad','Tür','İlçe','Google durumu','Google adı','Konum farkı (m)','Harita','Karar','Kayıt no'],kap,[42,26,16,16,42,12,14,18,18],['Kapalı yaz','Açık kalsın','Gizle'],('Harita',))
sayfa('Bulunamayan',['Ad','Tür','İlçe','Adı yalnız adres','Bizdeki konum','Google araması','Karar','Kayıt no'],bul,[52,30,16,12,14,14,18,18],['Kalsın','Gizle'],('Bizdeki konum','Google araması'))
b=['Ad','Tür','İlçe','Google adı','Google türü','Google durumu','Konum farkı (m)','Bizdeki konum','Google konumu','Karar','Kayıt no'];g=[42,26,16,42,20,14,12,14,14,20,18]
sayfa('Uzakta bulunan',b,uz,g,['Aynı yer taşı','Farklı yer','Gizle'],('Bizdeki konum','Google konumu'))
sayfa('Belirsiz',b,be,g,['Aynı yer','Farklı yer','Gizle'],('Bizdeki konum','Google konumu'))
sayfa('Aynı Google kaydı',['Ad','Tür','İlçe','Eşleşen diğer kaydımız','Google adı','Bizdeki konum','Karar','Kayıt no','Diğer kayıt no'],ay,[44,26,16,44,42,14,18,18,18],['Kalsın','Gizle'],('Bizdeki konum',))
sayfa('Yazılacak bilgiler',['Ad','Tür','İlçe','Google adı','Durum','Konum farkı (m)','Google adresi','Google telefonu','Bizdeki telefon','Web (https)','Çalışma saatleri','Harita','Kayıt no'],ya,[42,26,16,42,14,12,55,18,18,40,60,14,18],None,('Harita',))
T=[('Tarihi yerler: Google Haritalar kontrolü',''),('İstanbul, 1 Ocak 2027. Supabase\'e henüz bir şey yazılmadı.',''),('',''),('Sonuç','Yer'),
('Google\'da bulundu, yazmaya hazır',"=COUNTA('Yazılacak bilgiler'!A2:A3000)"),('Google\'da bulunamadı',"=COUNTA(Bulunamayan!A2:A3000)"),('Aynı adla ama uzakta bulundu',"=COUNTA('Uzakta bulunan'!A2:A3000)"),('Belirsiz',"=COUNTA(Belirsiz!A2:A3000)"),('Başka kaydımızla aynı Google kaydına düşüyor',"=COUNTA('Aynı Google kaydı'!A2:A3000)"),('Toplam taranan','=SUM(B5:B9)'),('',''),('Yazmaya hazır olanların içinde','Yer'),
('Kalıcı kapalı görünen',"=COUNTIF('Yazılacak bilgiler'!E2:E3000,\"Kalıcı kapalı\")"),('Geçici kapalı görünen',"=COUNTIF('Yazılacak bilgiler'!E2:E3000,\"Geçici kapalı\")"),('Konumu 50 metreden fazla kaymış',"=COUNTIF('Yazılacak bilgiler'!F2:F3000,\">50\")"),('',''),
('Nasıl doldurulur',''),('Sarı "Karar" sütunundan seçim yap. Boş bıraktığın yer haritada olduğu gibi kalır.',''),('Kapalı görünen sayfası farklı: boş bırakırsan yer haritada kalır ve "kapalı" yazılır (1 Ocak kararın).',''),('Örnek: Bulunamayan sayfasında bir satıra "Gizle" seçersen o yer haritadan kalkar, silinmez.',''),('Kayıt no sütununu değiştirme; kararlar onunla uygulanıyor.','')]
for t in T:o.append(list(t))
for row in o.iter_rows():
    for c in row:c.font=Font(name=F,size=10)
o['A1'].font=Font(name=F,size=14,bold=True)
for r in(4,12,17):
    for c in o[r]:c.font=Font(name=F,size=10,bold=True)
o['A10'].font=o['B10'].font=Font(name=F,size=10,bold=True)
for r in range(5,16):o.cell(r,2).number_format='#,##0'
o.column_dimensions['A'].width=62;o.column_dimensions['B'].width=12
wb.save('Tarihi yerler Google kontrolu.xlsx')
c=collections.Counter(x['sinif'] for x in v);print(c)
print('kap',collections.Counter(s[3] for s in kap),'tel yeni',sum(1 for s in ya if s[7] and not s[8]),'tel farkli',sum(1 for s in ya if s[7] and s[8] and re.sub(r'\D','',s[7])[-10:]!=re.sub(r'\D','',s[8])[-10:]),'web yeni',sum(1 for x in kes if x['t'] and x['t'][4].startswith('https://') and not R(x)['web']),'saat yeni',sum(1 for s,x in zip(ya,kes) if s[10] and not R(x)['ozellikler'].get('calisma_saatleri')),'50+',sum(1 for s in ya if s[5]>50),'ayrintisiz',sum(1 for x in kes if not x['t']))
print('bulunamayan tur',collections.Counter(s[1] for s in bul).most_common(12),'adres adli',sum(1 for s in bul if s[3]))
