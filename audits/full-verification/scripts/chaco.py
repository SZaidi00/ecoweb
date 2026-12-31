"""chaco-serrano-fragmentation from raw_interaction_data.csv (Zenodo 8277940). usage: CSV"""
import csv,sys,re,collections;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import web
w=web('chaco-serrano-fragmentation');m={}
for n in w['nodes']:
    d=n['description'].split('Pooled source taxa')[1]
    for c in re.findall(r'\((\d+)\)',d): 
        assert c not in m,c; m[c]=n['id']
    k=int(re.search(r'\((\d+), Table',d)[1]); got=sum(v==n['id'] for v in m.values())
    if k!=got: print('size',n['id'],k,got)
R=list(csv.DictReader(open(sys.argv[1])));S=collections.defaultdict(list)
for r in R: S[r['site_id'],r['season'],r['position'],r['food_web_id']].append(r)
rich={k:len({r[x] for r in v for x in('resource_species_code','consumer_species_code')}) for k,v in S.items()}
print('webs',len(S),'richest',sorted(rich.items(),key=lambda x:-x[1])[:3],'min',min(rich.values()),'mean %.2f'%(sum(rich.values())/len(rich)))
q=S['1','late','interior','5'];print('rows',len(q),collections.Counter(r['interaction'] for r in q),'species',len({r[x] for r in q for x in('resource_species_code','consumer_species_code')}))
un=sorted({r[x] for r in q for x in('resource_species_code','consumer_species_code')}-set(m));print('codes not in nodes',un,'node codes not in transect',sorted(set(m)-{r[x] for r in q for x in('resource_species_code','consumer_species_code')}))
E=collections.Counter()
for r in q: E[m.get(r['resource_species_code']),m.get(r['consumer_species_code'])]+=int(r['interaction_intensity'])
W={(e['prey'],e['predator']) for e in w['edges']};print('source',len(E),'web',len(W),'missing',set(E)-W,'extra',W-set(E))
T=collections.Counter()
for (a,b),v in E.items(): T[a]+=v;T[b]+=v;print(a,'->',b,v)
print(T)
