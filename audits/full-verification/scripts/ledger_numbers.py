"""For each non-blocked ledger row: does each number/DOI in the row occur in a file the row links to? prints rows with misses"""
import re,json,os
L=open('ECOSYSTEMS.md').read().split('\n');S=json.load(open('audits/full-verification/status.json'))['ledger']
norm=lambda t:re.sub(r'(?<=\d)[, \u202f](?=\d{3}\b)','',t).replace('–','-').replace('−','-').replace('\\','')
C={};out={};tot=0
for k,v in S.items():
    if not v[1].startswith('Paths and DOIs'): continue
    n=int(re.match(r'L(\d+)',k)[1]);row=L[n-1];P=set(re.findall(r'[\w./-]+\.md',row));T=''
    for p in P:
        if os.path.exists(p):
            C.setdefault(p,norm(open(p).read()));T+=C[p]
    r=norm(re.sub(r'[\w./-]+\.md','',row));x=set(re.findall(r'(?<![\w.])\d[\d.]*\d|\b\d{2,}\b',r))
    ids=row.split('|')[1].strip().strip('`'); miss=[a for a in x if a.strip('.') not in T];tot+=len(x)
    out[n]=dict(id=ids,inT=ids in T,miss=miss,n=len(x),files=len(P))
bad={n:o for n,o in out.items() if o['miss']};print(len(out),'rows',tot,'numbers',sum(len(o['miss']) for o in bad.values()),'missing in',len(bad),'rows; no file',sum(o['files']==0 for o in out.values()))
json.dump(out,open('/tmp/ln.json','w'))
for n,o in bad.items(): print(n,o['id'],o['miss'])
