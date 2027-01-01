import json,collections,sinifla as S
out=S.main();o=json.load(open('sonuc.json'))
KB='t51 t71 t85 t225 t330 t404 t413 t433 t463 t451 t565 t619 t687 t786 t794 t839 t882 t896 t934 t1063 t1159 t1194 t1254 t1270 t1282 t1283 t1312 t1328 t1331 t1340 t1347 t1354 t1357 t1365 t1387 t1396 t1402 t1403 t1413 t1445 t1475 t1511 t1575 t1649 t1657 t1658 t1966 t2079 t2180 t2188 t2272 t2276 t1957 t407 t435 t179 t1784'.split()
KH='t55:0 t90:0 t114:0 t118:0 t132:0 t154:0 t180:0 t253:0 t281:1 t373:1 t388:0 t399:0 t426:1 t496:0 t606:0 t689:0 t860:0 t872:0 t879:0 t1000:0 t1084:0 t1137:0 t1141:0 t1189:0 t1191:0 t1216:0 t1230:0 t1259:0 t1278:0 t1279:0 t1287:0 t1304:0 t1308:0 t1309:0 t1311:0 t1313:0 t1314:0 t1315:0 t1325:0 t1335:0 t1342:1 t1352:0 t1356:0 t1358:0 t1359:0 t1362:1 t1363:0 t1378:1 t1427:0 t1438:0 t1471:0 t1486:0 t1488:0 t1490:0 t1497:0 t1534:0 t1572:1 t1776:0 t1876:0 t1891:1 t1907:0 t1922:0 t1959:0 t1984:0 t2191:0 t2221:0 t2228:0 t2262:0 t2371:0 t2382:0'.split()
for i in KB: 
    assert out[i]['c'],i
    out[i]['sinif']='kesin';out[i]['elle']=1
for z in KH:
    i,n=z.split(':');n=int(n);v=out[i];v.update(sinif='kesin',elle=1,n=n,c=o[i]['c'][n],t=o[i]['t'] if n==0 else None)
y=collections.defaultdict(list)
for v in out.values():
    if v['sinif'] in('kesin','ayni_yer'): v['sinif']='kesin';v.pop('es',0);v.pop('es_ad',0);y[(round(v['c'][1],6),round(v['c'][2],6),v['c'][0])].append(v)
for k,L in y.items():
    if len(L)>1:
        L.sort(key=lambda v:(S.nrm(v['ad'])!=S.nrm(k[2]),not(S.parca(v['ad'])[1]&S.parca(k[2])[1]),v['c'][6]))
        for v in L[1:]:v['sinif']='ayni_yer';v['es']=L[0]['id'];v['es_ad']=L[0]['ad']
json.dump(list(out.values()),open('sinif.json','w'),ensure_ascii=False)
if __name__=='__main__':
    print(collections.Counter(v['sinif'] for v in out.values()))
    D=[v for v in out.values() if v['sinif']=='kesin' and not v['t']]
    print(len(D));print(json.dumps([[v['i'],v['n']] for v in D if v['n'] is not None and not o[v['i']].get('bina') and v['i'] not in json.load(open('ek.json'))]).replace(' ',''))
