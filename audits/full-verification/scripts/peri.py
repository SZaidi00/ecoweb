"""peri-lake-coastal-web: Appendix S2, January. usage: ECE3-7-4534-s002.xlsx"""
import sys,openpyxl,collections;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import web
R=[r for r in list(openpyxl.load_workbook(sys.argv[1],data_only=True).active.iter_rows(values_only=True))[1:] if r[2]=='jan']
L={(r[1],r[0]):r[3] for r in R};S={x for l in L for x in l}
G={}
for n,l in {'trahiras':'Hoplias_lacerdae Hoplias_malabaricus','fat-snook':'Centropomus_parallelus','south-american-catfish':'Rhamdia_quelen','pearl-cichlid':'Geophagus_brasiliensis','sabretooth-anchovy':'Lycengraulis_grossidens','marine-silverside':'Odontesthes_argentinensis','river-plate-sprat':'Platanichthys_platana','luetkeni-tetra':'Hyphessobrycon_luetkeni','sand-goby':'Awaous_tajasica','redbreast-tilapia':'Tilapia_rendali',
'dragonfly-and-damselfly-larvae':'Aeshnidae Aphylla_sp Coenagrionidae Hetaerina_sp Libellulidae Phyllocycla_sp Progomphus_sp Tauriphila_sp','caddisfly-larvae':'Cyrnellus_sp Macronema_sp Smicridea_sp Oecetis_sp Odontoceridae','leeches':'Hirudinea','water-mites':'Hidracarina','phantom-midge-larvae':'Chaoborus_sp','hunting-midge-larvae':'Ablabesmyia_sp Caladomyia_ortoni Coelotanypus_sp Djalmabatista_sp Fittkauimyia_sp Labrundinia_sp',
'grazing-midge-larvae':'Chironomus_riparius Cryptochironomus_sp Endotribelos_sp Goeldchironomus_maculatus Lopescladius_sp Nilothauma_sp Pelomus_psamorphilos Polypedilum_sp Polypedilum_sp_2 Stempellina_sp Stenochironomus_sp','small-bottom-animals':'Limnodrilus_hoffmeisteri Limnodrilus_sp Oligochaeta Nematoda Cytheridella_ilosvayi Stenocypris_major Tanaidacea Elmidae','snails-and-mussels':'Gastropoda Bivalve','rotifers-and-water-fleas':'Asplanchna_sp Brachionus_angularis Brachionus_calyciflorus Collotheca_sp Filinia_longiseta Polyarthra_libera Trichocerca_capucina Rotifera_eggs Bosmina_freyi','young-copepods':'Copepoda_larvae Nauplio','bottom-diatoms':'Benthonic_diatoms','water-plants':'Macrophyte','dead-matter-and-microbes':'CPOM FPOM Fungal_hyphae Bacterial_biofilm'}.items():
    for x in l.split(): G[x]=n
print('not in list',set(G)-S);al=[x for x in S if x not in G];print('algae',len(al),al)
for x in al: G[x]='drifting-algae'
A={(G[a],G[b]) for a,b in L if G[a]!=G[b]};W=web('peri-lake-coastal-web');E={(e['prey'],e['predator']) for e in W['edges']}
print('source nodes',len(S),'links',len(L),collections.Counter(L.values()),'within',sum(G[a]==G[b] for a,b in L),'self',sum(a==b for a,b in L),'pooled',len(A),'web',len(E),'missing',A-E,'extra',E-A)
o=collections.defaultdict(collections.Counter)
for (a,b),v in L.items(): o[G[b]][v]+=1
print({k:dict(v) for k,v in o.items()})
def tl(L,basal):
    D=collections.defaultdict(set);t={}
    for a,b in L: D[b].add(a);t[a]=t[b]=1.
    for x in t:
        if x not in D: t[x]=basal(x)
    for _ in range(3000):
        for b in D: t[b]=1+sum(t[a] for a in D[b])/len(D[b])
    return t
an={'Copepoda_larvae','Nauplio','Rotifera_eggs'}
s=tl(L,lambda x:2. if x in an else 1.);n1=tl(E,lambda x:2. if x=='young-copepods' else 1.);sx=tl([(a,b) for a,b in L if a!=b],lambda x:2. if x in an else 1.)
for n in W['nodes']:
    m=[x for x in G if G[x]==n['id']];print(n['id'],n['trophicLevel'],'species-mean',round(sum(s[x] for x in m)/len(m),2),'no-self',round(sum(sx[x] for x in m)/len(m),2),'drawn',round(n1[n['id']],2))
