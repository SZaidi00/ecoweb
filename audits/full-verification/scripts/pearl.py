"""pearl-river-estuary from Duan et al. 2008 (pure.port.ac.uk 57430) Table 2 p.17. usage: page17 bbox html"""
import sys,re,collections;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import compare
W=[(float(a),float(b),float(c),float(d),t) for a,b,c,d,t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',open(sys.argv[1]).read())]
rows=collections.defaultdict(list)
for w in W: rows[round((w[1]+w[3])/2/4)].append(w)
def near(y): return sorted([w for w in W if abs((w[1]+w[3])/2-y)<3.2])
hd=[w for w in W if w[4]=='Predator'][0];H=[w for w in near((hd[1]+hd[3])/2) if re.fullmatch(r'\d+',w[4])];print(len(H),[w[4] for w in H])
X=[(w[0]+w[2])/2 for w in H];right=max(w[2] for w in W if w[4]=='Predator')
D=collections.defaultdict(dict);off=[]
for w in W:
    m=re.match(r'^(\d+)\.',w[4])
    if not m or w[0]>hd[0]: continue
    r=int(m[1])
    for v in near((w[1]+w[3])/2):
        if v[0]>right-15 and re.fullmatch(r'\d*\.?\d+(E-\d+)?',v[4]):
            c=(v[0]+v[2])/2;l=[(abs(v[0]-h[0]),i) for i,h in enumerate(H)];i=min(l)[1];off.append((round(v[0]-H[i][0],1)));D[i+1][r]=float(v[4])
print('offsets',collections.Counter(round(o) for o in off));print({c:round(sum(d.values()),3) for c,d in sorted(D.items())})
N=dict(enumerate('chinese-white-dolphin sharks largehead-hairtail lizardfish jack-mackerel reds-mullet waterbirds blue-scad other-pelagic-fishes white-croaker other-demersal-fishes golden-thread benthic-crustaceans commersons-anchovy dussumiers-anchovy truncatedtail-bigeye jellyfish squids shrimps macrozoobenthos wart-perch microzoobenthos zooplankton primary-producers primary-producers detritus'.split(),1))
TL=[4.21,4.19,4.07,3.99,3.62,3.62,3.5,3.41,3.37,3.2,3.2,3.18,3.17,3.16,3.14,3.12,3.,2.98,2.78,2.7,2.2,2.09,2.]
compare('pearl-river-estuary',D,N,tol=1e-6,tl={N[i+1]:t for i,t in enumerate(TL)})
