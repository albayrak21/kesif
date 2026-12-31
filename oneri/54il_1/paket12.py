import pickle,json,collections,re
from karar12 import *
O=pickle.load(open('o12.pkl','rb'));A={a[0]:a for a in pickle.load(open('a12.pkl','rb'))}
OK=set(map(int,"228 541 378 430 640 671 1001 1269 1354 1372 1607 1619 1621 1643 1655 1746 2046 2170 2265 2354 2379 2490 2499 2579 2588 2866 2869 2900 2903 2910 3022 3039 3234 3249 3272 3397 3429 3457 3876 3883 3928 3932 3939 3960 4088 4100 4103 4144 4251 4263 4295 4323 4415 4503 4594 4610 4673 4688 4695 4699 4812 4842 5037 5052 5070 5086 5089 5132 5149 5374 5385 5508 5529 5590 5918 5950 5973 5981 6011 6032 6061 6353 6512 6520 6573 6634 6640 6683 6801 6803 6842 6865 6877 6917 6940 6944 6959 7043 7079 7210 7213 7262 7268 7323 7324 7354 7358 7457 7677 7691 7736 7977 8074 8107 8109 8119 8142 8236 8244 8273 8284 8308 8329 8336 8375 8502 8518 8532 8555 8584 8731 8756 8767 8976 9041 9080 9106 9156 9176 9189 9339 9358 9363 9364 9386 9431 9459 9565 9569 9581 9589 9590 9592 9620 9663 9677 9732 9760 9896 9901 9904 10116 10139 10206 10207 10213 10237 10348 10368 10386 10409 10423 10437 10475 10601 10637 10643 10782 10821 10850 10971 11018 11195 11303 11376 11413 11494 11640 11651 11689 11711".split()))
prev={}
for t in('54il_5arti','54il_34','54il_2'):
    for y in json.load(open(f'dal/oneri/{t}/ekle.json')): prev[y['satir']]=y
tk=collections.defaultdict(collections.Counter)
for s,y in prev.items(): tk[E[s][5]][y['kategori']]+=1
def kat(r,c):
    t=r[5] or '';g=c['gk'] or '';F=f(t)
    if r[6]=='Yeme-içme' or gd.search(F):
        if re.search('meyhane',F+f(g)):return 'meyhane'
        if re.search(r'\bbar\b|bira|gece',F):return 'bar'
        if 'kahvalti' in F and 'kahvalti' in f(g+' '+r[3]):return 'kahvalti'
        if re.search('kafe|kahve|cay|pastane|tatli|baklava|dondurma|katmer|kunefe|waffle|firin|simit',F):return 'kafe'
        if 'yoresel urun' in F or 'pastirmaci' in F or 'dukkan' in F:return 'DUKKAN'
        return 'restoran'
    if tk.get(t):return tk[t].most_common(1)[0][0]
    if re.search('cami|kilise|turbe|manastir|kumbet',F):return 'ibadet' if 'cami' in F else 'tarihi'
    if re.search('muze|kutuphane|galeri',F):return 'kultur'
    if 'avm' in F:return 'avm'
    if re.search('park|gol|selale|yayla|mesire|kanyon|magara|dag|vadi|orman|tepe|manzara|seyir|baraj|kamp|plaj|dere|cay|kus|agac|jeosit|krater|koy',F):return 'park_doga'
    if re.search('hoyuk|kale|konak|han|kopru|cesme|hamam|tarihi|oren|antik|kule|burc|sur|anit|medrese|saray|yeralti|kaya|tabya|carsi',F):return 'tarihi'
    return 'BELIRSIZ:'+t
gd=re.compile('restoran|kafe|lokanta|kebap|sokak lezzeti')
Y=[]
for i,(j,r,c,fl) in A.items():
    s=int(i[1:])
    if (c['ad']==5 and not fl) or s in OK:
        t=c['t'] or ['']*9
        Y.append(dict(id=f'oneri2-{s}',satir=s,ad=r[3],google=c['g'],gk=c['gk'],tip=r[5],il=r[2],ilce=r[4],kategori=kat(r,c),liste=1,gecici_kapali=c['s']=='G',lat=c['lat'],lng=c['lng'],telefon=t[3] or None,adres=t[2] or None,web=t[4] or None,saat=t[8] or None))
print(len(Y),collections.Counter(y['kategori'] for y in Y).most_common(40))
print([(y['ad'],y['tip'],y['gk']) for y in Y if y['kategori']=='DUKKAN'or y['kategori'].startswith('BEL')])
# ayni google noktasi
g=collections.defaultdict(list)
for y in Y:g[(round(y['lat'],4),round(y['lng'],4))].append(y)
print('ayni nokta',[[ (y['satir'],y['ad'],y['il']) for y in v] for v in g.values() if len(v)>1])
P=set((round(y['lat'],4),round(y['lng'],4)) for y in prev.values());print('onceki turda',[(y['satir'],y['ad']) for y in Y if (round(y['lat'],4),round(y['lng'],4)) in P])
pickle.dump(Y,open('y12.pkl','wb'))
K=[]
for i,r,C in O:
    if r[8][0]=='5' or not C:continue
    c=C[0];K.append((int(i[1:]),r[3],r[6],r[9],r[10],r[12],r[8][0],c['g'],c['gk'],c['s'],c['ad'],c['il'],c['bad'],c['lat'],c['lng']))
pickle.dump(K,open('k12.pkl','wb'))
print(collections.Counter((k[9],k[10]>=4 and k[11]) for k in K))
for k in K:
    if k[9]=='K' and k[10]>=3 and k[11]: print(*k[:9],k[10],sep=' | ')
