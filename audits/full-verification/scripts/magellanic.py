"""magellanic.py SUPP.docx -- rebuild magellanic-rabbit-steppe from Table 1S (stdlib)."""
import sys,json,re,collections
sys.path.insert(0,'audits/full-verification/scripts')
from docx_tables import load
T=[b for a,b in load(sys.argv[1]) if a=='t'][0]
N={};D={}
for r in T[1:]:
    i=int(r[0]);N[i]=r[1]
    D[i]=sorted({int(x) for x in re.findall(r'\d+',r[2])}) if re.match(r'\s*\d',r[2]) else []
anim={'aquatic-invertebrates':[179,181,258,259],'insects':[38],'reptiles-amphibians':[21,349,374],'passerines':[169],
 'native-rodents':[1,10,28,150,187,188,365],'european-rabbit':[30],'guanaco':[14],'huemul':[13],'livestock':[5,26,31,377],
 'exotic-herbivores':[18,36,7],'armadillos-skunks':[6,9,37,262],'lesser-grison':[11],'american-mink':[27],
 'small-native-carnivores':[16,17,23,381],'foxes':[20,22],'puma':[33],'condor-caracaras':[316,317,318,321],
 'raptors-owls':[306,307,308,309,310,311,312,313,314,315,319,320,322,167],
 'nothofagus-forest':[77,79,80,81,82,75,56,100]}
birds=[46,47,224,165,166,168,173,251,252,253,254,256,257,326,327,328,331,352,364,368,369,370,371,372,373,378,379,380]
anim['waterfowl-land-birds']=birds
M={i:k for k,v in anim.items() for i in v}
w=json.load(open('data/webs/grassland/magellanic-rabbit-steppe.json'))
plants=[i for i in N if i not in M]
print('source nodes',len(N),'links',sum(map(len,D.values())),'plants left',len(plants))
print('undefined prey ids',{p for d in D.values() for p in d if p not in N})
E={(e['prey'],e['predator']) for e in w['edges']};PL={'native-grasses','forbs-herbs','shrubs','exotic-forage'}
S=collections.Counter()
for c,d in D.items():
    for p in d: S[(M.get(p,'PLANT'),M[c])]+=1
SA={k for k in S if k[0]!='PLANT' and k[0]!=k[1]};EA={k for k in E if k[0] not in PL}
print('animal/forest links: source',len(SA),'web',len(EA),'missing',[(k,S[k]) for k in SA-EA],'extra',EA-SA)
print('self',[(k,v) for k,v in S.items() if k[0]==k[1]])
print('plant eaters source',{k[1] for k in S if k[0]=='PLANT'}=={k[1] for k in E if k[0] in PL})
for c,d in D.items():
    q=[N.get(p) for p in d if M.get(p,'PLANT')=='PLANT']
    if q and M[c] in('foxes','armadillos-skunks','exotic-herbivores'): print(N[c],q)
print('unplaced',[ (i,N[i]) for i in plants])
print('rabbit prey',len(D[30]),'preds',sum(30 in d for d in D.values()))
print(json.dumps(w['meta']['licenseNote'])[:6000])
print('PLANT eaters source',sorted({k[1] for k in S if k[0]=='PLANT'}),'\nPLANT eaters web',sorted({k[1] for k in E if k[0] in PL}))
