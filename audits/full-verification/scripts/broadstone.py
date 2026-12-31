"""broadstone-stream against cheddar pHWebs$Broadstone. usage: pHWebs.RData (needs python package rdata)"""
import sys,json,glob,rdata,warnings,os;warnings.filterwarnings('ignore')
R=__file__.split('/audits/')[0]
b=rdata.read_rda(sys.argv[1])['pHWebs']['Broadstone'];L=[(str(a),str(c)) for a,c in zip(b['trophic.links']['resource'],b['trophic.links']['consumer'])]
names=[str(x) for x in b['nodes']['node']];print(names)
W=json.load(open(glob.glob(R+'/data/webs/*/broadstone-stream.json')[0]))
key={'cpom':'CPOM','fpom':'FPOM','blackflies':'Simuli|Prosimul','chironomidae':'Chironomidae','tipulidae':'Tipulidae','leuctra-nigra':'Leuctra','limnius-volckmari-larvae':'Limnius','nemurella-pictetii':'Nemurella','pisidium':'Pisidium','halesus-radiatus':'Halesus','ceratopogonidae':'Ceratopogon','tanypodinae':'Tanypodinae','siphonoperla-torrentium':'Siphonoperla','sialis-fuliginosa':'Sialis','plectrocnemia-conspersa':'Plectrocnemia','salmo-trutta':'Salmo','cordulegaster-boltonii':'Cordulegaster'}
import re
def g(x): return next((k for k,v in key.items() if re.search(v,x)),'benthic-diatoms')
M={x:g(x) for x in names};inv={}
for x,k in M.items(): inv.setdefault(k,[]).append(x)
print({k:v for k,v in inv.items() if len(v)>1})
for k,v in inv.items():
    if len(v)>1: print(k,'same eaters',len({tuple(sorted(c for a,c in L if a==x)) for x in v})==1,'same foods',len({tuple(sorted(a for a,c in L if c==x)) for x in v})==1)
S={(M[a],M[c]) for a,c in L if a!=c};S={s for s in S if s[0]!=s[1]};E={(e['prey'],e['predator']) for e in W['edges']}
print('raw',len(L),'self',sum(a==c for a,c in L),'pooled',len(S),'web',len(E),'missing',S-E,'extra',E-S)
