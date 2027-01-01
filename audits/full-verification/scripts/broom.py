"""scotch-broom-silwood vs Memmott et al. 2000 Appendix 1 (OCR of the scanned pages, 11 zero-padded prey columns). usage: OCR.txt..."""
import sys,os,re,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from matrix_lib import web
def decode(g,t):
    # g holds 11 codes run together (zeros at the end); spaces that OCR kept must fall on a boundary
    cut=set();n=0
    for x in t: n+=len(x);cut.add(n)
    out=[]
    def go(i,k,seq,zero):
        if k==0:
            if i==len(g): out.append(seq)
            return
        if i<len(g) and g[i]=='0': go(i+1,k-1,seq,True);return
        if zero: return
        for L in (1,2,3):
            v=g[i:i+L]
            if len(v)==L and int(v)<=154 and not any(i<c<i+L for c in cut): go(i+L,k-1,seq+[int(v)],False)
    go(0,11,[],False);out=[o for o in out if len(set(o))==len(o)];asc=[o for o in out if o==sorted(o)]
    m=min(map(len,out),default=0);out=[o for o in out if len(o)==m];asc=[o for o in out if o==sorted(o)];pick=asc if len(asc)==1 else out  # fewest codes = most padding zeros; checked by eye on pp. 14-15
    if len(pick)!=1: print('  ambiguous',t,pick)
    return pick[0] if pick else []
R={}
for f in sys.argv[1:]:
    for l in open(f):
        l=l.replace('I1 12','11 12').replace('.94','_ 94').replace('_ ',' ').replace('sp.1','sp').replace('sp.2','sp')
        m=re.search(r'\b(\d{1,3}) ([A-Z][a-zA-Z].*?)(PLANT PLANT|FEEDER|FOLIVORE|MINER|OMNIVORE|PARASITOID|DISEASE|PREDATOR)\s*([EMRPG]{0,2}) ([\d ]+)$',l.strip())
        if not m: continue
        c=int(m[1]);t=m[5].split();p=decode(''.join(t),t)
        R[c]=(m[2].strip(),m[3],p)
print('taxa',len(R),'missing codes',set(range(1,155))-set(R),'links',sum(len(v[2]) for v in R.values()),collections.Counter(v[1] for v in R.values()))
print('prey codes out of range',{c:v for c,v in R.items() if any(p>154 for p in v[2])})
W=web('scotch-broom-silwood');G={}
for n in W['nodes']:
    d=n['description'];m=re.search(r'[Cc]odes? ([\d, ]+)',d)
    for x in m[1].split(','): 
        if x.strip(): G.setdefault(int(x),[]).append(n['id'])
print('codes placed',len(G),'twice',{k:v for k,v in G.items() if len(v)>1},'unplaced',set(range(1,155))-set(G));G={k:v[0] for k,v in G.items()}
P=collections.defaultdict(list)
for c,v in R.items():
    for p in v[2]: P[G.get(p),G.get(c)].append((p,c))
C={k:v for k,v in P.items() if k[0]!=k[1]};E={(e['prey'],e['predator']) for e in W['edges']}
print('within',sum(len(v) for k,v in P.items() if k[0]==k[1]),'across',sum(map(len,C.values())),'pooled',len(C),'web',len(E),'missing',{k:C[k] for k in C if k not in E},'extra',E-set(C))
