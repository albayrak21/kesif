import json,sys
sys.path.insert(0,'/home/claude'); 
exec(open('/home/claude/hazirla.py').read().split("P='/tmp")[0])
t=json.load(open(sys.argv[1]))['result']; i=t.index('[{"j":'); M=json.JSONDecoder().raw_decode(t[i:])[0][0]['j']
for il,k in (('Manisa','man'),('Kayseri','kay'),('Sakarya','sak')): yaz([r for r in M if r[9]==il],il,k)
