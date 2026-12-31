"""Hill et al. 2012, Tables 3, 4a, 4b, 6 (base model)."""
import re,sys,subprocess
from matrix_lib import *
S=sys.argv[1]
def lay(p): return subprocess.run(['pdftotext','-layout','-f',str(p),'-l',str(p),S+'/dl/sg.pdf','-'],capture_output=True,text=True).stdout.replace('‐','-').split('\n')
def mat(pages):
    D={};cols=None
    for l in sum([lay(p) for p in pages],[]):
        if l.startswith('Prey \\'): cols=[((m.start()+m.end())/2,m[0]) for m in re.finditer(r'[A-Z]{3}\d?|EIM\d',l)];continue
        m=re.match(r'\s*([A-Z]{3}\d?|EIM\d|Detritus|Import)\b',l)
        if not cols or not m: continue
        for v in re.finditer(r'\d\.\dE[+-]\d\d',l):
            c=min(cols,key=lambda c:abs(c[0]-(v.start()+v.end())/2));D.setdefault(c[1],{})[m[1]]=float(v[0])
            pass
    return D
D=mat((49,50));D.update(mat((51,)))
q={};TL={}
for l in lay(48):
    m=re.match(r'\s*([A-Z]{3})\s+(.*)',l)
    if m:
        v=re.findall(r'\d\.\dE[+-]\d\d',l)
        if len(v)>=9: q[m[1]]=float(v[1])*float(v[-1])
print(len(q),{c:round(sum(d.values()),3) for c,d in D.items()},sum(map(len,D.values())))
for p in(53,54):
    for l in lay(p):
        m=re.match(r'\s*([A-Z]{3}|EIM\d)\s+(\d\.\d\d)\s+(\d\.\d\d)',l)
        if m: TL[m[1]]=float(m[3])
M=dict(MTW='toothed-whales',MBW='baleen-whales',MFS='antarctic-fur-seal',MES='southern-elephant-seal',MLS='leopard-seal',BKP='king-penguin',BGP='gentoo-penguin',BMP='macaroni-and-chinstrap-penguins',BCP='macaroni-and-chinstrap-penguins',BBA='albatrosses',BGA='albatrosses',BPB='hunting-and-scavenging-birds',BDF='other-flying-seabirds',FAM='mackerel-icefish',FOI='other-icefishes',FJT='other-shelf-fishes',FRO='other-shelf-fishes',FOS='other-shelf-fishes',FRA='other-shelf-fishes',FPE='open-water-fishes',ICE='squid',IBE='bottom-animals',ZKR='antarctic-krill',ZCA='meat-eating-zooplankton',ZHE='plant-eating-zooplankton',ZCO='copepods',ZSA='salps',ZHT='microscopic-animals-and-bacteria',PBA='microscopic-animals-and-bacteria',PHY='phytoplankton',Detritus='detritus')
off={c:round(sum(v for p,v in d.items() if p.startswith('EIM') or p=='Import'),3) for c,d in D.items()};print('outside food',{c:v for c,v in off.items() if v})
D={c:{p:v for p,v in d.items() if v>0 and p in M} for c,d in D.items() if c in M}
compare('south-georgia-krill-foodweb',D,M,q=q,tol=6e-4,tl=TL)
W=web('south-georgia-krill-foodweb');mem={}
for g,n in M.items(): mem.setdefault(n,[]).append(g)
for n in W['nodes']:
    g=[x for x in mem[n['id']] if x in q and x in TL]
    if g and all(q[x] for x in g):
        t=sum(q[x]*TL[x] for x in g)/sum(q[x] for x in g)
        if abs(t-n['trophicLevel'])>.011: print('TL',n['id'],n['trophicLevel'],round(t,3),[(x,TL[x]) for x in g])
