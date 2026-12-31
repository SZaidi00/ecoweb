"""Hudson Bay: diets printed as sentences in supplement S.1 -> matrix -> pooled web."""
import sys,re
from pdf_matrix import words,rows
from matrix_lib import *
f=sys.argv[1]+'/dl2/hudson-mmc1.pdf'
T={};cur=0;x0=None;on=False
for p in range(1,14):
    refx=None;on_=on
    for y,r in rows(words(f,p),3):
        t=[q[4] for q in r]
        if any(re.match(r'^(Biomass|Production|Consumption|P/Q|Fishing)$',q[4]) and q[0]<250 for q in r[:2]): on=False
        k=[i for i,q in enumerate(r) if q[4]=='Diet' and q[0]<260]
        if k and len(r)>k[0]+1: on=True;cur+=1;x0=r[k[0]+1][0]-3
        elif on and r[0][0]<x0-30: on=False
        if on:
            c=[q for q in r if q[0]>=x0-1];out=[c[0]] if c else []
            for a,b in zip(c,c[1:]):
                if b[0]-a[2]>7 or (b[0]>x0+185 and re.match(r'^\(?[A-Z]',b[4]) and b[4] not in('N','S','EHB','WHB','JB','Atlantic','Arctic','Salmon,','Marine','Fish,')): break
                out.append(b)
            if len(out)<len(c) and re.match(r'^\d+%$',c[len(out)][4]) and c[len(out)][0]<x0+200: out=[q for q in c if q[0]<x0+215]  # justified line with wide gaps
            T.setdefault(cur,[]).append(' '.join(q[4] for q in out))
N={g:re.sub(r'\bother be\b','',re.sub(r'- (?=[a-z])','',' '.join(l))) for g,l in T.items()}
K=[(r'whb bel|1% ehb','x')]
G=[('polar bear',None),('narwhal',5),('bowhead',6),('n walrus',7),('s walrus',8),('bearded seal',9),('harbou?r seal',10),('ringed seal',11),('harp seal',12),('ehb belu',13),('whb belu',14),('jb belu',15),('seabird',16),('arctic char',17),('atlantic salmon',18),('gadiform',19),('sculpin',20),('zo[ar]+cid',20),('capelin',21),('sandlance',22),('sharks',23),('other marine fish',24),('brackish fish',25),('cephalopod',26),('macro-? ?zooplankton',27),('eu-?phausiid',28),('copepod',29),('other meso-? ?zoo',31),('micro-? ?zoo',32),('crusta',30),('marine worm',33),('echino',34),('bivalve',35),('other benthos',36),('(primary|pelagic) produc',37),('ice algae',38),('ice detritus',39),('pelagic detritus',40)]
D={}
N.pop(None,None)
for g in sorted(N):
    s=N[g].lower();d={}
    s=s.replace('6% walrus (3% each n and s walrus)','3% n walrus, 3% s walrus').replace('22% beluga (1% ehb, 16% whb, 5% jb)','1% ehb belugas, 16% whb belugas, 5% jb belugas').replace('1% each echinoderms and bivalves','1% echinoderms, 1% bivalves')
    for v,n in re.findall(r'([\d.]+)% ([^%]*?)(?=,|\band\b (?=[\d.])|\s[\d.]+%|$|\.)',s):
        k=[i for a,i in G if re.search(a,n)]
        if 'polar bear' in n: k=[g]
        if not k: print('??',g,v,n);continue
        d[k[0]]=d.get(k[0],0)+float(v)/100
    D[g]=d
    if abs(sum(d.values())-1)>1e-6: print('SUM',g,round(sum(d.values()),4),N[g])
print('groups',sorted(D))
def expand(t): return {int(g):k for k,v in t.items() for g in v.split(',')}
W=web('hudson-bay');print([(n['id'],n['displayName'],n.get('trophicLevel')) for n in W['nodes']])
M=expand({'polar-bears':'1,2,3','killer-whale':'4','narwhal':'5','bowhead':'6','walrus':'7,8','bearded-seal':'9','harbour-seal':'10','ringed-seal':'11','harp-seal':'12','beluga':'13,14,15','seabirds':'16','salmonids':'17,18','gadiformes':'19','bottom-shore-fishes':'20,23,24,25','capelin-sandlance':'21,22','cephalopods':'26','other-zooplankton':'27,31,32','euphausiids':'28','copepods':'29','crustaceans':'30','other-benthos':'33,34,36','bivalves':'35','phytoplankton':'37','ice-algae':'38','detritus':'39,40'})
compare('hudson-bay',D,M,tol=6e-4)
