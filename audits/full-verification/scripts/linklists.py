"""Rebuild webs whose source is a link list. python3 linklists.py gredos SUPDIR"""
import json,glob,re,sys,collections
def web(w): return json.load(open(glob.glob(f'data/webs/*/{w}.json')[0]))
def tl_equal(nodes,links):
    prey=collections.defaultdict(set)
    for a,b in links: prey[b].add(a)
    T={n:1.0 for n in nodes}
    for _ in range(3000):
        for n in nodes:
            if prey[n]: T[n]=1+sum(T[a] for a in prey[n])/len(prey[n])
    return T
def check(w,links,m):
    W=web(w);ids={n['id'] for n in W['nodes']}
    un={x for l in links for x in l if x not in m};bad={v for v in m.values() if v not in ids}
    got={(e['prey'],e['predator']) for e in W['edges']};self_=[l for l in links if l[0]==l[1]]
    inner=[l for l in links if l[0]!=l[1] and m.get(l[0])==m.get(l[1])]
    want={(m[a],m[b]) for a,b in links if a in m and b in m and m[a]!=m[b]}
    print(f'### {w}: source {len(links)} links {len(set(links))} unique; web {len(got)}; rebuilt {len(want)}; self {len(self_)} within-node {len(inner)}; unmapped {un} badnode {bad}')
    print('  missing',sorted(want-got),'\n  extra',sorted(got-want))
    T=tl_equal(ids,got);print('  TL off',[(n['id'],n['trophicLevel'],round(T[n['id']],2)) for n in W['nodes'] if abs(T[n['id']]-n['trophicLevel'])>.011])
def gredos(d):
    L=[tuple(map(int,l.split())) for l in open(d+'/gredos-alpine-lakes/s003') if re.match(r'\d',l)]
    m={1:'coarse-plant-debris',13:'fine-detritus',33:'periphyton',94:'brown-trout',96:'fire-salamander',11:'spiny-toad',12:'iberian-frog',49:'open-water-daphniids',50:'open-water-daphniids',2:'bottom-water-fleas',3:'bottom-water-fleas',51:'tropocyclops-prasinus',22:'alderfly',92:'diving-beetles',93:'diving-beetles',18:'water-boatmen',19:'water-boatmen',91:'water-boatmen',23:'plectrocnemia-caddisfly',90:'hydras',95:'leech',7:'hunting-midge-larvae',27:'hunting-midge-larvae',32:'hunting-midge-larvae',14:'freshwater-worms',15:'freshwater-worms',17:'summer-mayfly',20:'grazing-beetles',21:'grazing-beetles',34:'grazing-beetles',4:'shredding-insects',5:'shredding-insects',6:'shredding-insects',16:'pea-clam'}
    for i in (8,9,10,24,25,26,28,29,30,31): m[i]='midge-larvae'
    for i in range(35,48): m[i]='water-plants-and-mosses'
    for i in [48]+list(range(52,90)): m[i]='phytoplankton'
    print(len(m));check('gredos-alpine-lakes',L,m)
    P=collections.defaultdict(set)
    for a,b in L: P[b].add(a)
    print('trout',len(P[94]),'salamander',len(P[96]),'detritus eaters',len({b for a,b in L if a==13}),'periphyton',len({b for a,b in L if a==33}),'toad pred',{b for a,b in L if a==11},'frog',{b for a,b in L if a==12},'clam',{b for a,b in L if a==16})
def expand(spec):
    m={}
    for nid,ids in spec.items():
        for p in ids.split():
            a,b=(p.split('-')+[p])[:2] if '-' in p else (p,p)
            for i in range(int(a),int(b)+1): assert i not in m;m[i]=nid
    return m
BURGESS={'drifting-microbes':'1 2','detritus':'3 4','algae':'5-24','zooplankton':'25','sponges':'26-58','coral-like-animals':'59-63','fasciculus':'64','haplophrentis':'65','scenella':'66','bristle-worms':'67 68 70 71','wiwaxia':'72','lamp-shells':'73-78','lobopods':'79 80','marella':'97','pikaia':'155','other-filter-feeders':'147-153 158 159 162 166','plankton-eating-arthropods':'83 92 104 130 132 133','detritus-eating-arthropods':'85 90 91 98 118-123','priapulid-worms':'142-146','hunting-trilobites':'100 126-129 131','hunting-arthropods':'86 87 89 96 101-103 111-117','opabinia-and-nectocaris':'141 160','hurdia':'138-140','sidneyia-and-sanctacaris':'105 107','anomalocaris-and-laggania':'135 136'}
CHENG={'drifting-microbes':'1 2','detritus':'3 4','zooplankton':'9','sponges':'10-21','anemone-like-animals':'22 23','comb-jellies':'24 25','hyoliths':'26-29','lamp-shells':'31-36','hallucigenia-and-other-lobopods':'38-41','paucipodia':'42','eldonia':'114','canadaspis-and-waptia':'45 46 91','detritus-eating-arthropods':'49 83 85 94','vetulicola-and-yunnanozoon':'124 129 138','slow-hunting-arthropods':'47 57 63 67 79 81','naraoia-and-other-hunters':'61 69 70 72 75','fortiforceps-and-haikoucaris':'56 95 103','kunmingella':'65','sidneyia-sinica':'82','hunting-trilobites':'96-98','amplectobelua-and-anomalocaris':'99 100','cucumericrus-and-parapeytoia':'102 104','mud-eating-worms':'105 108 110-112','paraselkirkia':'109','other-filter-feeders':'115 116 126 127 131-134 136'}
def cambrian(campydir):
    """campydir holds camb.py/htab.py helpers that read the .doc tables converted to HTML"""
    sys.path.insert(0,campydir);import camb
    for n,w,spec in ((7,'burgess-shale-web',BURGESS),(6,'chengjiang-shale-web',CHENG)):
        L,N,C,G=camb.load(n);m=expand(spec);print(len(m),'taxa mapped',dict(C));check(w,L,m)
        if n==6:
            T=tl_species(n,campydir,L,m)
