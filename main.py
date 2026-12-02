import json,os,re
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
E=d['events']; R=d['request']
Q=set(re.findall('[a-z0-9]+', (R.get('query') or '').lower()))
rs=set(R.get('scope') or [])
mb=(R.get('budget') or {}).get('maxBeliefs')
L=[]; M={}; pc=0
for e in E:
 a=e.get('attributes') or {}
 sc=a.get('scope') or []
 pc+=bool(a.get('pinned') and ('user:universal' in sc or not sc or set(sc)&rs))
 s=set(re.findall('[a-z0-9]{3,}', (a.get('canonical_name') or '').lower()))
 p=set()
 for al in a.get('aliases') or []:
  ws=re.findall('[a-z0-9]+', al.lower())
  if len(ws)>1: p.add(frozenset(ws))
  elif ws and len(ws[0])>1: s.add(ws[0])
 r=[e['id'], 0, s, p, a.get('participants') or [], a.get('superseded_by')]
 r[1]=not (e['owner']!=R['user'] or a.get('pinned') or a.get('type')=='open_question' or a.get('resolved_at') or r[5] or a.get('epistemic_status') in ('superseded', 'archived') or 'user:universal' in sc or (sc and rs and not set(sc)&rs))
 L+=[r]; M[r[0]]=r
for r in L*len(L):
 if t:=M.get(r[5]): t[2]|=r[2]; t[3]|=r[3]
out=[]
if mb==None or pc<mb:
 V={w[:i]+w[i+1:] for w in Q if len(w)>4 for i in range(len(w))}
 T=[(n, r) for r in L if r[1] if (n:=len(r[2]&Q)+2*sum(x<=Q for x in r[3])) or r[2]&V or any({w[:i]+w[i+1:] for i in range(len(w))}&Q for w in r[2] if len(w)>4) or any({w[:i]+w[i+1]+w[i]+w[i+2:] for i in range(len(w)-1)}&Q for w in r[2] if len(w)>3)]
 T.sort(key=lambda t:-t[0]); out=[r[0] for n, r in T]
 for n, r in T: out+=[x for x in r[4] if x in M and M[x][1] and x not in out]
 if not out and ('city' in Q or 'town' in Q):
  for e in E:
   c=(e.get('content') or '').lower()
   if e.get('role') !='fact' and ('moved' in c or 'relocated' in c): out=[e['id']]; break
open('/output/'+f[:-2]+'out', 'w').write(json.dumps(out[:10]))
