import sys,re
from pdf_matrix import words,rows
from matrix_lib import compare
pdf,txt=sys.argv[1:3]
D={};cols=None
for pg in(145,146):
    for y,r in rows(words(pdf,pg),4):
        r=[q for q in r if q[2]>70];t=[q[4] for q in r]
        if t[0]=='Group': cols={int(q[4]):(q[0]+q[2])/2 for q in r[1:]};print(len(cols),'columns');continue
        if t[0]=='Reference' or not cols: continue
        m=re.match(r'^(\d+)\.$',t[0])
        if not m or int(m[1])>47: continue
        for q in r[1:]:
            if re.match(r'^\d\.\d{3}$',q[4]):
                c=min(cols,key=lambda c:abs(cols[c]-(q[0]+q[2])/2));assert abs(cols[c]-(q[0]+q[2])/2)<9,(q,cols)
                D.setdefault(c,{})[int(m[1])]=float(q[4])
print(sum(map(len,D.values())),'entries; zeros',[(p,c) for c,d in D.items() for p,v in d.items() if v==0])
sm={c:round(sum(d.values()),3) for c,d in sorted(D.items())};print(sm,'not ~1:',sum(abs(v-1)>.0051 for v in sm.values()))
T=open(txt).read()
def tab(n,e=0): 
    b=T[T.rindex(n):][:4300];return {int(m[1]):[float(x) for x in m[2].split()] for m in re.finditer(r'^ (\d+)\s+[A-Z][A-Za-z ()]+?\s{2,}([\d. ]+)$',b,re.M)}
A=tab('Table 6.9. Original');A={i:v for i,v in A.items()};B=tab('Table 6.10. Balanced')
t={i:1. for i in range(1,48)}
for _ in range(3000):
    for c,d in D.items(): t[c]=1+sum(v*t[p] for p,v in d.items())/sum(d.values())
print(len(A),len(B),'gaps vs 6.9 >0.03',{i:(round(t[i],2),A[i][0]) for i in A if abs(t[i]-A[i][0])>.03},'max gap vs 6.10',max((round(abs(t[i]-B[i][0]),2),i) for i in B))
g='seabirds sharks-of-the-bay barracuda-tarpon snook barracuda-tarpon gray-snapper spotted-seatrout sharks-of-the-bay small-bottom-fish red-drum crevalle-jack small-schooling-fish pinfish-sheepshead grunts-mojarras killifishes crabs-of-the-bay small-bottom-fish small-schooling-fish killifishes small-bottom-fish pinfish-sheepshead small-schooling-fish grunts-mojarras killifishes mullets small-schooling-fish mullets crabs-of-the-bay crabs-of-the-bay lobster-octopus lobster-octopus shrimps-of-the-bay shrimps-of-the-bay small-crustaceans small-crustaceans worms-bivalves worms-bivalves snails-sponges snails-sponges zooplankton-of-the-bay zooplankton-of-the-bay seagrass small-algae small-algae seaweeds dead-leaves dead-leaves'.split()
q={i:v[1]*v[3] for i,v in B.items() if len(v)>3}
compare('florida-bay-ewe',{c:{p:v for p,v in d.items() if v} for c,d in D.items()},{i+1:x for i,x in enumerate(g)},q=q,renorm=True)
