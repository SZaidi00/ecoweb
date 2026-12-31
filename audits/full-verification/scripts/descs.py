"""Print node descriptions for reading: descs.py START COUNT. Drops templated sentences (seen >=3 times), eats-lists, level/biomass/aggregation statements, which are checked by script."""
import json,glob,re,collections,sys
I=json.load(open('data/webs/index.json'));I=I if isinstance(I,list) else I['webs'];ids=[x['id'] for x in I]
W={}
for f in glob.glob('data/webs/*/*.json'):
    w=json.load(open(f))
    if 'meta' in w: W[w['meta']['id']]=w
sk=lambda s: re.sub(r'\d[\d.,–-]*','#',s).strip().lower()
split=lambda t: re.split(r'(?<=[.;!?])\s+(?=[A-Z(0-9\'"])',t)
c=collections.Counter(sk(s) for w in W.values() for n in w['nodes'] for s in split(n['description']))
def keep(s):
    if c[sk(s)]>=3: return False
    if re.match(r'(Eats|Eaten by|Diet by weight|Source diet|Metrics are|Species node|Lives on:|Trophic level|TL |Reported biomass|Biomass|metrics|Functional group|Life-stage group|Aggregation|Pools |Pooled |Source group|Kept |Mapped|Q-weighted|Weights?)',s): return False
    return not re.search(r'metrics\.biomass|curator-computed|curator-assigned|recursion|ggregation statement|non-self|self-loop|within-pool|GATEWAy|EcoBase|Mangal|prey-averaged',s)
a,b=int(sys.argv[1]),int(sys.argv[2]);tot=0
for i in ids[a:a+b]:
    print('\n###',ids.index(i),i)
    for n in W[i]['nodes']:
        s=' '.join(x[:330] for x in split(n['description']) if keep(x));print(f"- {n['displayName']}: {s}")
