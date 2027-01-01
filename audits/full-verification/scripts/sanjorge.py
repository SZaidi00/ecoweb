"""sanjorge.py FILE -- rebuild san-jorge-gulf (mean of member diets)"""
import csv,sys,collections,json,re
r=[(x[0].strip(),x[1].strip(),float(x[2])) for x in list(csv.reader(open(sys.argv[1],encoding='latin-1'),delimiter='\t'))[1:] if len(x)>2]
C=collections.Counter()
for a,b,c in r: C[b]+=c
sp={x for a,b,_ in r for x in(a,b)}
print(len(r),len({(a,b) for a,b,_ in r}),len(sp),len(C),min(C.values()),max(C.values()))
w=json.load(open('data/webs/marine/san-jorge-gulf.json'));N={n['id']:n for n in w['nodes']}
norm=lambda s:re.sub(r'[^a-z ]','',s.lower().replace('.',' ')).strip()
T={g:norm(n['description']) for g,n in N.items()}
hand={'phytoplankton':'phytoplankton','zooplankton':'zooplankton','detritus':'detritus','POM':'detritus','biofilm':'detritus','Merluccius hubbsi':'hake','Eubalaena australis':'right-whale','Bivalve':'bivalves','Polychaeta':'polychaetes','Decapoda':'crabs','Cnidaria':'sessile-invertebrates','Macroalgae':'macroalgae','coralline red algae':'macroalgae','Diatomeas':'phytoplankton'}
M={}
for s in sp:
    if s in hand: M[s]=hand[s];continue
    k=norm(s);c=[g for g in T if k in T[g]] or [g for g in T if (k[:-3] in T[g] if k.endswith('spp') else False)]
    M[s]=c[0] if len(c)==1 else ('?',c)
bad={s:v for s,v in M.items() if isinstance(v,tuple)};print('unresolved',bad)
ov=dict(x.split('=') for x in sys.argv[2:])
for s in bad: M[s]=ov.get(s,'?')
mem=collections.defaultdict(list)
for s,g in M.items(): mem[g].append(s)
print({g:len(v) for g,v in mem.items()},[ (g,mem[g]) for g in mem if g=='?'])
D=collections.Counter();self=0
for a,b,c in r:
    k=len([m for m in mem[M[b]] if m in C])
    if M[a]!=M[b]: D[M[a],M[b]]+=c/k
    else: self+=1
E={(e['prey'],e['predator']):e['weight'] for e in w['edges']};print('within-pool',self,'pooled',len(D),'web',len(E))
print('missing',{k:round(v,5) for k,v in D.items() if k not in E},'extra',set(E)-set(D),'diff',{k:(E[k],round(D[k],5)) for k in E if abs(E[k]-D[k])>.00052})
t={g:1. for g in N}
for _ in range(500):
    for g in N:
        q=[(p,v) for (p,c),v in E.items() if c==g];s=sum(v for _,v in q)
        if s: t[g]=1+sum(t[p]*v for p,v in q)/s
print('TL',{g:(N[g]['trophicLevel'],round(t[g],3)) for g in N if abs(N[g]['trophicLevel']-t[g])>.0101})
for g in N:
    print(g,[(p,v) for (p,c),v in sorted(E.items(),key=lambda x:-x[1]) if c==g][:9])
