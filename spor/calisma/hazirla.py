import json,glob,re,collections
TR=str.maketrans('ıİşŞğĞüÜöÖçÇâî','iissgguuooccai')
def oku(p):
    t=open(glob.glob(p)[0]).read(); t=json.loads(t)['result'] if t.lstrip().startswith('{') else t
    i=t.index('[{"j":') ; return json.JSONDecoder().raw_decode(t[i:])[0][0]['j']
def yaz(L,il,kls):
    k=[dict(zip('id ad lat lng ilce telefon web adres'.split(),r[:8])) for r in L]
    json.dump({'k':k,'r':{},'d':{}},open(f'/home/claude/{kls}/c.json','w'),ensure_ascii=False)
    gen=sorted({w for m in k for w in re.findall('[a-z0-9]+',m['ilce'].translate(TR).lower())}|set(re.findall('[a-z]+',il.translate(TR).lower())))
    json.dump({'il':il,'gen':gen,'ok':[],'k':[[m['id'],m['ad'],m['lat'],m['lng'],m['ilce'],m['telefon']] for m in k]},open(f'/home/claude/kesif/spor/{kls}-girdi.json','w'),ensure_ascii=False)
    print(il,len(k),collections.Counter(m['ilce'] for m in k).most_common(), collections.Counter(r[8] for r in L), gen)
P='/tmp/claude-tool-results/*/mcp-Supabase-execute_sql-'
yaz(oku(P+'wnksyaylxvdz*'),'Antalya','ant')
M=oku(P+'oykuftcvljib*')
yaz([r for r in M if r[9]=='Muğla'],'Muğla','mug'); yaz([r for r in M if r[9]=='Adana'],'Adana','ada')
