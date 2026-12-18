import json,glob,os
d=json.load(open('c.json'));ids={m['id'] for m in d['k']}
for f in sorted(glob.glob('/tmp/claude-tool-results/*/*'),key=os.path.getmtime)[-8:]:
    t=open(f,errors='ignore').read()
    if '"{`il`' not in t: continue
    t=json.loads(t); t=t[0]['text'] if isinstance(t,list) else t
    i=t.index('"{`il`'); o,_=json.JSONDecoder().raw_decode(t[i:]); o=json.loads(o.replace('"','\\"').replace('`','"'))
    if not set(o['r'])<=ids: continue
    for a,C in o['r'].items(): d['r'][a]=[dict(zip('f ad lat lng tel k s b d t p'.split(),c)) for c in C]
    d['d'].update(o['d']); print(f[-30:],len(o['r']),len(o['d']))
json.dump(d,open('c.json','w'),ensure_ascii=False); n=[i for i,m in enumerate(d['k']) if m['id'] not in d['r']];print(len(d['r']),n[:3])
