"""Rebuild webs whose diet matrix sits in a journal supplement. usage: supp_webs.py SUPDIR FUNC..."""
import sys,csv,re,subprocess
sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import *
def falkland(S):
    rows=list(csv.reader(open(S+'/falkland/sup001.csv',encoding='utf-8-sig')));H=rows[0][2:]
    al={'baleen whales':'baleen-whales','benthic crustaceans':'lobster-krill','blue whiting':'hoki-blue-whiting','dogfish':'dogfish-skates','flounder':'bottom-fish','grenadier':'hoki-blue-whiting','hake austral':'hakes','hake common':'hakes','hoki':'hoki-blue-whiting','i. argentinus':'argentine-shortfin-squid','jellyfish':'jellyfish','kelp':'kelp','kingclip':'kingclip-red-cod-toothfish','large demersal fish':'bottom-fish','large zoobenthos':'corals-sponges','d. gahi asc':'patagonian-squid','d. gahi ssc':'patagonian-squid','myctophidae':'lanternfish','octopods':'other-squid-octopus','pelagic fish':'small-pelagic-fish','penguins':'penguins','phytoplankton':'phytoplankton','red cod':'kingclip-red-cod-toothfish','rock cod':'rock-cod','seabirds':'seabirds','seals and sea lion':'seals-sea-lions','sharks':'porbeagle','skates':'dogfish-skates','small demersal fish':'bottom-fish','small zoobenthos':'small-zoobenthos','squid':'other-squid-octopus','toothed whales and dolphins':'toothed-whales','toothfish juv':'kingclip-red-cod-toothfish','zooplankton':'zooplankton','detritus':'detritus'}
    D={h.strip().lower():{} for h in H}
    for r in rows[2:]:
        p=r[1].strip().lower()
        if p not in al: continue
        for h,v in zip(H,r[2:]):
            if num(v): D[h.strip().lower()][p]=num(v)/100
    # Table 4 (image) B and Q/B
    BQ={'blue whiting':(.01,2.7),'hoki':(.31,2.3),'grenadier':(.02,2.8),'dogfish':(.05,3.7),'skates':(.07,2.1),'flounder':(.0025,3.1),'large demersal fish':(.14,2.7),'small demersal fish':(.39,6.5),'hake austral':(.0025,1.8),'hake common':(1.18,2.3),'d. gahi asc':(.18,11),'d. gahi ssc':(.34,11),'octopods':(.04,5),'squid':(.07,10),'kingclip':(.05,1.6),'red cod':(.11,2.9),'toothfish juv':(.005,1.)}
    q={k:1 for k in D};q.update({k:a*b for k,(a,b) in BQ.items()})
    compare('falkland-shelf-squid-ewe',D,al,q,tol=6e-5)
def kerguelen(S):
    t=subprocess.run(['pdftotext','-layout',S+'/kerguelen/ds1.pdf','-'],capture_output=True,text=True).stdout
    a=t[t.index('Table A2: Diet'):];D={};names={}
    for l in a.splitlines():
        m=re.match(r'\s*(\d+)\s+([A-Za-z\- ]+?)\s{2,}([\d.\s]+)$',l)
        if m and int(m[1])<=28 and int(m[1]) not in names:
            v=m[3].split();names[int(m[1])]=m[2]
            assert len(v)==24,(l,len(v))
            for c,x in enumerate(v,1):
                if float(x): D.setdefault(c,{})[int(m[1])]=float(x)
    assert len(names)==28
    M=dict(enumerate('baleen-whales killer-whales toothed-whales-dolphins sperm-whale antarctic-fur-seal southern-elephant-seal penguins albatrosses other-seabirds cephalopods patagonian-toothfish patagonian-toothfish mackerel-icefish myctophids mesopelagic-fish mesopelagic-fish other-demersal-fish deep-sea-demersal-fish krill other-macrozooplankton mesozooplankton microzooplankton zoobenthos bacteria phytoplankton macroalgae detritus detritus'.split(),1))
    q={i:1 for i in D};q.update({11:.61*2,12:.195*1.02,15:2.9*6.1,16:1.5*2.39})
    print(names);compare('kerguelen-plateau',D,M,q,tol=6e-5)
