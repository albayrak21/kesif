import pickle,re,sys
from karar12 import *
O=pickle.load(open('o12.pkl','rb'))
YI=re.compile('restoran|lokanta|kafe|kahve|kebap|döner|pide|lahmacun|tatlı|pasta|börek|köfte|sokak lezz|meyhane|bar|kahvaltı|balık|çorba|et |ızgara|dondurma|fırın|çay|burger|pizza|mantı|ciğer|tantuni|kokoreç|esnaf|kasap|bira|pub|nargile|yöresel ürün|şarküteri|gece|gastro|fine|steak|mutfak',re.I)
def gida(s):return bool(YI.search(s or ''))
A=[];
for i,r,C in O:
    if r[8][0]!='5' or not C: continue
    c=C[0]
    if c['ad']<3 or not c['il'] or c['bad'] or c['s']=='K': continue
    adr=(c['t'] or ['']*3)[2];ic=r[4] if r[4] not in(None,'belirsiz','Merkez') else None
    ic=re.sub(r'\s*\[.*','',ic) if ic else None
    fl=[]
    if ic and adr and f(ic) not in f(adr): fl.append('ilce')
    if r[6]=='Yeme-içme' and not gida(c['gk']) and c['gk'] and 'yeme' not in f(c['gk']): fl.append('tur')
    if r[6]!='Yeme-içme' and gida(c['gk']) and not gida(r[5]): fl.append('tur')
    if not c['t']: fl.append('ayrinti yok')
    if len(tok(r[3]))==1: fl.append('tek')
    A.append((i,r,c,fl))
pickle.dump(A,open('a12.pkl','wb'))
if __name__=='__main__':
    print(len(A),sum(1 for a in A if a[2]['ad']==5 and not a[3]))
    for i,r,c,fl in A:
        if c['ad']<5 or fl: print(i[1:],r[3][:42],'|',r[2],r[4],'|',r[5],'>',c['g'][:42],'|',c['gk'][:22],'|',f((c['t'] or ['']*3)[2]).split(' ',99)[-3:] if c['t'] else '-',c['ad'],','.join(fl))
