"""Rebuild a web from a source diet matrix and compare with the shipped JSON.
compare(web, D, M, q=None, tl=None): D={pred group:{prey group:share}}, M={group:node}, q={group:weight} for consumption-weighted pooling."""
import json,glob,collections
ROOT=__file__.split('/audits/')[0]
def web(w): return json.load(open(glob.glob(f'{ROOT}/data/webs/*/{w}.json')[0]))
def pool(D,M,q=None,renorm=False,omit=()):
    mem=collections.defaultdict(list)
    for g,n in M.items():
        if D.get(g): mem[n].append(g)
    P=collections.defaultdict(float);self_={}
    for n,gs in mem.items():
        qt=sum(q[g] for g in gs) if q else len(gs)
        for g in gs:
            f=(q[g] if q else 1)/qt;s=sum(D[g].values()) if renorm else 1
            for p,v in D[g].items():
                if v and p in M: P[(M[p],n)]+=f*v/s
    return P
def compare(w,D,M,q=None,tol=6e-4,renorm=False,verbose=True,tl=None):
    W=web(w);N={n['id']:n for n in W['nodes']};E={(e['prey'],e['predator']):e.get('weight','qual') for e in W['edges']}
    bad=[g for g in M.values() if g not in N];nogroup=[n for n in N if n not in M.values()]
    um=[p for d in D.values() for p,v in d.items() if v and p not in M];uc=[c for c in D if c not in M]
    P=pool(D,M,q,renorm);selfs={k[0]:round(v,4) for k,v in P.items() if k[0]==k[1]};P={k:v for k,v in P.items() if k[0]!=k[1]}
    miss={k:round(v,5) for k,v in P.items() if k not in E};extra=[k for k in E if k not in P]
    diff=[(k,E[k],round(P[k],5)) for k in E if k in P and E[k]!='qual' and abs(E[k]-P[k])>tol]
    sums={n:round(sum(v for (a,b),v in E.items() if b==n and v!='qual'),4) for n in N}
    print(f"### {w}: nodes {len(N)} edges {len(E)} source-pooled {len(P)} | missing {len(miss)} extra {len(extra)} weightdiff {len(diff)} | badmap {bad} nodes-without-group {nogroup} unmapped-prey {sorted(set(um))} unmapped-pred {uc}")
    print('  self-feeding left out:',selfs);print('  web sums !=1:',{k:v for k,v in sums.items() if v and abs(v-1)>.0051})
    if verbose: print('  MISS',miss);print('  EXTRA',extra);print('  DIFF',diff)
    # trophic levels from drawn links, normalised, and from full matrix
    def rec(L):
        t={n:1.0 for n in N};inc=collections.defaultdict(dict)
        for (a,b),v in L.items(): inc[b][a]=v
        for _ in range(3000):
            for n in inc:
                s=sum(inc[n].values())
                if s: t[n]=1+sum(v*t[a] for a,v in inc[n].items())/s
        return t
    a=rec({k:(1 if v=='qual' else v) for k,v in E.items()});b=rec(pool(D,M,q,renorm))
    print('  TL node(web,drawn,with-self[,src]):',[(n,N[n]['trophicLevel'],round(a[n],2),round(b[n],2))+((tl[n],) if tl and n in tl else ()) for n in N if min(abs(N[n]['trophicLevel']-a[n]),abs(N[n]['trophicLevel']-b[n]))>.015 or (tl and n in tl and abs(tl[n]-N[n]['trophicLevel'])>.011)])
    return P
def num(s,lt=0.0):
    s=str(s).strip().replace(',','.').replace('−','-')
    if not s or s in '-–—': return 0.0
    if s[0]=='<': return lt
    try: return float(s)
    except ValueError: return None
