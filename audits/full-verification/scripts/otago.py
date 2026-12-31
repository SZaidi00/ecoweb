"""otago-harbour-intertidal from Otago_Data_*.csv (Mouritsen 2011). usage: DIR"""
import sys,csv,io,collections;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import web
def rd(f): return list(csv.DictReader(io.StringIO(open(sys.argv[1]+'/'+f,encoding='latin-1',newline='').read().replace('\r','\n'))))
N=rd('Otago_Data_Nodes.csv');L=rd('Otago_Data_Links.csv')
sp={r['NodeID']:int(r['SpeciesID']) for r in N};cls={int(r['SpeciesID']):(r['Class'],r['WorkingName']) for r in N}
print(len(N),len(set(sp.values())),len(L),collections.Counter((r['LinkTypeID'],r['LinkType']) for r in L))
print('columns blank:',[c for c in L[0] if all(not (r[c] or '').strip() for r in L)])
G={'phytoplankton':[1],'epipellic-flora':[2],'macroalgae-seagrass':[3],'bacteria':[6],'zooplankton':[4],'meiofauna':[5],'mud-snail':[46],'other-gastropods':[44,45,47,48,92,93,94,95,96,99],'bivalves':[49,50,51,52,53,54,98],'small-crustaceans':list(range(30,39))+list(range(82,91)),'crabs-shrimps':[39,40,41,42,43,91],'other-benthic-inverts':[7,8,9,10,55,56,57,58,59,60,97],'benthivorous-fish':[100,102,105],'yellow-eye-mullet':[101],'predatory-fish':[103,104,106],'waders-shorebirds':[107,108,109,116,121],'gulls-terns-waterfowl':[110,111,113,114,115,117,118,120],'herons-cormorants-spoonbill':[112,119,122,123],'maritrema-trematode':[124],'other-trematodes':[125,126,127,128,129,130,131,132,133,139,140,141],'nematode-parasites':[134,135],'acanthocephalans':[136,137],'other-symbionts':[138,142]}
poly=[k for k,v in cls.items() if v[0]=='Polychaeta'];dep=[];car=[]
for p in poly:
    d=[sp[r['ResourceNodeID']] for r in L if sp[r['ConsumerNodeID']]==p and r['LinkType'].startswith('Predation')]
    s=sum(x in(1,2,3,6) for x in d)/len(d) if d else None
    (dep if s is None or s>=.5 else car).append(p)
G['deposit-polychaetes']=dep;G['carnivorous-polychaetes']=car
print('polychaetes',len(dep),len(car),[cls[c][1] for c in car])
m={s:g for g,v in G.items() for s in v};print('unassigned',[k for k in cls if k not in m],'nodes',len(G))
E=collections.defaultdict(collections.Counter);self=0
for r in L:
    if r['LinkTypeID']=='9' or 'ommensalism' == r['LinkType'][1:]: continue
    a,b=m[sp[r['ResourceNodeID']]],m[sp[r['ConsumerNodeID']]]
    if a==b: self+=1
    else: E[a,b][r['LinkType']]+=1
W={(e['prey'],e['predator']) for e in web('otago-harbour-intertidal')['edges']}
print('source',len(E),'web',len(W),'self rows',self,'raw',sum(sum(c.values()) for c in E.values()));print('MISSING',{k:dict(E[k]) for k in set(E)-W});print('EXTRA',W-set(E))
