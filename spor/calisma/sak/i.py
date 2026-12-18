# kisa yazim: "I idx,idx" -> otel ici
import sys
NOT={'I':'Otel/tesis içinde.','B':'Ad çıkmadı.','BA':'Adsız ya da çok genel kayıt, eşleşme yok.','BT':'Ad ve telefonla çıkmadı.','IS':'Site/konut içinde.'}
for l in sys.stdin:
    l=l.strip()
    if not l: continue
    if ' ' not in l or l.split(' ',1)[0] not in NOT: print(l);continue
    k,r=l.split(' ',1)
    if k in NOT:
        for i in r.replace(' ','').split(','): print(f"{i}|{k[0]}|not={NOT[k]}")
    else: print(l)
