"""Portuguese shelf: Table S2 (supplement) pooled with B x Q/B of Table 2 (paper)."""
import sys,re
from matrix_lib import *
S=sys.argv[1]+'/ptg/';D={}
hdr=None
for l in open(S+'supp.txt').read().split('Table S2. Diet')[-1].split('\n'):
    m=re.match(r'^\s*Preys\s+([\d ]+)$',l)
    if m: hdr=list(map(int,m[1].split()));continue
    m=re.match(r'^\s*(\d+) ([A-Z][^\d]*?)\s{2,}([\d. ]+)$',l)
    if m and hdr:
        v=list(map(float,m[3].split()));assert len(v)==len(hdr),l
        for h,x in zip(hdr,v):
            if x and int(m[1])<=33: D.setdefault(h,{})[int(m[1])]=x
B={}
t=open(S+'paper.txt').read().split('Table 2. Main inputs')[1].split('Table 3. Main')[0]
for l in t.split('\n'):
    m=re.match(r'^\s*(\d+)\s+([A-Z].*?)\s{2,}([\d.]+)\s+[\d.]+\s+[\d.]+\s+([\d.]+)\s',l)
    if m: B[int(m[1])]=float(m[3])*float(m[4])
B[6]=.004*14.17
print(len(B),{c:round(sum(d.values()),3) for c,d in D.items() if abs(sum(d.values())-1)>.004})
def expand(t): return {int(g):k for k,v in t.items() for g in v.split(',')}
M=expand({'seabirds':'1','minke-whale':'2','dolphins':'3,4,5,6','tunas':'7','rays':'8','hake':'9','squids-octopus':'10,11','horse-mackerels':'12,13','chub-mackerels':'14,15','hunting-fish':'16,18','bottom-invertebrate-eaters':'17','midwater-invertebrate-eaters':'19','flatfish':'20','sparids':'21','anchovy':'22','sardine':'23','bogue':'24','henslows-crab':'25','shrimps':'26','macrozoobenthos':'27','suprabenthic-invertebrates':'28','macrozooplankton':'29','meso-microzooplankton':'30','phytoplankton':'31','detritus':'32,33'})
compare('portuguese-continental-shelf',D,M,q=B,tol=6e-4)