from docx_tables import load
def dtab(f,k): return [b for a,b in load(f) if a=='t'][k-1]
def html_bq(S,w,k,b,q,skip):
    sys.path.insert(0,S+'/..')
    from htab import tables
    o={};t={}
    for r in tables(f'{S}/../src/{w}/src')[k]:
        if len(r)>q and r[skip].strip():
            x,y=num(r[b]),num(r[q])
            if x is not None and y: o[r[0] if skip else r[0].strip()]=x*y
            t[r[0].strip()]=num(r[b-1])
    return o,t
def pagasitikos(S):
    R=dtab(S+'/pagasitikos-gulf-ecopath/0-Table_1.docx',3);H=R[0][2:]
    n='phytoplankton zooplankton small-crustaceans bristle-worms crabs-shrimps-norway-lobster crabs-shrimps-norway-lobster crabs-shrimps-norway-lobster other-bottom-invertebrates octopus-cuttlefish-squid octopus-cuttlefish-squid red-mullets anglerfish flatfish other-codlike-fish european-hake other-bottom-fish other-bottom-fish other-bottom-fish picarels-bogue sharks-rays anchovy sardine mackerels mackerels other-small-surface-fish larger-surface-fish loggerhead-turtle seabirds dolphins discards detritus'.split()
    M={str(i):x for i,x in enumerate(n,1)};D={h:{} for h in H}
    for r in R[1:]:
        if r[0]:
            for h,v in zip(H,r[2:]):
                if num(v): D[h][r[0]]=num(v)
    q,t=html_bq(S,'pagasitikos-gulf-ecopath',1,3,5,1)
    def tl(D):
        T={str(i):1. for i in range(1,32)}
        for _ in range(500):
            for h in D:
                s=sum(D[h].values());T[h]=1+sum(v*T[p] for p,v in D[h].items())/s
        return T
    def shift(D,k,cols=('28','29')):
        E={h:dict(d) for h,d in D.items()}
        for h in cols: E[h]={(str(int(p)+k) if 8<=int(p)<=29 else p):v for p,v in D[h].items()}
        return E
    for k in (0,-2,-1,1,2,3): T=tl(shift(D,k)) if k in(0,1,2,3,-1,-2) else 0;print('shift',k,'TL seabirds',round(T['28'],2),'dolphins',round(T['29'],2),'printed 2.31 4.46')
    T=tl(shift(D,1));print('largest TL gap',max((round(abs(T[i]-t[i]),3),i) for i in T if t.get(i)))
    grey=sum(1 for r in R[1:32] for v in r[2:] if v.strip()=='' );print('sums',{h:round(sum(d.values()),3) for h,d in D.items() if sum(d.values())<.9995})
    compare('pagasitikos-gulf-ecopath',shift(D,1),M,q,tol=6e-5)
def visayan(S):
    f=S+'/visayan-sea-ewe/0-Data_Sheet_1.docx';D={}
    for k in (3,4):
        R=dtab(f,k);H=R[0][2:]
        for r in R[1:]:
            for h,v in zip(H,r[2:]):
                if r[0] and h.strip():
                    x=num(v) if v.strip() not in('--','–') else 0
                    assert x is not None,v
                    if x: D.setdefault(h,{})[r[0]]=x
    print({h:round(sum(d.values()),3) for h,d in D.items() if abs(sum(d.values())-1)>.0005})
    n='seabirds sharks rays spanish-mackerels spanish-mackerels anchovies sardines sardines mackerels mackerels scads scads bottom-fish bottom-fish jacks-barracudas groupers-snappers small-reef-hunters parrotfish-rabbitfish parrotfish-rabbitfish fusiliers-damselfish jellyfish octopus-squid octopus-squid crabs-shrimps crabs-shrimps shellfish sea-urchins-stars worms corals-sponges zooplankton phytoplankton bottom-algae detritus'.split()
    q,t=html_bq(S,'visayan-sea-ewe',2,3,5,1)
    compare('visayan-sea-ewe',D,{str(i):x for i,x in enumerate(n,1)},q,tol=6e-5)
