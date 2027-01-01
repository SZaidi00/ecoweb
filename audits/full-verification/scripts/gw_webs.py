"""gw_webs.py GWDIR -- maine-forest-stream-web (WEB215) and skipwith-pond (WEB351) rebuilt from the GlobalWeb matrices."""
import csv,json,sys,re,glob
G=sys.argv[1]
def m(k):
    r=list(csv.reader(open(f'{G}/WEB{k}.csv',encoding='latin-1')));h=r[1];return h[1:],[x for x in r[2:] if x and x[0].strip()]
h,R=m(215)
K={'Unidentified detritus':'detritus','Terrestrial plant':'land-plant-material','Terrestrial invert':'land-invertebrates','Batrachos':'green-and-red-algae','Cosmarium':'green-and-red-algae','Oedogon':'green-and-red-algae','Pleaurot':'green-and-red-algae','Staurast':'green-and-red-algae','Ulothrix':'green-and-red-algae','Unknown green':'green-and-red-algae','Calothrix':'blue-green-algae','Phormid':'blue-green-algae','Schizoth':'blue-green-algae','Unidentified blue':'blue-green-algae','Acroneur':'hunting-stoneflies','Alloper':'hunting-stoneflies','Haploper':'hunting-stoneflies','Suwal':'hunting-stoneflies','Aelosoma':'small-worms','Lumbricul':'small-worms','Anepeorus':'anepeorus-mayflies','Antocha':'crane-flies-and-biting-midges','Cryptolab':'crane-flies-and-biting-midges','Pseudolim':'crane-flies-and-biting-midges','Probezz':'crane-flies-and-biting-midges','Baetis':'mayflies','Ephemerella':'mayflies','Leucroc':'mayflies','Paraleptoph':'mayflies','Tricoryth':'mayflies','Boyeria':'large-hunting-larvae','Ophiogom':'large-hunting-larvae','Chauliod':'large-hunting-larvae','Hexatoma':'large-hunting-larvae','Bryophaeno':'midge-larvae','Chironomini':'midge-larvae','Dicroten':'midge-larvae','Endochir':'midge-larvae','Eukief':'midge-larvae','Metriocn':'midge-larvae','Stempel':'midge-larvae','Tanytars':'midge-larvae','Conchapel':'hunting-midge-larvae','Larsia':'hunting-midge-larvae','Chimarra':'net-spinning-caddisflies','Cyrnellus':'net-spinning-caddisflies','Diplectr':'net-spinning-caddisflies','Hydropsyche':'net-spinning-caddisflies','Paranyct':'net-spinning-caddisflies','Polycentropus':'net-spinning-caddisflies','Ectopria':'riffle-beetles-and-water-pennies','Promores':'riffle-beetles-and-water-pennies','Psephen':'riffle-beetles-and-water-pennies','Stenelmis':'riffle-beetles-and-water-pennies','Glossos':'other-caddisflies','Micrasema':'other-caddisflies','Rhyaco':'other-caddisflies','Gyraulus':'snails-and-clams','Sphaerium':'snails-and-clams','Hydrophil':'water-scavenger-beetles','Ochtheb':'water-scavenger-beetles','Leuctra':'leaf-shredding-stoneflies','Tallaper':'leaf-shredding-stoneflies','Simulium':'black-flies','Notropis':'blacknose-shiner','Brook trout':'brook-trout','Orcnoc':'crayfish','Cambarus':'crayfish','Rhinich':'longnose-dace'}
def g(s):
    c=[v for k,v in K.items() if s.startswith(k)];return c[0] if c else 'diatoms'
E={};n=0
for x in R:
    for a,v in zip(h,x[1:]):
        if v.strip() not in('','0'): n+=1;E.setdefault((g(x[0].strip()),g(a.strip())),[]).append(v)
w=json.load(open('data/webs/freshwater/maine-forest-stream-web.json'));W={(e['prey'],e['predator']) for e in w['edges']};S={k for k in E if k[0]!=k[1]}
print('maine rows',len(R),'cols',len(h),'links',n,'diatom rows',sum(g(x[0].strip())=='diatoms' for x in R),'pooled',len(S),'web',len(W),'missing',S-W,'extra',W-S,'self',{k:len(E[k]) for k in E if k[0]==k[1]})
t={x['id']:x['trophicLevel'] if not any(b==x['id'] for a,b in W) else 1. for x in w['nodes']};inc={i:[a for a,b in W if b==i] for i in t}
for _ in range(500):
    for i in t:
        if inc[i]: t[i]=1+sum(t[a] for a in inc[i])/len(inc[i])
print('TL',{x['id']:(x['trophicLevel'],round(t[x['id']],3)) for x in w['nodes'] if abs(x['trophicLevel']-t[x['id']])>.006})
print('n opened<=2',sum(bool(re.search(r'\(N=[12]\)',a)) for a in h),'borrowed',[a for a in h if re.search(r'N=[A-Z]{4}',a)],'vals',{v for x in R for v in x[1:]})
wol=json.load(open(sys.argv[2])) if len(sys.argv)>2 else []
print('web of life rows',len(wol),'non-zero',sum(1 for z in wol if z['connection_strength'] not in('0','')))
h,R=m(351);print(len(h),len(R));print(h);print([x[0] for x in R])
s=json.load(open('data/webs/freshwater/skipwith-pond.json'));L={(e['prey'],e['predator']) for e in s['edges']};print(len(L))
for x in s['nodes']: print(x['id'],'|',x['displayName'],'|',x['description'][:260],x.get('alsoKnownAs'))
S={'Detritus':'detritus','Polycelis':'polycelis-tenuis','Small oligo':'small-oligochaete-worms','Lumbric':'blackworm','Oribat':'moss-mites','Argyr':'water-spider','Scaph':'water-fleas','Chydor':'water-fleas','Acanthoc':'acanthocyclops-vernalis','Enall':'common-blue-damselfly','Lestes':'emerald-damselfly','Aeshna':'moorland-hawker','Sympet':'black-darter','Notonecta':'common-backswimmer','Callicor':'water-boatmen','Corixa':'water-boatmen','Hesper':'water-boatmen','Arctoc':'water-boatmen','Sigaria':'water-boatmen','Hydropor':'hydroporus-erythrocephalus','Agabus':'agabus-and-ilybius-beetles','Ilybius':'agabus-and-ilybius-beetles','Dytiscus':'great-diving-beetle','Sialis':'mud-alderfly','Holoc':'holocentropus-picicornis','Limneph':'limnephilus-marmoratus','Proclad':'procladius-sagittalis','Coryno':'midge-larvae','Chironomus':'midge-larvae','Glypto':'midge-larvae','Tanyt':'midge-larvae','Other Chi':'midge-larvae'}
f=lambda s:next(v for k,v in S.items() if s.startswith(k))
P=set();c={};k0=k1=0;own=ing=0;pc={}
for x in R[:-1]:
    for a,v in zip(h,x[1:]):
        v=v.strip()
        if v in('','0'): continue
        c[v]=c.get(v,0)+1;p,q=f(x[0]),f(a);pc[a]=pc.get(a,0)+1
        if x[0]==a: own+=1
        elif p==q: ing+=1
        if p!=q:P.add((p,q))
print('skipwith',c,sum(c.values()),'own',own,'within pool',ing,'pooled',len(P),'missing',P-L,'extra',L-P,{k:v for k,v in pc.items() if 'Aesh' in k or 'Dyt' in k})