def tl_species(n,d,L,m):
    """TLs on Table S8's own trophic species"""
    import htab
    T=htab.tables(d+'/conv/burgess-shale-web/st008.html')[0];g=None;ts={}
    for r in T[1:]:
        r=r+['']*4
        if r[0]: g=r[0]
        ts[int(r[2])]=g
    print('trophic species',len(set(ts.values())),'taxa',len(ts),'mapped but absent',set(m)-set(ts),'138 with',[i for i in ts if ts[i]==ts.get(138)])
    for fix in (0,1):
        if fix: ts[138]=ts[124]
        l={(ts[a],ts[b]) for a,b in L if ts[a]!=ts[b]};pr=collections.defaultdict(set)
        for a,b in l: pr[b].add(a)
        import statistics
        X={g:1.0 for g in set(ts.values())}
        for _ in range(5000):
            for g in X:
                if pr[g]: X[g]=1+sum(X[a] for a in pr[g])/len(pr[g])
        A=collections.defaultdict(list)
        for i,nid in m.items(): A[nid].append(X[ts[i]])
        W=web('chengjiang-shale-web');print('fix',fix,[(q['id'],q['trophicLevel'],round(statistics.mean(A[q['id']]),2)) for q in W['nodes'] if abs(statistics.mean(A[q['id']])-q['trophicLevel'])>.011])
def minneriya(txt):
    t=open(txt).read();t=t[t.index('Table 3. Number'):t.index('Table 4. Number')]
    G={'Amblypharyn-':'c','Chela':'c','Danio':'c','Esomus':'c','Garra':'c','Puntius':'c','P. ':'c','Rasbora':'c','Anabas':'climbing-perch','Mystus':'mystus-catfishes','M. ':'mystus-catfishes','Trichogaster':'snakeskin-gourami','Etroplus':'etroplus-chromides','E. ':'etroplus-chromides','Oreochromis':'tilapias','O. ':'tilapias','Tilapia':'tilapias','Ophicephalus':'striped-snakehead','Lepido':'common-spiny-loach','Mastacembelus':'zig-zag-eel','Glossogobius':'tank-goby','Heteropneustes':'stinging-catfish','Hyporhamphus':'halfbeak','Ompok':'butter-catfish'}
    C='phytoplankton water-and-land-plants detritus molluscs worms-and-shrimps small-zooplankton water-fleas copepods ostracods-and-chydorids adult-insects insect-larvae fish-food'.split();T=[0,0,0,1,1,1.5,1.5,1.5,1.5,1.5,1.5,2]
    D=collections.defaultdict(list);N=collections.Counter();k=0;off=[]
    for l in t.split('\n'):
        r=re.match(r'\s*(\S.*?)\s{2,}(\d+)\s+(\d+-\s?\d+)\s+([\d.]+)\s+([\d.]+)\s+(.*)$',l)
        if not r: continue
        v=r[6].split();assert len(v)==13,l
        g=[G[x] for x in G if r[1].startswith(x)][0];g='carps-and-barbs' if g=='c' else g
        x=[int(a) for a in v[:12]];D[g].append(x);N[g]+=int(r[2]);k+=1
        ti=1+sum(a*b for a,b in zip(x,T))/100
        if sum(x)!=100: print('sum',r[1],sum(x))
        if abs(ti-float(v[12]))>.03: off.append((r[1],v[12],round(ti,2)))
    print(k,'species',dict(N));print('Ti misfit',len(off),off)
    W=web('minneriya-reservoir-fish-web');got={(e['prey'],e['predator']):e['weight'] for e in W['edges']};want={}
    for g,L in D.items():
        for i,c in enumerate(C):
            m=sum(x[i] for x in L)/len(L)/100
            if m: want[c,g]=m
        ti=2+sum(a*b for a,b in zip([sum(x[i] for x in L)/len(L)/100 for i in range(12)],T))
        n=[n for n in W['nodes'] if n['id']==g][0]
        if abs(ti-n['trophicLevel'])>.011: print('TL',g,ti,n['trophicLevel'])
    print(len(got),len(want),'missing',set(want)-set(got),'extra',set(got)-set(want),'diff',[(k,want[k],got[k]) for k in want if k in got and abs(want[k]-got[k])>6e-5])
if __name__=='__main__': globals()[sys.argv[1]](*sys.argv[2:])
