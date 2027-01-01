"""hwange-plankton-metaweb from figshare 16661213 tinw_a_1935612_sm3842.txt. usage: FILE"""
import sys,collections;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import web
L=[l.rstrip('\r\n').split('\t') for l in open(sys.argv[1],encoding='latin1').read().replace('\r\n','\n').split('\n') if l.strip()]
h=L[0];R=L[1:];cols=h[1:] if len(h)==len(R[0]) else h
print(len(cols),'cols',len(R),'rows',{len(r) for r in R},[a for a,b in zip(cols,[r[0] for r in R]) if a!=b][:8])
def m(x):
    k=x.lower().replace('"','').strip();g=k.split()[0]
    if k.startswith('pomdom') : return 'pomdom'
    for n,l in dict(microphyto='microphyto',cyanobacteria='anabaena chroococcus dactylococcopsis gleocystis gomphosphaeria merismopedia microcystis oscillatoria',diatoms='camphylodiscus cracticula cyclotella diatoma melosira pinnularia synedra cymbella',euglenoids='euglena phacus',bacteria='bacteria',protists='protists protist',nauplii='nauplii').items():
        if g in l.split(): return n
    for n,l in {'green-algae':'actinastrum ankistrodesmus arthrodesmus chlorella closterium coelastrum cosmarium desmidium eudorina hyalotheka micractinium micrasterias pediastrum scenedesmus spyrogira spirogyra staur tetra volvox','mixotrophic-flagellates':'ceratium dinobryon','keratella-rotifers':'keratella','brachionus-rotifers':'brachionus','small-rotifers':'cephalodella epactophanes filinia lecane polyarthra','predatory-rotifers':'trichotria trichocerca','sidid-waterfleas':'diaphanosoma sididae sidid','small-cladocerans':'bosmina ceriodaphnia chy scaph','daphnia':'daphnia','small-cyclopoid-copepods':'paracyclops tropocyclops thermocyclops','calanoid-copepods':'eudiaptomus','predatory-copepods':'cyclops megacyclops macrocyclops maetacyclops mesocyclops metaboeckella afrocyclops'}.items():
        if any(g.startswith(a) for a in l.split()): return n
S=collections.Counter();tot=0;un=set();selfs=[]
for r in R:
    for c,v in zip(cols,r[1:]):
        if v.strip() not in('','0'):
            tot+=1;p,q=m(r[0]),m(c)
            if not p or not q: un|={r[0] if not p else '',c if not q else ''};continue
            if r[0]==c: selfs.append(c)
            S[p,q]+=1
print('links',tot,'unmapped',un,'self',selfs);w=web('hwange-plankton-metaweb');W={(e['prey'],e['predator']) for e in w['edges']}
for n,T in (('row eaten by column',S),('column eaten by row',{(b,a):v for (a,b),v in S.items()})):
    K={k for k in T if k[0]!=k[1]};print(n,len(K),'web',len(W),'missing',{k:T[k] for k in K-W},'extra',W-K,'within',sum(v for k,v in T.items() if k[0]==k[1]))
c=collections.Counter(m(x) for x in dict.fromkeys(r[0] for r in R));print(c)
t={n['id']:1. for n in w['nodes']};D=collections.defaultdict(list)
for a,b in W: D[b].append(a)
for _ in range(900):
    for b,a in D.items(): t[b]=1+sum(t[x] for x in a)/len(a)
print('TL off',[(n['id'],n['trophicLevel'],round(t[n['id']],2)) for n in w['nodes'] if abs(n['trophicLevel']-t[n['id']])>.051])
