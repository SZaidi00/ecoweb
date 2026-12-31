"""rocas.py ESM.docx -- compare rocas-atoll-reef with the paper's own Table S2/S3 (rounded to 2 dp)."""
import sys,json
sys.path.insert(0,'audits/full-verification/scripts')
from docx_tables import load
t=[b for a,b in load(sys.argv[1]) if a=='t'];D=t[3];P=t[4]
f=lambda s: float(s) if s.strip() else 0
src={(int(r[0]),c):f(r[c+1]) for r in D[1:29] for c in range(1,25) if f(r[c+1])}
imp={c:f(D[29][c+1]) for c in range(1,25)}
B={int(r[0]):f(r[4]) for r in P[1:]};Q={int(r[0]):f(r[6]) for r in P[1:]};TL={int(r[0]):f(r[2]) for r in P[1:]}
ids='sea-birds lemon-shark nurse-shark dog-snapper coney carangidae surgeonfish-parrotfish stegastes-rocasensis noronha-wrasse sergeant-major surgeonfish-parrotfish black-triggerfish kyphosus-chubs goatfish-squirrelfish-grunts goatfish-squirrelfish-grunts goatfish-squirrelfish-grunts cryptobenthic-fish sea-turtles cephalopods spiny-lobsters benthic-macroinvertebrates benthic-microinvertebrates star-coral zooplankton phytoplankton digenea-simplex algal-turf detritus'.split()
M={i+1:x for i,x in enumerate(ids)}
w=json.load(open('data/webs/marine/rocas-atoll-reef.json'));E={(e['prey'],e['predator']):e['weight'] for e in w['edges']}
S={};q={}
for c in range(1,25): q[M[c]]=q.get(M[c],0)+B[c]*Q[c]
for (p,c),v in src.items():
    if M[p]!=M[c]: k=(M[p],M[c]);S[k]=S.get(k,0)+v*B[c]*Q[c]/q[M[c]]
print('cells',len(src),'links',len(S),len(E),'missing',{k:round(v,3) for k,v in S.items() if k not in E},'extra',{k:v for k,v in E.items() if k not in S})
print('diff>.006',{k:(round(S[k],3),round(E[k],3)) for k in S if k in E and abs(S[k]-E[k])>.0061})
print('col sums',{c:round(sum(v for (p,x),v in src.items() if x==c)+imp[c],2) for c in range(1,25)})
N={n['id']:n for n in w['nodes']}
for i in range(1,29):
    n=N[M[i]]
    if ids.count(M[i])==1 and (abs(n['trophicLevel']-TL[i])>.011 or abs((n.get('metrics',{}).get('biomass') or B[i])-B[i])>.006): print(M[i],'TL',n['trophicLevel'],TL[i],'B',n.get('metrics'),B[i])
