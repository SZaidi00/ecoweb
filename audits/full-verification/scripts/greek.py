"""Gulf of Corinth Table S2 (EMF picture) and Thermaikos Gulf Table A3."""
import sys,re,collections
from emf_text import texts
from matrix_lib import *
from pdf_matrix import words,rows
S=sys.argv[1]+'/dl2/'
def expand(t): return {int(g):k for k,v in t.items() for g in v.split(',')}
o,_=texts(S+'x_cor/word/media/image2.emf');hx={int(t):(b[0]+b[2])/2 for x,y,t,b in o if y<10 and t.isdigit()};R=collections.defaultdict(list)
for x,y,t,b in o:
    if y>10: R[round((b[1]+b[3])/2/6)].append((b[0],(b[0]+b[2])/2,t))
keys=sorted(R);G=[]
for k in keys:
    if G and k-G[-1][0]<=1: G[-1][1].extend(R[k])
    else: G.append([k,list(R[k])])
D={};N={};i=0
for k,r in G:
    r.sort();nm=' '.join(q[2] for q in r if not re.match(r'^-?\d*\.\d+$|^\d+$',q[2]))
    i+=1;N[i]=nm
    for a,c,t in r:
        if re.match(r'^\d*\.\d+$|^\d+$',t) and a>200:
            g=min(hx,key=lambda g:abs(hx[g]-c));D.setdefault(g,{})[i]=float(t)
print(N);tot={c:round(sum(v for p,v in d.items() if p<=40),3) for c,d in D.items()};print('sums',tot)

IMP=40
Q={c:{p:v for p,v in d.items() if p<40 and v} for c,d in D.items()}
M=expand({'phytoplankton':'1','mesozooplankton':'2','macrozooplankton':'3','jellyfish':'4','bottom-invertebrates':'5','crabs-shrimps-norway-lobster':'6,7,8','octopus-cuttlefish-squid':'9,10','plankton-eating-fish':'11,14','anchovy-sardine':'12,13','picarels-bogue':'15,16','mackerels':'17,18','lanternfish-pearlside':'19,20','larger-surface-fish':'21,22','other-bottom-fish':'23,24,25,26','red-mullets':'27','european-hake':'28','flatfish':'29','anglerfish':'30','sharks-rays':'31,32','striped-common-dolphins':'33','bottlenose-dolphin':'34','sea-turtles':'35','seals':'36','seabirds':'37','detritus':'38,39'})
compare('gulf-of-corinth-ecopath',Q,M,tol=6e-4);print('import',{c:d[40] for c,d in D.items() if d.get(40)})
# Thermaikos: header row fixes the x of each predator column

from autopool import tables,automap
def stl(D,basal,norm):
    import numpy as np
    ids=sorted(set(D)|{p for d in D.values() for p in d});ix={g:i for i,g in enumerate(ids)};A=np.eye(len(ids));b=np.ones(len(ids))
    for c,d in D.items():
        if c in basal: continue
        t=sum(d.values()) if norm else 1
        for p,v in d.items(): A[ix[c],ix[p]]-=v/t
    return dict(zip(ids,np.linalg.solve(A,b)))
for nm in(0,1):
    t=stl(Q,{1,38,39},nm);print('source TLs norm',nm,{g:round(float(t[g]),2) for g in(33,34,35,36,37,28,30,22)})
W=web('gulf-of-corinth-ecopath');print({n['id']:n['trophicLevel'] for n in W['nodes'] if n['id'] in('striped-common-dolphins','bottlenose-dolphin','sea-turtles','seals','seabirds','european-hake','anglerfish')})
T,N=tables(S+'thermaikos-mmc1.pdf',[9],33,tol=4,maxd=16);print(N);print({c:round(sum(d.values()),3) for c,d in T.items()})
B={2:6.1*186.4,3:1.11*57.12,4:4.808*13.08,5:.306*7.896,6:.412*5.187,7:8.71*3.334,8:.247*5.807,9:.363*26.47,10:1,11:1,12:1,13:1,14:1,15:.15*9.306,16:.246*7.739,17:.322*4.592,18:.237*11.1,19:1,20:.071*4.08,21:.141*3.394,22:1,23:1,24:.732*7.315,25:.294*6.448,26:1,27:.25*3.706,28:.049*2.529,29:1,30:1,31:1}
M=expand({'phytoplankton':'1','zooplankton':'2','small-crustaceans':'3','bristle-worms':'4','crabs-shrimps':'5,6','other-bottom-invertebrates':'7','octopus-cuttlefish-squid':'8,9','red-mullets':'10','anglerfish':'11','flatfish':'12','other-codlike-fish':'13','european-hake':'14','other-bottom-fish':'15,16,17,18','picarels-bogue':'19','sharks-rays':'20,21','anchovy':'22','sardine':'23','mackerels':'24,25','other-small-surface-fish':'26','larger-surface-fish':'27,28','loggerhead-turtle':'29','seabirds':'30','dolphins':'31','discards':'32','detritus':'33'})
compare('thermaikos-gulf-ecopath',T,M,q=B,tol=6e-4)
