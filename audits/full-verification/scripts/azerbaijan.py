"""Azerbaijan guild links against TETRA-EU 1.0 pairwise table (species lists taken from the web's own node texts). usage: DIR [all] (all = eggs and young prey too; default leaves egg links out)"""
import csv,sys,os,re,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from matrix_lib import web
W=web('azerbaijan-tetrapod-mosaic');G={};cnt={}
for n in W['nodes']:
    m=re.search(r'pooling (\d+) species \((.*?)[;)]',n['description'])
    if m:
        s=[x.strip() for x in m.group(2).split(',')];cnt[n['id']]=(int(m.group(1)),len(s))
        for x in s: G[x]=n['id']
print('species',len(G),'count stated vs listed differ',{k:v for k,v in cnt.items() if v[0]!=v[1]})
ALL='all' in sys.argv;T=set();names=set();other=collections.Counter()
for r in csv.DictReader(open(sys.argv[1]+'/TetraEU_pairwise_interactions.csv',encoding='latin-1'),delimiter=';'):
    a,b=r['sourceTaxonName'].strip(),r['targetTaxonName'].strip();names|={a,b}
    if a!=b and (ALL or (r['targetLifestageName']!='eggs')): T.add((b,a))
print('species pairs in table',len(T),'names',len(names));print('web species not in table',sorted(x for x in G if x not in names))
P=collections.Counter((G[p],G[c]) for p,c in T if p in G and c in G)
E={(e['prey'],e['predator']) for e in W['edges']};base={'plant-foliage','seeds-grains','fruits-berries','invertebrates','fish-prey'}
Et={e for e in E if e[0] not in base};X={k for k in P if k[0]!=k[1]}
print('guild links in web',len(Et),'possible from table before the shared-cell rule',len(X))
print('in web, not in table',sorted(Et-X));print('in table, not in web',[(k,P[k]) for k in sorted(X-Et)])
print('species links cross-guild',sum(v for k,v in P.items() if k[0]!=k[1]),'within',sum(v for k,v in P.items() if k[0]==k[1]))
