"""atlantic-rainforest-streams from Zenodo 11242668. usage: GUT.xlsx LIT.xlsx"""
import sys,collections;sys.path.insert(0,__file__.rsplit('/',1)[0])
from xl import sheets;from matrix_lib import web
G=sheets(sys.argv[1])['Original data'];L=sheets(sys.argv[2])['For_Ecodiet']
P={}
def s(n,l):
    for x in l.split(): P[x.lower()]=n
s('biofilm','biofilm algae');s('moss','moss');s('leaf-litter','leaf leaves vegetable_material arecales**_seeds')
s('simuliids-other-diptera','simuliidae ceratopogonidae tipulidae diptera_pupa diptera_muscidae diptera_dixidae diptera_tipulidae diptera_ceratopogonidae')
s('ept-grazers','baetidae campsurus farrodes leptohyphes leptophlebiidae_spa miroculis gripopteryx ephemeroptera_euthiplocydae_campilocia plecoptera_gripopterygidae_gripopteryx')
s('aquatic-beetles','heterelmis hexacylloepus macrelmis neoelmis psephenus coleoptera_elmidae coleoptera_psephenidae coleoptera_scirtidae')
s('chironomids','chironomidae diptera_chironomidae')
s('terrestrial-invertebrates','terrestrial_invertebrates terrestrial_invertebrate hymenoptera_formicidae terrestrial_winged_hymenoptera terrestrial_coleoptera terrestrial_lepidoptera terrestrial_diptera_chironomidae thysanoptera blattodea araneae lepidoptera_pyralidae')
s('tadpoles','tadpole');s('molluscs-worms','snail_spa oligochaeta_spa planaria gastropoda isopoda')
s('caddisfly-larvae','blepharopus cernotina chimarra cyrnellus helicopsyche hydrobiosidae hydropsychidae_spa hydroptilidae leptoceridae leptonema macronema phylloicus smicridea synoestropsis')
s('predatory-stoneflies','anacroneuria kempnyia macrogynoplax');s('macrobrachium','macrobrachium decapoda_palaemonidae_macrobrachium')
s('crabs','crab');s('terrestrial-invertebrates','blattaria');s('predatory-odonata-megaloptera','megaloptera');s('water-bugs','belostomatidae corixidae veliidae_spa')
s('other-small-fish','mimagoniates_lateralis phalloceros schizolecis_guntheri small_fish_characidium_spp')
s('predatory-odonata-megaloptera','argia heteragrion libellulidae gomphidae corydalus corydalidae')
for f in 'acentronichthys_leptos mimagoniates_microlepis gymnotus_pantherinus deuterodon_iguape hollandichthys_multifasciatus rhamdia_quelen characidium_lanei hoplias_malabaricus'.split(): P[f]=f.replace('_','-')
def m(x):
    k=x.strip().lower().replace(' ','_')
    if k.startswith('trichoptera'): return 'caddisfly-larvae'
    if k.startswith('odonata'): return 'predatory-odonata-megaloptera'
    return P.get(k)
C=dict(Al='acentronichthys-leptos',Mm='mimagoniates-microlepis',Gp='gymnotus-pantherinus',Di='deuterodon-iguape',Hm='hollandichthys-multifasciatus',Rq='rhamdia-quelen',Cl='characidium-lanei')
h=G[0];cols=[i for i,c in enumerate(h) if i>4 and c and not c.startswith('Sum')];rows=[r for r in G[1:] if len(r)>1 and r[1]]
pairs={(r[1],h[i]) for r in rows for i in cols if i<len(r) and r[i] not in('','0','NA') and float(r[i])>0}
print('fish',len(rows),collections.Counter(r[1] for r in rows),'cols',len(cols),'pairs',len(pairs))
g=set();skip=collections.Counter()
for a,b in pairs:
    p,q=m(b),C.get(a)
    if p and q: g.add((p,q))
    else: skip[(a if not q else '')+'|'+(b if not p else '')]+=1
lp={(r[0],r[1]) for r in L[1:] if len(r)>1 and r[0]};nm={x for x in lp if x[1] not in('NA','')}
print('lit pairs',len(lp),'named',len(nm));l=collections.defaultdict(list);u=set()
for a,b in nm:
    q,p=m(a),m(b)
    if p and q:
        if p!=q: l[p,q].append((a,b))
    else: u.add((a,b))
print('gut skipped',dict(skip));print('lit unmapped',u)
W={(e['prey'],e['predator']) for e in web('atlantic-rainforest-streams')['edges']};S=g|set(l)
print('gut',len(g),'lit',len(l),'both',len(g&set(l)),'union',len(S),'web',len(W));print('missing',S-W);print('extra',W-S)
print('terr. inverts eat:',[v for k,v in l.items() if k[1]=='terrestrial-invertebrates'])
