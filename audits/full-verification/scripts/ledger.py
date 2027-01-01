"""Check every ledger row in ECOSYSTEMS.md: paths exist, the research/verified file mentions the candidate, status words agree, implemented rows' web, node/edge counts."""
import re,json,glob,os,collections,sys
L=open('ECOSYSTEMS.md').read().split('\n')
R=[]
for i,l in enumerate(L,1):
    if i>208 and l.startswith('|'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        R.append((i,c))
W={}
for f in glob.glob('data/webs/*/*.json'):
    d=json.load(open(f));W[f]=d
files={}
def rd(p):
    if p not in files: files[p]=open(p).read() if os.path.exists(p) else None
    return files[p]
P=re.compile(r'((?:researched|verified|implemented|blocked|audits|docs)/[\w./\-]+?\.md)')
issues=collections.defaultdict(list);seen=collections.defaultdict(list);names=collections.Counter()
out={}
for i,c in R:
    k=c[0];names[k]+=1;iss=[]
    if len(c)!=6: iss.append(f'{len(c)} columns (stray |)')
    for col,x in zip(('researched','verified','implemented'),c[3:6]):
        for p in P.findall(x):
            t=rd(p)
            if t is None: iss.append(f'{col} path missing: {p}')
            else:
                base=re.sub(r' *\(.*?\)','',k)
                if base not in t and base.replace('-',' ') not in t.lower(): iss.append(f'{col} file does not name it: {p}')
    m=re.search(r'data/webs/([\w-]+)/([\w-]+)\.json',c[5]) if len(c)>5 else None
    st=c[5].lstrip('*').lower() if len(c)>5 else ''
    if st.startswith('implemented'):
        if not m: iss.append('implemented without web path')
        else:
            p=m[0];seen[p].append(k)
            if p not in W: iss.append('web missing '+p)
            else:
                w=W[p];n=len(w['nodes']);e=len(w['edges']);we=sum('weight' in x for x in w['edges']);iso=n-len({y for x in w['edges'] for y in(x['prey'],x['predator'])})
                t=c[5]
                q=re.search(r'\((?:[^()]*?)(\d+) nodes',t)
                if q and int(q[1])!=n: iss.append(f'nodes {q[1]} vs {n}')
                q=re.search(r'(\d+) weighted (?:edges|links)',t)
                if q and int(q[1])!=we: iss.append(f'weighted edges {q[1]} vs {we}')
                q=re.search(r'(\d+) (?:edges|links)\b',t)
                if q and int(q[1]) not in(e,we,e-we): iss.append(f'edges {q[1]} vs {e} ({we} weighted)')
                q=re.search(r'(\d+) qualitative (?:edges|links)',t)
                if q and int(q[1])!=e-we: iss.append(f'qualitative {q[1]} vs {e-we}')
                q=re.search(r'(\d+(?:\.\d+)?)% qualitative',t)
                if q and abs(float(q[1])-100*(e-we)/e)>.6: iss.append(f'{q[0]} vs {100*(e-we)/e:.1f}%')
                q=re.search(r'(\d+) isolated',t)
                if q and int(q[1])!=iso: iss.append(f'isolated {q[1]} vs {iso}')
                q=re.search(r'\b(empirical|composite) badge',t) or re.search(r'badge[: ]+(empirical|composite)',t)
                if q and q[1]!=w['meta']['provenance']: iss.append(f'badge {q[1]} vs {w["meta"]["provenance"]}')
                if c[4] in('—','-',''): iss.append('implemented but not verified')
    elif len(c)>4 and re.match(r'verified|\*\*verified',c[4]) and not st.startswith('blocked'): out.setdefault('verified-not-implemented',[]).append((i,k,c[2][:30],c[4][:100],c[5][:80]))
    out[i]=(k,iss)
    if iss: print(f'L{i}',k,'|',' ; '.join(iss))
print('rows',len(R));print('dup names',[k for k,v in names.items() if v>1])
print('webs without row',[p for p in W if p not in seen]);print('webs with 2 rows',{p:v for p,v in seen.items() if len(v)>1})
print('verified, not implemented/blocked:');[print('  ',*x,sep=' | ') for x in out.get('verified-not-implemented',[])]
json.dump({str(k):v for k,v in out.items() if isinstance(k,int)},open(sys.argv[1],'w')) if len(sys.argv)>1 else None
