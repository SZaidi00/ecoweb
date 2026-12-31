"""Sanak intertidal: 235 source groups / 1804 links from networks.skewed.de pooled to the web's 25 nodes."""
import csv,sys,collections
import numpy as np
from matrix_lib import web
S=sys.argv[1]+'/sanak/'
E=[tuple(map(int,r)) for r in list(csv.reader(open(S+'edges.csv')))[1:]];N={int(r[0]):r[1] for r in list(csv.reader(open(S+'nodes.csv')))[1:]}
def X(s):
    o=[]
    for t in s.split(','):
        a,*b=t.split('-');o+=range(int(a),int(b[0] if b else a)+1)
    return o
has={a for a,b in E}
print('with food',[(i,N[i]) for i in(22,62,63,65,66,67,68,86,150,161,61,167,168) if i in has],'no food',[N[i] for i in(65,66,67,68,150,161,22) if i not in has])
G={'people':'56','birds-of-prey':'195-199,225,226,233','foxes':'58','gulls-and-ravens':'209-213,230','seals-and-sea-lions':'59,60','sea-otter':'57','giant-pacific-octopus':'77','seabirds':'171-178,194,214-224,231','ducks-geese-and-swans':'179-193','shorebirds-and-songbirds':'200-208,227-229,232,234','shore-fishes':'43-55','sea-stars':'27-35','crabs':'155-160','hunting-snails-and-sea-slugs':'103-111,113-119','limpets-snails-and-chitons':'79-82,99-102,112,120-125','green-sea-urchin':'37','mussels-and-clams':'78,126-136','barnacles-sponges-and-anemones':'24-26,36,38-42,69-76,89,141-145','small-crustaceans':'8,137-140,146-149,151,153,154','worms':'23,83-85,87,90-92,94,96,97','drifting-animals-and-protists':'22,65-68,152,161','brown-seaweeds':'0-7,9-11,165','other-seaweeds-and-eelgrass':'12-21,64,88,93,95,98,162-164,166,169,170','microscopic-algae':'62,63,86,150','detritus-and-biofilm':'61,167,168'}
P={i:k for k,s in G.items() for i in X(s)};assert sorted(P)==list(range(235)),(set(range(235))-set(P))
print({k:len(X(s)) for k,s in G.items()})
W=web('sanak-intertidal');w={(e['prey'],e['predator']) for e in W['edges']}
def cmp(P):
    s={(P[b],P[a]) for a,b in E if P[a]!=P[b]};print('self',sum(a==b for a,b in E),'within',sum(a!=b and P[a]==P[b] for a,b in E),'pooled',len(s),'web',len(w),'miss',sorted(s-w),'extra',sorted(w-s))
cmp(P)
D=collections.defaultdict(list)
for a,b in E: D[a].append(b)
A=np.eye(235);b=np.ones(235)
for c,l in D.items():
    for p in l: A[c,p]-=1/len(l)
b[65]=2;t=np.linalg.solve(A,b);T=collections.defaultdict(list)
for i,k in P.items(): T[k].append(t[i])
print('TL diffs',[(n['id'],n['trophicLevel'],round(np.mean(T[n['id']]),2)) for n in W['nodes'] if abs(n['trophicLevel']-np.mean(T[n['id']]))>.011])
print('people foods',len(set(D[56])-{56}))
# TL with self links dropped from each diet
D={c:[p for p in l if p!=c] for c,l in D.items()};A=np.eye(235);b=np.ones(235)
for c,l in D.items():
    for p in l: A[c,p]-=1/len(l)
b[65]=2;t=np.linalg.solve(A,b);T=collections.defaultdict(list)
for i,k in P.items(): T[k].append(t[i])
print('no-self TL diffs',[(n['id'],n['trophicLevel'],round(float(np.mean(T[n['id']])),2)) for n in W['nodes'] if abs(n['trophicLevel']-np.mean(T[n['id']]))>.011])
print('Protist group members',[N[i] for i in X(G['drifting-animals-and-protists'])])
