"""Ledger row roopnarine-greater-antilles: complete Mangal download against the authors' prey lists (GloBI copy). usage: GLOBI_DIR MANGAL_DIR (n<ID>.json, i<ID>_<page>.json from count=1000 pages)"""
import csv,sys,json,re,collections,glob
G,M=sys.argv[1:3]
taxa={}
for r in csv.DictReader(open(G+'/857470.item.4.csv',encoding='latin-1')):
    t=re.sub(r'^(.+?)(?: \1)+$',r'\1',re.sub(r'\s+',' ',r['Taxa']).strip())
    if t: taxa.setdefault(t,set()).add(int(r['Guild Number']))
print('sharks in guild key',{t:g for t,g in taxa.items() if re.search('Carcharhin|Negaprion|Sphyrna t|Galeocerdo',t)})
for n,item,nm in((5029,1,'Cayman'),(5027,2,'Cuba'),(5028,3,'Jamaica')):
    N={x['id']:x['original_name'].strip() for x in json.load(open(f'{M}/n{n}.json'))}
    I={}
    for f in glob.glob(f'{M}/i{n}_*.json'):
        for x in json.load(open(f)): I[x['id']]=x
    gm={i:next(iter(taxa[t])) for i,t in N.items() if len(taxa.get(t,()))==1}
    P=collections.defaultdict(set)
    for x in I.values():
        a,b=x['node_from'],x['node_to']
        if a in gm and b in gm: P[gm[a]].add(gm[b])
    A={}
    for r in csv.DictReader(open(f'{G}/857470.item.{item}.csv',encoding='latin-1')):
        if r['Guild Number'].strip(): A[int(r['Guild Number'])]={int(z) for z in re.findall(r'\d+',r['Prey']) if len(z)<4}
    ok=set(gm.values());a={(c,p) for c,ps in A.items() for p in ps if c in ok and p in ok};m={(c,p) for c,ps in P.items() for p in ps}
    pairs=[(x['node_from'],x['node_to']) for x in I.values()]
    print(nm,'rows',len(I),'unique pairs',len(set(pairs)),'nodes mapped',len(gm),'| authors list',len(a),'mangal',len(m),'both',len(a&m),'only authors',len(a-m),'only mangal',len(m-a),'| guild100 authors',sorted(A.get(100,[])),'mangal',sorted(P.get(100,[])),'| sharks prey',{g:len(P.get(g,())) for g in(256,262,264,265)},'as prey',{g:sum(g in s for s in P.values()) for g in(256,262,264,265)})
    print('   only-authors by eater',collections.Counter(c for c,p in a-m).most_common(8),' eaters only in mangal',sorted({c for c,p in m}-set(A))[:20])
