"""Potter Cove: is every drawn link in the authors' later list (lsaravia/multiweb Potter_iD_PC.txt, 648 links)? usage: FILE"""
import csv,sys,os,re,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from matrix_lib import web
L=[(r['resource'].strip(),r['consumer'].strip()) for r in csv.DictReader(open(sys.argv[1],encoding='latin-1'),delimiter='\t')]
W=web('potter-cove');G={}
rules=[('brown-algae','Adenocystis|Ascoseira|Desmarestia|Phaeurus|Geminocarpus'),('detritus-necromass','detritus|Necromass'),('bryozoans-ascidians','Bryozoa|Ascidiacea'),('gastropods','Neobuccinum|Margarella|Doris|Nacella|Laevilacunaria|Eatoniella|Gastropoda'),('diatoms','Diatomea'),('antarctic-krill','Euphausia'),
('red-algae','Callophyllis|Curdiea|Georgiella|Gigartina|Iridaea|Myriogramme|Neuroglossum|Palmaria|Pantoneura|Picconiella|Plocamium|Porphyra|Trematocarpus'),('demersal-fish','Chaenocephalus|Gobionotothen|Harpagifer|Lindbergichthys|Notothenia|Parachaenichthys|Trematomus'),('copepods','Copepoda'),('sponges','Porifera|Rossella|Rosella|Dendrilla|Chalinidae|Stylo_Myca'),('echinoderms','Ophionotus|Sterechinus|Odontaster|Perknaster|Diplasterias'),('isopods-mysids','Glyptonotus|Serolis|Mysida'),('cnidarians','Hydrozoa|Malacobelemnon|Urticinopsis'),('green-algae','Monostroma|Lambia|Urospora|Ulothrix'),('bivalves','Laternula|Aequiyoldia'),('annelid-worms','Nereididae|Oligochaeta|Polychaeta|Aglaophamus|Barrukia|Polynoidae|Spionidae|Terebellidae'),('cephalopods','Cephalopoda|Octopoda'),('nemertean-worms','Nemertea|Parborlasia'),('phytoplankton','Phytoplankton'),('priapulid-worms','Priapulida'),('salps','Salpidae'),('zooplankton','Zooplankton'),
('amphipods','Bovallia|Charcotia|Cheirimedon|Djerboa|Eurymera|Gammaridea|Gitanopsis|Gondogeneia|Hippomedon|Hyperiidea|Oradarea|Orchomenella|Paradexamine|Pariphimedia|Probolisca|Prostebbingia|Pseudorchomene')]
for t in {x for p in L for x in p}: G[t]=next((n for n,r in rules if re.search(r,t)),None)
print('left out taxa',sorted(t for t in G if not G[t]))
P=collections.defaultdict(list)
for a,b in L:
    if G[a] and G[b] and G[a]!=G[b]: P[(G[a],G[b])].append((a,b))
E={(e['prey'],e['predator']) for e in W['edges']}
print('web',len(E),'later list pooled',len(P),'| in web not in later list:',sorted(E-set(P)))
print('in later list only:',[(k,len(v),v[0]) for k,v in sorted(P.items(),key=lambda x:-len(x[1])) if k not in E])
