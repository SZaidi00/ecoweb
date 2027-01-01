"""Pooled webs rebuilt from the open GATEWAy copy. usage: gateway_pooled.py GW.pkl [web...]
MAPS: first matching regex (on 'name|lifestage') wins."""
import sys,pickle,re,collections
sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import web
N,F,E=pickle.load(open(sys.argv[1],'rb'))
MAPS={}
def M(w,f,txt): MAPS[w]=(f,[(a.strip(),b.strip()) for a,b in (l.split('<-') for l in txt.strip().splitlines())])
M('hengill-stream-webs','Iceland stream IS8  April 2009','''
bacteria <- ^Bacteria
fungi <- ^Fungi
fine-detritus <- FPOM
coarse-detritus <- CPOM
land-detritus <- terrestrial
water-plants <- Macrophytes
pond-snail <- Radix
simulium-vittatum <- Simulium
cricotopus <- Cricotopus
diamesa-zernyi <- Diamesa
eukiefferiella-claripennis <- claripennis
eukiefferiella-minor <- minor
micropsectra-atrofasciata <- Micropsectra
oligochaete-worms <- Oligochaeta
limnophora-riparia <- Limnophora
brown-trout <- Salmo
benthic-diatoms <- .''')
M('maputo-tide-pool-webs','F1P2','''
phytoplankton <- PhytoP
zooplankton <- Zoopl
goby <- Istigobius
blennies <- Antennablennius|Istiblennius
sphaeromatid-isopods <- Sphaerom
chthamalus-dentatus <- Chthamalus
sea-squirts <- Diplosoma|Aplidium
sea-cucumber <- Holothuria
zoanthid-and-ostracods <- Isaurus|Ostracoda
bryozoans <- Bryozoa
sponges <- Hymeniac|Haliclona
mussels <- Musculus|Septifer
bristle-worms <- Polychaeta
oligochaete-worms <- Oligoch
brittle-stars <- Ophiur
shore-crab <- Metopog
pen-shells-and-worm-snail <- Pinnidae|Dendropoma
keyhole-limpet <- Diodora
starfish <- Parvulastra
hermit-crab-and-snails <- Clibanarius|Rissoidae|Littorinidae
skeleton-shrimp <- Orthoprotella
thalessa-savignyi <- Thalessa
conus-tinianus <- Conus
anemonia-natalensis <- Anemonia
seaweeds <- .''')
M('sao-paulo-tide-pool-cgp3','CGP3','''
phytoplankton <- PhytoP
green-macroalgae <- Ulva|Caulerpa
brown-macroalgae <- Padina|Dictyota
acanthophora-spicifera <- Acanthoph
lithophyllum <- Lithoph
zooplankton <- Zoopl
copepods <- Copepoda
filter-feeding-bivalves <- Crassostrea|Barbatia
amphipods-and-tanaids <- Gammaridae|Tanaid
polychaetes <- Polych
nematodes <- Nematoda
hymeniacidon-heliophila <- Hymeniac
holothuria-grisea <- Holoth
ischnochiton-striolatus <- Ischnoch
tegula-viridula <- Tegula
morula-nodulosa <- Morula
bunodosoma-cangicum <- Bunodos
clibanarius-vittatus <- Clibanar
pagurus-sp <- Pagurus
shrimps <- Litopen|Palaemon|Alpheus
eurypanopeus-abreviatus <- Eurypan
swimming-crabs <- Callinec|Cronius
bathygobius-soporator <- Bathygob
odontesthes-argentinensis <- Odontest''')
M('lake-malawi','Lake Malawi','''
crocodiles <- [Cc]rocod
cormorants <- halacr|ormor
kampango <- Kampango
bombe <- Bombe
mcheni <- Mcheni
mpasa-and-sanjika <- Mpasa|Sanjika
nkunga <- Nkunga
mlamba <- Mlamba
samwamowa <- Samwa
matemba <- Matemba
ndunduma <- Ndund
nkholokolo <- Nkholo
utaka <- Utaka
mbuna <- Mbuna
chisawasawa <- Chisawa
kambuzi <- Kambuzi
usipa-larvae <- Usipa larvae
usipa <- Usipa
nchila <- Nchila
chambo-and-chilunguni <- Chambo|Chilung
lakeflies <- Chaoborus
nkhono <- Nkhono
zooplankton <- Zoopl
phytoplankton <- Phyto
detritus <- etritus''')
M('hardknott-gill-acid-stream-web','Hardknott Gill','''
leaf-litter <- CPOM
fine-detritus <- FPOM
baetis-mayflies <- Baetis
electrogena-mayfly <- Electrog
midge-larvae <- Chironomidae
hunting-midges <- Tanypod
leuctra-stonefly <- Leuctra
protonemura-silo <- Protonem|Silo
philopotamus-caddisfly <- Philopot
worms <- Oligoch
river-limpet <- Ancylus
elmis-beetle <- Elmis
limnius-beetle <- Limnius
gammarus <- Gammarus
crane-fly-larvae <- Tipulid
dance-fly-larvae <- Empid
net-spinning-caddisflies <- Diplectr|Hydropsy
chloroperla-stonefly <- Chlorop
siphonoperla-stonefly <- Siphonop
isoperla-stonefly <- Isoperla
perla-stonefly <- ^Perla
whirligig-beetles <- Gyrin
damselfly-larvae <- Calopt
brown-trout <- Salmo
diatoms <- .''')
exec(open(__file__.replace('gateway_pooled.py','gateway_maps2.py')).read()) if __import__('os').path.exists(__file__.replace('gateway_pooled.py','gateway_maps2.py')) else None
def mean_tl(nodes,edges,fix={}):
    prey=collections.defaultdict(set)
    for r,c in edges:
        if r!=c: prey[c].add(r)
    t={n:fix.get(n,1.) for n in nodes}
    for _ in range(1500):
        for n in nodes:
            if prey[n]: t[n]=1+sum(t[p] for p in prey[n])/len(prey[n])
    return t
