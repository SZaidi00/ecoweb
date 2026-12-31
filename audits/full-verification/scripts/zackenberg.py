"""zackenberg-arctic-web: Wirta et al. 2015 Table S1 matrix + Roslin et al. 2013 Fig 2A (own reading). usage: ece30005-3842-sd1.xlsx"""
import sys,openpyxl,collections;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import web
R=[list(r) for r in openpyxl.load_workbook(sys.argv[1],data_only=True)['matrix'].iter_rows(values_only=True)]
L={(r[3],R[3][j]) for r in R[4:] for j in range(4,len(r)) if r[j]}
G={}
def g(n,*x):
    for i in x: G[i]=n
g('dunlin',126);g('sanderling',127);g('snow-bunting',128);g('wolf-spider',124);g('crab-spiders',125);g('web-building-spiders',120,121,122,123)
g('braconid-wasps',92,93,94,95,100,106);g('ichneumonid-wasps',*[i for i in range(96,114) if i not in(100,106)]);g('tachinid-flies',68,69,70)
g('sympistis-nigrita',79);g('arctic-woolly-bear-moth',73);g('entephria-polata',74);g('other-owlet-moths',75,76,77,78,80);g('butterflies',81,82,83,84);g('small-moths',85,86,87,88)
g('midges',*range(6,38));g('mosquitoes',38);g('house-fly-relatives',*range(45,57));g('dance-flies',41,42)
g('other-flies',*[i for i in list(range(1,6))+[39,40,43,44]+list(range(57,68))+[71,72]]);g('bugs-sawflies-and-beetles',89,90,91,114);g('mites-and-springtails',115,117,118,119)
P='mountain-avens';S='arctic-willow';O='other-tundra-plants'
plants={('Dryas',79),('Dryas',81),('Salix',81),('Dryas',74),('Salix',74),('Rhodo',74),('Dryas',76),('Dryas',77),('Salix',77),('Vacc',77),('Bet',77),('Draba',77),('Dryas',86),('Salix',86),('Dryas',80),('Salix',80),('Cass',80),('Vacc',80),('Bet',80),('Erio',80),('grass',75)}
for p in('Rhodo','Vacc','Bet','Draba','Cass','Erio','grass'): G[p]=O
G['Dryas']=P;G['Salix']=S
A={(G[a],G[b]) for a,b in L}|{(G[a],G[b]) for a,b in plants}
W=web('zackenberg-arctic-web');E={(e['prey'],e['predator']) for e in W['edges']}
print('animal links',len(L),'plant links',len(plants),'pooled',len(A),'within node',sum(a==b for a,b in A),'web',len(E),'missing',sorted(A-E),'extra',sorted(E-A))
c=collections.Counter(b for a,b in L);print('prey kinds',{k:c[v] for k,v in dict(sanderling=127,dunlin=126,bunting=128,wolf=124,crab=125).items()},'eaters of Sympistis',sum(a==79 for a,b in L),'group sizes',collections.Counter(G[i] for i in range(1,129) if i in G),'ungrouped',[i for i in range(1,129) if i not in G])
allL=[(a,b) for a,b in L]+[(p,x) for p,x in plants]+[(p,b) for p,x in plants if x==81 for b in(82,83)]
sp={x for l in allL for x in l}|{i for i in G if isinstance(i,int)};t={x:(1. if isinstance(x,str) else 2.) for x in sp};D=collections.defaultdict(set)
for a,b in allL: D[b].add(a)
for _ in range(200):
    for b in D: t[b]=1+sum(t[a] for a in D[b])/len(D[b])
for n in W['nodes']:
    m=[i for i in G if G[i]==n['id'] and i in D] or [i for i in G if G[i]==n['id']];v=sum(t[i] for i in m)/len(m)
    if abs(v-n['trophicLevel'])>.0051: print('TL',n['id'],n['trophicLevel'],round(v,3))
