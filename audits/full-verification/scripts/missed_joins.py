"""Species pages that look like the same animal/group but are separate pages: (a) same Latin species on species-kind nodes, (b) names equal after plural/&/bracket/hyphen normalisation."""
import json,glob,re,collections
N={}
for f in glob.glob('data/webs/*/*.json'):
    W=json.load(open(f))
    for n in W['nodes']: N[W['meta']['id'],n['id']]=n
E={}
for f in sorted(glob.glob('data/species/entries/*.json')):
    e=json.load(open(f));E[e['slug']]=e
def latin(n):
    t=n['displayName']+' ; '+' ; '.join(n.get('alsoKnownAs') or [])
    L=set(re.findall(r'^([A-Z][a-z]{3,} [a-z]{4,})$',n['displayName']))|{a for a in (n.get('alsoKnownAs') or []) if re.fullmatch(r'[A-Z][a-z]{3,} [a-z]{4,}',a)}
    L|=set(re.findall(r'\(([A-Z][a-z]{3,} [a-z]{4,})[;,) ]',n['description'][:260]))
    L|={x.replace('_',' ') for x in re.findall(r'wiki/([A-Z][a-z]{3,}_[a-z]{4,})$',json.dumps(n.get('externalLinks') or {}).rstrip('"}'))}
    return L
by=collections.defaultdict(set)
for s,e in E.items():
    for o in e['occurrences']:
        n=N[o['web'],o['node']]
        if n['kind']=='species':
            for l in latin(n): by[l].add(s)
A=[(l,sorted(v)) for l,v in by.items() if len(v)>1]
print('(a) same Latin name on separate pages',len(A))
for l,v in sorted(A): print('  ',l,'|',' ; '.join(f"{E[s]['name']} ({', '.join(sorted({o['web'] for o in E[s]['occurrences']}))[:70]})" for s in v))
def norm(s):
    s=re.sub(r'\([^)]*\)','',s.lower()).replace('&',' and ').replace('-','').replace('’',"'");w=re.findall(r"[a-z']+",s)
    o=[]
    for x in w:
        if x=='and': continue
        x={'fishes':'fish','larvae':'larva','shrimps':'shrimp','algae':'alga','plants':'plant'}.get(x,x)
        if x.endswith('ies') and len(x)>4:x=x[:-3]+'y'
        elif re.search(r'(ss|sh|ch|x)es$',x):x=x[:-2]
        elif x.endswith('s') and not x.endswith(('ss','us','is')):x=x[:-1]
        o.append(x)
    return ' '.join(o)
g=collections.defaultdict(list)
for s,e in E.items(): g[norm(e['name'])].append(s)
B=[v for v in g.values() if len(v)>1]
print('(b) same name after normalising',len(B))
for v in sorted(B): print('  ',' | '.join(f"{E[s]['name']} [{E[s]['kind'][:4]}] x{len(E[s]['occurrences'])}" for s in v))
