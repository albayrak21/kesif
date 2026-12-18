import json,sys,re
t=open(sys.argv[1]).read()
t=json.loads(t); t=t[0]['text'] if isinstance(t,list) else t
i=t.index('{`il`'); s=t[i:]
for k in range(4):
    try:
        o,_=json.JSONDecoder().raw_decode(s.replace('"','\\"').replace('`','"')); break
    except Exception as e:
        s=s.encode().decode('unicode_escape').encode('latin1').decode('utf8') if k==0 else s.replace('\\\\','\\')
d=json.load(open('c.json'))
for a,C in o['r'].items(): d['r'][a]=[dict(zip('f ad lat lng tel k s b d t p'.split(),c)) for c in C]
d['d'].update(o['d']); json.dump(d,open('c.json','w'),ensure_ascii=False)
print(len(o['r']),[i for i,m in enumerate(d['k']) if m['id'] not in d['r']])