for w in sys.argv[2:] or MAPS:
    f,rules=MAPS[w];W=web(w);ids={n['id']:n for n in W['nodes']};m={}
    for g in F[f]:
        s=N[g][1]+'|'+N[g][4];m[g]=next((n for n,r in rules if re.search(r,s)),None)
    un=[N[g][1] for g in m if not m[g]];used=set(m.values());bad=[n for n,_ in rules if n not in ids]
    P=collections.Counter();selfs=intra=0
    for c,r in E[f]:
        if c==r: selfs+=1
        elif m[c]==m[r]: intra+=1
        else: P[(str(m[r]),str(m[c]))]+=1
    e={(x['prey'],x['predator']) for x in W['edges']}
    print(f"## {w} <- {f}: source {len(F[f])}/{len(E[f])} self {selfs} intra {intra} pooled {len(P)} web {len(e)} | missing {sorted(set(P)-e)} extra {sorted(e-set(P))} | unmapped {un} empty-nodes {[n for n in ids if n not in used]} bad-rule {bad}")
    fix={n:ids[n]['trophicLevel'] for n in ids if not any(b==n for a,b in e)}
    t=mean_tl(list(ids),e,fix);src=mean_tl(F[f],{(r,c) for c,r in E[f]},{g:fix.get(m[g],1.) for g in F[f] if m[g]})
    ps={n:sum(src[g] for g in m if m[g]==n)/max(1,sum(1 for g in m if m[g]==n)) for n in ids}
    off=[(n,ids[n]['trophicLevel'],round(t[n],2),round(ps[n],2)) for n in ids if min(abs(ids[n]['trophicLevel']-t[n]),abs(ids[n]['trophicLevel']-ps[n]))>.011]
    print('   TL off (web, from pooled links, mean of source nodes):',off)
