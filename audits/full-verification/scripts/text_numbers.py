"""Check numbers stated in each web's text against its own data."""
import json,glob,re,collections
c=collections.Counter()
def out(k,w,*a): c[k]+=1; print(k,'|',w,'|',*a)
for f in sorted(glob.glob('data/webs/*/*.json')):
    W=json.load(open(f));w=W['meta']['id'];N={n['id']:n for n in W['nodes']};nm={n['displayName']:n['id'] for n in W['nodes']};E=W['edges']
    names=sorted(nm,key=len,reverse=True)
    inc=collections.defaultdict(dict);outg=collections.defaultdict(dict)
    for e in E: inc[e['predator']][e['prey']]=e.get('weight');outg[e['prey']][e['predator']]=e.get('weight')
    for n in W['nodes']:
        d=n['description']
        for m in re.finditer(r'[Tt]rophic level (?:is |of )?(\d(?:\.\d+)?)\b',d):
            v=float(m[1]);dec=len(m[1].split('.')[1]) if '.' in m[1] else 0
            if abs(v-n['trophicLevel'])>0.51*10**-dec+1e-9: out('TL',w,n['id'],'text',m[1],'data',n['trophicLevel'],'::',d[max(0,m.start()-60):m.end()+60])
        m=re.search(r'Eats: ([^.]*(?:\.[^. ][^.]*)*)\.',d)
        if m:
            t=m[1];found=set()
            for x in names:
                if x in t: found.add(nm[x]);t=t.replace(x,'',1)
            if found!=set(inc[n['id']]): out('EATS',w,n['id'],'text-only',found-set(inc[n['id']]),'data-only',set(inc[n['id']])-found)
        m=re.search(r'Diet by weight[^:]*: (.*?)(?:\. |\.$|$)',d)
        if m:
            t=m[1];got={}
            for x in names:
                q=re.search(re.escape(x)+r' (\d+(?:\.\d+)?)%',t)
                if q: got[nm[x]]=float(q[1])/100;t=t.replace(q[0],'',1)
            for p,wt in inc[n['id']].items():
                if p not in got: out('DIETLIST',w,n['id'],'missing in text',p,wt)
                elif wt is not None and abs(got[p]-wt)>6e-4: out('DIETVAL',w,n['id'],p,got[p],wt)
            for p in set(got)-set(inc[n['id']]): out('DIETLIST',w,n['id'],'text has, data lacks',p)
    L=W['meta']['licenseNote'];nq=sum('qualitative' in e for e in E);nw=len(E)-nq
    for m in re.finditer(r'(?<![\d.,-])(\d[\d,]*) (?:off-diagonal |retained |final |unique |directed |drawn |emitted |inter-node )*(weighted|qualitative)?\s*edges',L):
        v=int(m[1].replace(',',''));ok={None:{len(E),nq,nw},'weighted':{nw},'qualitative':{nq}}[m[2]]
        if v not in ok: out('EDGES',w,m[0],'data',len(E),nw,nq,'::',L[max(0,m.start()-90):m.end()+60])
    for m in re.finditer(r'(?:→|->|into|to|become|makes?) (\d+) nodes',L):
        if int(m[1])!=len(N): out('NODES',w,m[0],len(N),'::',L[max(0,m.start()-80):m.end()+50])
print(c)
