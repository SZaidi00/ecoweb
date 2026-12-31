"""Sechura Bay and Independence Bay (Taylor et al. 2008 a,b): Table 4 by word position."""
import sys,re,collections
from pdf_matrix import words,rows
from matrix_lib import *
S=sys.argv[1]+'/tay/'
def tab(pdf,pg,rot,first,last,ncol,skip=0,maxy=1e9):
    cols=None;D={};N={};cur=0;seen=0
    for y,r in rows(words(pdf,pg,rot),3.2):
        t=[q[4] for q in r];ii=[q for q in r if re.fullmatch(r'\d+',q[4])]
        if len(ii)>=ncol and [int(q[4]) for q in ii][:3]==first:
            seen+=1
            if seen<=skip: continue
            if cols: break
            cols={int(q[4]):(q[0]+q[2])/2 for q in ii};x0=min(cols.values())-12;continue
        if not cols: continue
        if t[0]=='1998': cur=-1
        m=re.match(r'^(\d+)\.?$',t[0]) if t[0]!='1998' else None
        if m and r[0][0]<x0: cur=int(m[1]);N[cur]=' '.join(q[4] for q in r[1:] if q[2]<x0)
        for q in r:
            if cur>0 and q[0]>x0 and re.fullmatch(r'-?\d*\.\d+',q[4]):
                c=min(cols,key=lambda c:abs(cols[c]-(q[0]+q[2])/2));D.setdefault(c,{})[cur]=float(q[4])
    return D,N
def go(web_,D,N):
    D={c:{p:v for p,v in d.items() if v} for c,d in D.items()}
    print(web_,N);print('sums',{c:round(sum(d.values()),3) for c,d in D.items()})
    M=FIX[web_];compare(web_,D,M,tol=6e-4)
A='phytoplankton seaweeds zooplankton polychaetes scallops sea-urchins grazing-snails bottom-scavengers filter-feeders predatory-snails small-carnivores crabs sea-stars octopus shore-fish'.split()
FIX={'sechura-bay-enso-ewe':dict(enumerate(A+['anchovies','smooth-hounds','sea-lions','seabirds','squids','detritus'],1)),'independencia-bay-enso-ewe':dict(enumerate(A+['small-open-water-fish','mackerels','sea-lions','seabirds','detritus'],1))}
if __name__=='__main__':
    D,N=tab(S+'c.pdf',7,False,[3,4,5],20,15);go('sechura-bay-enso-ewe',D,N)
    for rot in(False,90,-90):
        D,N=tab(S+'b.pdf',7,rot,[3,4,5],20,12)
        if N: print('rot',rot);go('independencia-bay-enso-ewe',D,N);break
