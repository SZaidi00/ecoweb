"""Webs said to be one-to-one with a GATEWAy food web. usage: gateway_1to1.py GW.pkl"""
import sys,pickle,re
sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import web
import networkx as nx
N,F,E=pickle.load(open(sys.argv[1],'rb'))
T={'madeira-tidepool-webs':'PC1P1','plymouth-rockpool-webs':'MBP2','portuguese-tide-pools':'L3P2','sao-paulo-tide-pool-pgubp3':'PGUBP3','st-lawrence-tide-pool-pp2i3':'PP2I3','herschel-island-tundra':'Herschel','nenets-tundra':'Nenetsky','yamal-tundra-web':'Yamal'}
tok=lambda s:set(x for x in re.findall(r'[a-zà-ÿ]{4,}',s.lower()))
for w,fw in T.items():
    W=web(w);G=nx.DiGraph();G.add_nodes_from(F[fw]);self_=[N[a][1] for a,b in E[fw] if a==b]
    G.add_edges_from((b,a) for a,b in E[fw] if a!=b)      # source=consumer -> prey,predator
    H=nx.DiGraph();H.add_nodes_from(n['id'] for n in W['nodes']);H.add_edges_from((e['prey'],e['predator']) for e in W['edges'])
    txt={n['id']:' '.join([n['id'],n['displayName']]+(n.get('alsoKnownAs') or [])+[n.get('scientificName') or '',n['description']]) for n in W['nodes']}
    gm=nx.algorithms.isomorphism.DiGraphMatcher(G,H);best=None
    if gm.is_isomorphic():
        for i,m in enumerate(gm.isomorphisms_iter()):
            sc=sum(bool(tok(N[a][1])&tok(txt[b])) for a,b in m.items())
            if best is None or sc>best[0]: best=(sc,m)
            if i>20000: break
    print(f'## {w} {fw} source {G.number_of_nodes()}/{G.number_of_edges()} self {self_} web {H.number_of_nodes()}/{H.number_of_edges()} isomorphic {best is not None} name-matches {best and best[0]}')
    if best:
        D={n['id']:n for n in W['nodes']}
        for a,b in best[1].items():
            hit=bool(tok(N[a][1])&tok(txt[b]));print('   ','ok ' if hit else 'CHECK',N[a][1],'|',N[a][3],N[a][4],'|',N[a][6],'->',b,'|',D[b]['displayName'],D[b].get('alsoKnownAs'),D[b]['trophicLevel'])
