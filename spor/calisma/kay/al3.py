import json,sys
t=json.load(open(sys.argv[1])); t=t[0]['text'] if isinstance(t,list) else t
s=json.JSONDecoder().raw_decode(t)[0] if t.startswith('"') else t
s=s.rstrip('#').rstrip('"')
i=s.index('{`il`'); s=s[i:]
o,_=json.JSONDecoder().raw_decode(s.replace('"','\\"').replace('`','"'))
d=json.load(open('c.json'))
for a,C in o['r'].items(): d['r'][a]=[dict(zip('f ad lat lng tel k s b d t p'.split(),c)) for c in C]
d['d'].update(o['d']); json.dump(d,open('c.json','w'),ensure_ascii=False)
print(len(o['r']),[i for i,m in enumerate(d['k']) if m['id'] not in d['r']][:3])
