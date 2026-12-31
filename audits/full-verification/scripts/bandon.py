"""bandon-bay: Table 5 (2016) and Table 3 from the open PMC article XML. usage: PMC10735257.1.xml"""
import sys,xml.etree.ElementTree as E;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import compare
r=E.parse(sys.argv[1]).getroot();T=[[[' '.join(''.join(c.itertext()).split()) for c in tr] for tr in t.iter('tr')] for t in r.iter('table-wrap')]
t3={int(x[0]):(x[1],float(x[2]),float(x[3]),float(x[5] or 0)) for x in T[2] if x[0].isdigit()}
D={i:{} for i in range(1,25)}
for x in T[4]:
    if x[0].isdigit():
        for j,v in enumerate(x[2:],1):
            if v: D[j][int(x[0])]=float(v)
print('cells',sum(map(len,D.values())),'sums',{k:round(sum(v.values()),3) for k,v in D.items() if abs(sum(v.values())-1)>1e-6})
tl={i:1. for i in range(1,27)}
for _ in range(500):
    for i in D: tl[i]=1+sum(v*tl[p] for p,v in D[i].items())
print('TL mismatches',{t3[i][0]:(t3[i][1],round(tl[i],3)) for i in t3 if abs(tl[i]-t3[i][1])>.0055})
N='stingrays spanish-mackerels eel-catfishes indian-mackerels scads-carangids pomfrets scads-carangids dorab-wolf-herring clupeids ponyfish croakers gizzard-shad lizardfishes goatfishes pufferfishes striped-tiger-perch other-pelagic-fishes other-demersal-fishes cephalopods crabs penaeid-shrimps mantis-shrimps benthos zooplankton phytoplankton detritus'.split()
M=dict(enumerate(N,1))
compare('bandon-bay',D,M,q={i:t3[i][2]*t3[i][3] for i in D},tol=.00051,tl={M[i]:t3[i][1] for i in t3 if i not in(5,7)})
