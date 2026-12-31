"""Two parasite webs rebuilt from Metaweb_Nodes/Links (Hechinger et al. 2011, Ecology 92:791). usage: DIR"""
import sys,csv,io,collections;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import web
def rd(f): return list(csv.DictReader(io.StringIO(open(sys.argv[1]+'/'+f,encoding='latin-1',newline='').read().replace('\r\n','\n').replace('\r','\n')),delimiter='\t'))
N=rd('Metaweb_Nodes.txt');L=rd('Metaweb_Links.txt')
G={'CSM':('carpinteria-salt-marsh-parasite-web',{'fish-hunting-birds':[147,168,169,170,177,198,187,205,163,148,158,190],'leopard-shark-and-round-ray':[139,140],'shorebirds-of-the-marsh':[141,146,164,172,174,175,176,178,181,197,201,207,208,209],'gulls-and-crow':[144,151,157,183,189],'ducks-and-coot':[143,145,154,155,159,173,182,194,202],'coopers-hawk':[161],'turkey-vulture':[204],'raccoon':[210],'sculpin-halibut-turbot':[127,132,125,122,116],'gobies-perch-topsmelt':[118,119,120],'california-killifish':[121],'striped-shore-crab':[114],'green-and-fiddler-crabs':[113,115],'blood-feeders':[86,90,47,87],'burrowing-shrimps':[111,112],'worms-of-the-mud':[21,25,35,44,51,53],'clams-and-mussel':[61,64,65,66,67,68,70,71,72,73],'horn-snail':[79],'other-snails':[75,76,82],'small-crustaceans-insects-spider':[89,92,93,94,99,100,102,104,106,109,110,211],'marsh-plants':[5,7,8,9,11,16,212,213],'algae':[6,10,12],'dead-matter':[1,2,3]}),
'BSQ':('bahia-falsa-san-quintin-parasite-web',{'fish-eating-birds':[147,148,153,156,158,162,163,165,166,167,168,169,186,187,190,191,193,198,203],'sharks-and-rays':[130,131,134,137,140],'shorebirds-and-rail':[146,160,164,172,175,176,178,181,188,192,196,207,208,209],'gulls-of-the-bay':[157,189,206],'ducks-and-brant':[145,152,171,179,185],'mudsucker-and-turbot':[122,125],'gobies-and-pipefish':[119,136,138],'california-killifish':[121],'topsmelt':[118],'mullet':[128],'striped-shore-crab':[114],'ghost-shrimp':[111],'blood-feeders':[86,90,47],'hunting-worms-and-anemones':[34,43,45,53,48],'small-crustaceans':[89,91,92,96,97,98,100,101,103,104,105,108,211],'marsh-insects-and-hoppers':[88,94,107,109,110],'mud-snails':[75,76,77,79,82],'blue-mussel':[66],'worms-and-small-bottom-feeders':[21,24,25,26,29,35,36,37,38,39,40,41,42,54],'bottom-algae':[6,10],'phytoplankton':[12],'marsh-plants-and-eelgrass':[4,7,8,11,14,15,16,17,18,19,20],'dead-matter':[1,2,3]})}
for sy,(wid,g) in G.items():
    S={int(r['SpeciesID']):r for r in N if r['System']==sy}
    m={s:k for k,v in g.items() for s in v}
    for s,r in S.items():
        if r['Lifestyle(species)']=='infectious' and s not in m: m[s]='flukes' if r['OrganismalGroup']=='trematode' else 'other-parasites'
    P={(int(r['ResourceSpeciesID']),int(r['ConsumerSpeciesID'])) for r in L if r['PresentAt'+sy]=='1' and r['LinkTypeID'] not in('14','15','9')}
    print('###',wid,'species links',len(P),'unassigned',[(s,S[s]['WorkingName'],sum(s in p for p in P)) for s in S if s not in m],'sizes',collections.Counter(m.values()))
    E=collections.defaultdict(list);self=can=0
    for a,b in P:
        A,B=m.get(a,a),m.get(b,b)
        if A==B: self+=1;can+=a==b
        else: E[A,B].append((S[a]['WorkingName'],S[b]['WorkingName']))
    W={(e['prey'],e['predator']) for e in web(wid)['edges']}
    print('source',len(E),'web',len(W),'self',self,'cannibal',can);print(' MISSING',{k:E[k][:4] for k in set(E)-W});print(' EXTRA',W-set(E))
    par={'flukes','other-parasites'};print(' links with parasite',sum(bool(par&set(k)) for k in W),'flukes in horn snail',len({b for a,b in P if a==79 and m[b]=='flukes'}),'in killifish',len({b for a,b in P if a==121 and m[b]=='flukes'}))
    birds={s for s in S if S[s]['OrganismalGroup']=='bird'};print(' birds',len(birds),'with Plasmodium',len({a for a,b in P if b==227}&birds),'mosq',[len({a for a,b in P if b==q}&birds) for q in(86,90)])
    # prey-averaged levels
    n=set(m.values());T=dict.fromkeys(n,1.);
    for _ in range(3000):
        for x in n:
            q=[a for a,b in W if b==x]
            if q: T[x]=1+sum(T[a] for a in q)/len(q)
    print(' level differences',[(v['id'],v['trophicLevel'],round(T[v['id']],2)) for v in web(wid)['nodes'] if abs(v['trophicLevel']-T[v['id']])>.011])
