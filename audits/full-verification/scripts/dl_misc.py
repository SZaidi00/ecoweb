"""Barra del Chuy (Lercari 2010 suppl. Table S4), Angola (Web of Life FW_003 + biomass from note), Bahia Malaga."""
import sys,json
from autopool import *
from docx_tables import load
S=sys.argv[1]
F={4:'olivella-snail',5:'buccinanops-snail',10:'euzonus-bloodworm',11:'hemipodus-worm',12:'scolelepis-worm',21:'detritus'}
t=[r for k,r in load(S+'/dl/conv/barra.docx') if k=='t']
for i,name in((1,'S2 input'),(2,'S4 balanced')):
    R=t[i];h=R[0];D={};N={}
    for r in R[1:]:
        if not r[0].strip().isdigit(): print(r[:8]);continue
        g=int(r[0]);N[g]=r[1].strip()
        for c,v in zip(h[2:],r[2:]):
            if val(v): D.setdefault(int(c),{})[g]=val(v)
    imp=[r for r in R if 'mport' in ' '.join(r[:2])][0]
    print(name,{c:round(sum(d.values()),3) for c,d in sorted(D.items())},'import',{c:v for c,v in zip(h[2:],imp[2:]) if v.strip()});print(N)
    M=automap('barra-del-chuy-sandy-beach-ecopath',N,F);D={c:{p:v for p,v in d.items() if p!=21} for c,d in D.items()};compare('barra-del-chuy-sandy-beach-ecopath',D,M,tol=6e-4)

J=json.load(open(S+'/dl/angola'));D={}
for r in J: D.setdefault(r['species2'],{})[r['species1']]=float(r['connection_strength'])
names=sorted({r['species1'] for r in J}|{r['species2'] for r in J});print(len(names),names,{c:round(sum(d.values()),3) for c,d in D.items() if abs(sum(d.values())-1)>.002},len(J))
from emf_text import texts
import re,collections
# --- White River: Table S4 Sphagnum fen control
o,_=texts(S+'/dl/x2/word/media/image4.emf');hdr=[(t,x) for x,y,t,b in o if 60<y<70];cols=[((b[0]+b[2])/2,t) for x,y,t,b in o if 60<y<70]
rows_=collections.defaultdict(dict);lab={}
for x,y,t,b in o:
    if y<70: continue
    if re.match(r'^-?\d',t):
        c=min(cols,key=lambda c:abs(c[0]-b[2]+0));rows_[y][min(cols,key=lambda c:abs(c[0]+18-b[2]))[1]]=float(t)
    else: lab[y]=t
print('white river columns',[c[1] for c in cols],len(lab),{len(v) for v in rows_.values()})
D={lab[y]:{k:v for k,v in r.items() if v>0} for y,r in rows_.items() if y in lab};D={c:{k:v/sum(d.values()) for k,v in d.items()} for c,d in D.items() if d}
print({c:len(d) for c,d in D.items()});print([(n['id'],n['displayName']) for n in web('white-river-peatland-soils')['nodes']])
json.dump(D,open('/tmp/wr.json','w'))
# --- Baia da Onca
G=[]
for k in(1,):
    o,_=texts(S+f'/dl/x1/word/media/image{k}.emf');print(k,sorted({t for x,y,t,b in o if not re.match(r'^[\d.,]+$',t)}))
"""
"""
wr=[n['id'] for n in web('white-river-peatland-soils')['nodes']]
compare('white-river-peatland-soils',D,dict(zip([c[1] for c in cols],wr)),tol=2e-6)
hx={int(t):b[2] for x,y,t,b in o if y<50 and t.isdigit()};R=collections.defaultdict(list)
for x,y,t,b in o: R[y].append((b[0],b[2],t))
D={};N={};g=None
for y,r in sorted(R.items()):
    r.sort()
    if y<50: continue
    if len(r)==1 and r[0][2].isdigit(): g=int(r[0][2]);continue
    if r[0][2] in('SOMA','Import') or g is None or g>39: continue
    N[g]=r[0][2]
    for a,b,t in r[1:]:
        c=min(hx,key=lambda c:abs(hx[c]-b));v=float(t.replace(',','.'))
        if abs(hx[c]-b)<30: D.setdefault(c,{})[g]=v
        else: print('off',g,t)
print(N);print({c:round(sum(d.values()),3) for c,d in sorted(D.items())},sum(map(len,D.values())))
P={'phytoplankton':[1],'detritus':[39],'zooplankton':[5],'aquatic-insects':[6],'terrestrial-insects':[7],'loricariid-catfishes':[9,14,18,32],'curimatid-detritivores':[15,19,34,35],'herbivorous-detritivorous-fishes':[13,21],'schizodon-borellii':[8],'hypophthalmus-edentatus':[25],'cichlid-omnivores':[11,30],'tetragonopterus-argenteus':[10],'omnivorous-characins':[17,36,38],'invertivorous-catfishes':[20,31,37],'trachydoras-paraguayensis':[27],'roeboides-spp':[33],'medium-piscivores':[22,23,24,26],'pseudoplatystoma-reticulatum':[12],'pseudoplatystoma-corruscans':[16],'hoplias-malabaricus':[28],'piranhas-serrasalmus':[29],'birds':[4],'caimans':[3],'mammals':[2]}
M={g:k for k,v in P.items() for g in v};print('groups used',len(M));print({k:[N.get(g) for g in v] for k,v in P.items()})
compare('baia-da-onca',D,M,tol=6e-4)
# --- Angola
D={};
for r in J: D.setdefault(r['species2'],{})[r['species1']]=float(r['connection_strength'])
A={'Ariidae':'sea-catfishes','Aristeu varidens':'penaeoid-shrimps','Cephalopodes':'cephalopods','Condrichtis':'sharks-rays','Demersal fish':'demersal-fish','Dentex':'dentex','Detritus':'detritus','Haemulidae':'groupers-grunts','Large Zoo':'large-zooplankton','Large pelagics':'large-pelagics','Macrobenthos':'macrobenthos','Marine birds':'seabirds','Marine mammals':'marine-mammals','Merluccius':'merluccius-hakes','Mesopelagics':'mesopelagics-model-group','Middlebenthos':'mesobenthos','Miscelaneous':'miscellaneous-demersals','Parapenaeus longirostris':'penaeoid-shrimps','Penaeus':'penaeoid-shrimps','Phytoplankton':'phytoplankton','Polynemidae':'threadfins','Pseudotolithus':'pseudotolithus-croakers','Sardinella':'sardinellas','Sciaenidae':'sciaenid-croakers','Serranidae':'groupers-grunts','Small Zoo':'small-zooplankton','Small pelagics':'small-pelagics','Trachurus':'horse-mackerels'}
q=collections.defaultdict(lambda:1);q.update({'Serranidae':.1975,'Haemulidae':.198})
compare('angola-shelf',D,A,q=q,tol=6e-4)
