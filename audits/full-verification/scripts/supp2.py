"""Apalachicola, Madeira (xlsx), Gabes, Tapajos (docx): publisher supplements."""
import sys,openpyxl,re
from matrix_lib import *
from docx_tables import load
S=sys.argv[1]+'/dl2/'
def num_(v):
    if v is None: return 0
    if isinstance(v,(int,float)): return float(v)
    v=str(v).strip().replace(',','.')
    try: return float(v)
    except ValueError: return 0
def show(w,D,skip=()):
    D={c:{p:v for p,v in d.items() if v and p not in skip} for c,d in D.items()}
    print(w,'cells',sum(map(len,D.values())),'sums off:',{c:round(sum(d.values()),3) for c,d in D.items() if abs(sum(d.values())-1)>.011});return D
def expand(t): return {int(g) if g.isdigit() else g:k for k,v in t.items() for g in v.split(',')}
def tls(w,D,M,imp={}):
    pass
if len(sys.argv)>2: which=sys.argv[2:]
else: which=['apa','mad','gab','tap']
if 'apa' in which:
    s=openpyxl.load_workbook(S+'apalachicola-mmc1.xlsx',data_only=True)['Appendix A'];R=[[c.value for c in r] for r in s.iter_rows(min_row=1,max_row=62)]
    H={i:c.strip() for i,c in enumerate(R[1]) if c and i>1};D={h:{} for h in H.values()}
    for r in R[3:]:
        p=(r[0] or '').strip()
        if not p or p in('Sum','(1 - Sum)','Import'): 
            if p: print(p,[(H[i],round(num_(r[i]),3)) for i in H if num_(r[i])][:4]);
            continue
        for i,h in H.items(): D[h][p]=num_(r[i])
    D=show('apalachicola',D)
    M={'Large coastal sharks':'sharks','Small coastal sharks':'sharks','Dolphins':'dolphins','Seabirds':'seabirds','Atlantic Stingray':'catfish-kingfish-stingray','Ariid Catfish':'catfish-kingfish-stingray','Southern Kingfish':'catfish-kingfish-stingray','Snapper':'seatrout-snapper-flounders','Spotted Seatrout':'seatrout-snapper-flounders','Flounders':'seatrout-snapper-flounders','Inshore Lizardfish':'seatrout-snapper-flounders','Juvenile Red Drum':'red-drum','Adult Red Drum':'red-drum','Juvenile Sand Seatrout':'sand-seatrout','Adult Sand Seatrout':'sand-seatrout','Juvenile Silver Perch':'silver-perch','Adult Silver Perch':'silver-perch','Juvenile Menhaden':'menhaden','Adult Menhaden':'menhaden','White Mullet':'mullets','Juvenile Striped Mullet':'mullets','Adult Striped Mullet':'mullets','Oysters':'oysters','Zoobenthos':'zoobenthos','Commerical shrimps':'shrimps','Blue crab':'blue-crab','Macrozooplankton':'macrozooplankton','Microzooplankton':'microzooplankton','Seagrass':'seagrass','Phytoplankton':'phytoplankton','Detritus':'detritus','Silversides':'sardines-silversides','Atlantic Thread Herring':'sardines-silversides'}
    for h in list(H.values()):
        for k,n in(('Anchovy','anchovies'),('Sardine','sardines-silversides'),('Spot','spot-croaker'),('Croaker','spot-croaker'),('Pinfish','pinfish-pigfish'),('Pigfish','pinfish-pigfish')):
            if h not in M and h.endswith(k): M[h]=n
    for h in('Mojarra','Darter Goby','Rainwater Killifish','Atlantic Bumper'): M[h]='small-marsh-fish'
    compare('apalachicola-bay-ewe',D,M,tol=6e-4)
if 'mad' in which:
    s=openpyxl.load_workbook(S+'madeira-mmc1.xlsx',data_only=True)['TableS2'];R=[[c.value for c in r] for r in s.iter_rows()];D={}
    for r in R[2:]:
        p=int(r[0].split('.')[0])
        for h,v in zip(R[1][1:],r[1:]): D.setdefault(h,{})[p]=num_(v)
    D=show('madeira',D)
    M=expand({'baleen-whales':'1','sperm-beaked-whales':'2,3','dolphins':'4','monk-seal':'5','seabirds':'6,7,8','loggerhead-turtle':'9','pelagic-sharks':'10','deep-sea-sharks':'11','tunas-marlins':'13,14,15,16,17','mackerels':'18,19','small-pelagic-fish':'20,21','reef-fish':'23,24,25','bottom-fish':'12,22,26,27,28,29','black-scabbardfish':'30','lanternfish':'31,32','deep-fish':'33,34,35','squids':'36,37,38','crabs-shrimps':'39,40','bottom-invertebrates':'41,43,44,46','large-zooplankton':'42,47','jellyfish':'45','small-zooplankton':'48','macroalgae':'49','phytoplankton':'50','detritus':'51'})
    compare('madeira-oceanic-ewe',D,M,tol=6e-4)
    M2=dict(M);M2[25]='bottom-fish';compare('madeira-oceanic-ewe',D,M2,tol=6e-4)
if 'gab' in which:
    g=[r for k,r in load(S+'gabes-mmc1.docx') if k=='t'][1];D={}
    for r in g[1:]:
        if not r[0].isdigit(): continue
        for h,v in zip(g[0][2:],r[2:]): D.setdefault(int(h),{})[int(r[0])]=num_(v)
    print('import',{c:d[42] for c,d in D.items() if d.get(42)});D=show('gabes',D,(42,))
    M=expand({'phytoplankton':'1','seaweeds-seagrass':'2,3','small-zooplankton':'4','krill-mysids':'5','forams-sponges':'6,7','bristle-worms':'8','amphipods-isopods':'9','echinoderms':'10','molluscs':'11','crabs-mantis-shrimp':'12,15','octopus-cuttlefish-squid':'13,14','shrimps':'16,17,18','horse-mackerel':'19','small-schooling-fish':'20,21,22','picarels-bogue':'23,24','seabreams-goatfish':'25,26,27,29','piscivorous-fish':'28','gurnards-seabasses':'30,31','rays':'32,33','sharks':'34','tunas':'35,37','hake-mackerel-bluefish':'36','bottlenose-dolphin':'38','seabirds':'39','detritus':'40,41'})
    compare('gulf-of-gabes-ecopath',D,M,tol=6e-4)
if 'tap' in which:
    g=[r for k,r in load(S+'tapajos.docx') if k=='t'][3];D={}
    for r in g[1:]:
        if not r[0].isdigit() or int(r[0])>36: continue
        for h,v in zip(g[0][2:],r[2:]): D.setdefault(int(h),{})[int(r[0])]=num_(v)
    print('import',{c:d[36] for c,d in D.items() if d.get(36)});D=show('tapajos',D,(36,))
    M=expand({'river-dolphins':'1','otters':'2','turtles':'3','other-piscivorous-fish':'4','other-invertivorous-fish':'5,13','other-frugivorous-fish':'6','other-algivorous-detritivorous-fish':'7,27','arapaima':'8','giant-catfishes':'9,10','pellona':'11','cichla':'12','plagioscion':'14','tambaqui':'15','small-cichlid-omnivores':'16,17,18,19,22','small-characin-omnivores':'20,23,24,25,26','pacu':'21','jaraqui':'28','terrestrial-invertebrates':'29','aquatic-invertebrates':'30','zooplankton':'31','floodplain-forest':'32','periphyton':'33','phytoplankton':'34','detritus':'35'})
    compare('tapajos-river',D,M,tol=1.1e-3)