def celtic(S):
    f=S+'/celtic-sea-shelf/0-Data_Sheet_1.docx';D={}
    for k in (2,3):
        R=dtab(f,k);H=R[0][2:]
        for r in R[1:]:
            for h,v in zip(H,r[2:]):
                if r[0] and h.strip() and num(v): D.setdefault(h,{})[r[0]]=num(v)
    print('sums',{h:round(sum(d.values()),3) for h,d in D.items() if abs(sum(d.values())-1)>.002})
    G={'phytoplankton':[51,52],'detritus':[54,53,50],'small-zooplankton':[48,49],'large-zooplankton':[47,46],'benthic-filter-and-deposit-feeders':[42,43,39,44,45],'commercial-crustaceans':[37,38,40],'cephalopods':[35,36],'small-pelagic-fish':[29,31,28,34],'cod':[13,14],'hake':[11,12],'anglerfish':[9,10],'pouts-and-sandeels':[17,24],'sole-and-plaice':[19,20],'benthivorous-demersal-fish':[16,18,22,23,25],'piscivorous-demersal-fish':[8,15,21],'seabirds':[1,2],'sharks-and-rays':[5,6,7]}
    M={str(i):n for n,g in G.items() for i in g}
    ids=[x['id'] for x in web('celtic-sea-shelf')['nodes']];print('1:1 nodes',[i for i in ids if i not in G])
    one={41:'predators-and-scav',27:'horse',26:'^mackerel',30:'whiting',32:'herring',33:'large-pel',4:'toothed',3:'baleen'}
    for k,p in one.items(): M[str(k)]=[i for i in ids if i not in G and re.search(p,i)][0]
    q={r[0]:(num(r[3]) or .001)*(num(r[5]) or 1) for r in dtab(f,5)[1:]}
    D={h:d for h,d in D.items() if h!='50'}
    compare('celtic-sea-shelf',D,M,q,tol=.004)
def benguela(S):
    L=open(S+'/southern-benguela/t.txt').read().split('Table S4. Diet')[1].splitlines();D={};H=None
    for l in L:
        if 'Prey \\ predator' in l: H=l.split('predator')[1].split();continue
        m=re.match(r'\s*(\d+)?\s+([A-Za-z][A-Za-z.&\- ]*?(?: [12])?)\s{2,}([\d.* ]+)$',l)
        if m and H and (m[1] or m[2]=='Import'):
            v=m[3].split()
            if len(v)!=len(H):
                x=m[2]+' '+m[3];v=x.split()[-len(H):]
            assert len(v)==len(H),(l,len(v),len(H))
            for h,x in zip(H,v):
                x=.0001 if x=='*' else float(x)
                if x: D.setdefault(h,{})[m[1] or 'Import']=x
        if l.startswith('5 Fitting'): break
    print('sums',{h:round(sum(d.values()),4) for h,d in D.items() if abs(sum(d.values())-1)>.0006},len(D))
    for d in D.values(): d.pop('Import',None)
    G={'phytoplankton-1':[1],'phytoplankton-2':[2],'benthic-producers':[44],'detritus':[49],'small-zooplankton':[3,4],'macrozooplankton':[5,6],'benthic-invertebrates':[45,46,47,48],'anchovy-recruits':[7],'anchovy-spawners':[8],'sardine':[9,10],'redeye':[11],'other-pelagic-fish':[12,15,16,17],'horse-mackerel':[13,14],'snoek':[18],'tuna-swordfish':[19],'linefish':[20,21,22,23,24],'squid':[26,27],'cape-hake-shallow':[28,29],'cape-hake-deep':[30,31],'demersal-fish':[25,32,33,34],'sharks-rays':[35,36,37],'marine-mammals':[38,39],'african-penguin':[40],'cape-gannet':[41],'other-seabirds':[42,43]}
    compare('southern-benguela',D,{str(i):n for n,g in G.items() for i in g},None)
if __name__=='__main__':
    for f in sys.argv[2:]: globals()[f](sys.argv[1])
