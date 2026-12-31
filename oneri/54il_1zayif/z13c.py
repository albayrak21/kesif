import json,glob,math,pickle,collections,re
from karar12 import *
def oku(s):
    t=json.load(open(glob.glob(f'/tmp/claude-tool-results/*/*{s}.txt')[0]))['result'];return json.JSONDecoder().raw_decode(t[t.index('\n[{')+1:])[0][0]
B={**oku('f737a8e2')['r'],**oku('f24e102b')['r']};W={w[0]:w for w in oku('95baf222')['w']}
J=json.load(open('dal/oneri/54il_1zayif/aday.json'));O,_=pickle.load(open('oa13.pkl','rb'));mes=lambda a,b,c,d:round(111320*math.hypot(a-c,(b-d)*math.cos(math.radians(a))))
YE={'restoran','kafe','bar','meyhane','kahvalti','magaza'};KOTU={'ulasim','konaklama','egitim','otopark','market','arac','hizmet','kamu','saglik','diger','magaza'}
var=[];yeni=[];sor=[]
for y in J['aday']:
    if y['kategori'].startswith('BEL'):y['kategori']='bar' if 'Teras Bar' in y['ad'] else 'restoran'
    food=y['kategori'] in YE;w=W.get(y['satir']);L=[tuple(x) for x in B.get(str(y['satir']),[])]
    if w and w[7]=='acik' and w[1] not in{l[0] for l in L}:L.append((w[1],w[2],w[3],mes(w[4],w[5],y['lat'],y['lng']),w[6]))
    best=None
    for id_,ad,k,d,t in sorted(L,key=lambda l:l[3]):
        s=max(adp([0,0,y['il'],y['ad'],y['ilce']],ad),adp([0,0,y['il'],y['google'],y['ilce']],ad))
        a,b=set(tok(y['ad']))|set(tok(y['google'])),set(tok(ad));ort=(a&b)-set(tok(y['il']))-set(tok(y['ilce']))-GEN
        tel=bool(t and y['telefon'] and re.sub(r'\D','',t)[-10:]==re.sub(r'\D','',y['telefon'])[-10:])
        ay=(tel and d<500) or (s>=4 and d<=(700 if food else 1500)) or (s>=3 and d<=250) or (ort and d<=60)
        sp=(ort and d<=(1000 if food else 3000)) or (s>=4 and d<=(3000 if food else 8000))
        if ay:best=('var',id_,ad,k,d,t);break
        if sp and not best:best=('sor',id_,ad,k,d,t)
    y['bizde']=best and best[1:]
    (var if best and best[0]=='var' else sor if best else yeni).append(y)
pickle.dump((var,sor,yeni),open('s13.pkl','wb'))
if __name__=='__main__':
    print(len(var),len(sor),len(yeni))
    for n,L in(('VAR',var),('SOR',sor)):
        print('==',n)
        for y in L:b=y['bizde'];print(y['satir'],y['ad'][:34],'|',y['kategori'],'|',b[1][:34],'|',b[2],b[3])
    print('== YENI')
    for y in yeni:print(y['satir'],y['ad'][:34],'|',y['kategori'],y['il'][:6],'| uzak:',(W[y['satir']][2][:26],mes(W[y['satir']][4],W[y['satir']][5],y['lat'],y['lng'])) if y['satir'] in W else '-')
    print('== KAPALI')
    for k in J['kapali']:
        i,r,C=[o for o in O if o[0]==f"y{k['satir']}"][0];w=W.get(k['satir']);c=C[0];print(k['satir'],r[3][:30],'>',c['g'][:30],'|',c['ad'],r[6],'| biz',w and (w[2],w[3],w[7],mes(w[4],w[5],c['lat'],c['lng'])))
