import re,sys
from matrix_lib import compare
T=open(sys.argv[1]).read();b=T[T.index('Table 2 — Final'):T.index('(BD-birds, DO-dolphins, LP-large')]
rows=[(m[1],[float(x) for x in m[2].split()]) for m in re.finditer(r'^\s*(BPR|SBC|JF|BD|DO|LP|RS|CEP|BP|LBC|MBC|PS|MA|CA|CR|SR|BO|HB|SB|ZP|PP|DET|Import)\s+((?:[\d.]+\s*)+)$',b,re.M)]
order=[r[0] for r in rows];print(order,[len(r[1]) for r in rows])
D={order[j+1]:{} for j in range(19)}
for p,v in rows:
    for j,x in enumerate(v):
        if x and p!='Import': D[order[j+1]][p]=x
M=dict(BPR='benthic-producers',SBC='small-benthic-carnivores',JF='jellyfish',BD='birds',DO='dolphins',LP='large-pelagics',RS='rays-and-skates',CEP='cephalopods',BP='benthopelagic-fishes',LBC='large-benthic-carnivores',MBC='medium-benthic-carnivores',PS='piscivores',MA='mackerel',CA='clupeids-and-anchovies',CR='crabs',SR='shrimps',BO='benthic-omnivores',HB='heterotrophic-benthos',SB='sessile-benthos',ZP='zooplankton',PP='phytoplankton',DET='detritus')
b=T[T.index('Table 4 — Est'):];tl={}
for m in re.finditer(r'^([A-Z]{2,3})\s+(\d(?:\.\d+)?)\s+',b[:4000],re.M):
    if m[1] in M: tl[M[m[1]]]=float(m[2])
compare('zuari-estuary-ecopath',D,M,tl=tl)
print('eats detritus:',sum('DET' in d for d in D.values()))
