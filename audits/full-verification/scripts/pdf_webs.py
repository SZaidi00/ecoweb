import subprocess
"""usage: pdf_webs.py PDFDIR"""
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import *;from pdf_matrix import *
P=sys.argv[1]
def yre():
    l,o=matrix(P+'/q014p147/q014p147.pdf',5,22,1,end='Aquacult')
    ids='scomberomorus-niphonius pelagic-omnivorous-fish carnivorous-sharks pelagic-planktivorous-fish filter-feeding-sharks demersal-nekton-feeding-fish demersal-omnivorous-fish demersal-benthos-feeding-fish gobies cephalopods alpheus oratosquilla-oratoria shrimps crabs gastropods wild-bivalves cultured-bivalves echinoderms carnivorous-polychaetes other-polychaetes other-zoobenthos zooplankton phytoplankton detritus'.split()
    tl=dict(zip(ids,[3.57,2.69,4.45,3.01,3,3.18,3.64,3.24,3.91,3.58,3.97,3.41,3.47,3.26,2.98,2.2,2.2,2.12,3.24,2.05,2.03,2,1,1]))
    D={c:{p:v/100 for p,v in d.items()} for c,d in bypred(o,lambda s:num(s,.5)).items()}
    compare('yellow-river-estuary',D,{str(i+1):n for i,n in enumerate(ids)},tl=tl)
def gironde():
    l,o=matrix(P+'/m358p013/m358p013.pdf',6,16,2,end='Total')
    R=rows(words(P+'/m358p013/m358p013.pdf',6));import re
    # detritus row has no number: read it with the same column centres
    hdr=[r for y,r in R if [q[4] for q in r if q[4].isdigit()][:16]==[str(i) for i in range(2,18)]][0]
    cols={q[4]:(q[0]+q[2])/2 for q in hdr if q[4].isdigit()}
    o['18']={}
    for y,r in R:
        if r[0][4].startswith('Detritus/discards') and len(r)>5:
            for q in r[1:]:
                if re.match(r'^[\d.]+$',q[4]): o['18'][int(min(cols,key=lambda c:abs(cols[c]-(q[0]+q[2])/2)))]=q[4]
    print(l,o)
    ids='primary-producers copepods suprabenthos mysids meiobenthos macrobenthos shrimps sturgeon eel small-pelagics mullets marine-predators large-pelagics pipefish flatfish gobies freshwater-fish detritus'.split()
    N=[n['id'] for n in web('gironde-estuary')['nodes']];print([i for i in ids if i not in N],[i for i in N if i not in ids])
    D=bypred(o,num);print({c:round(sum(d.values()),2) for c,d in D.items()})
    compare('gironde-estuary',D,{str(i+1):n for i,n in enumerate(ids)},tl=dict(zip(ids,[1,2,2.03,2.56,2.12,2.04,2.67,3.2,3.55,3.08,2.3,3.68,3.21,3.03,3.28,3.25,3.21,1])))
SRC=P.rsplit('/',1)[0]+'/src'
def norowdot(o): return {k.rstrip('.'):v for k,v in o.items()}
def uvea():
    f=SRC+'/uvea-atoll/src'
    l,o=matrix(f,12,20,1,end='^Import')
    if len(o)<20:
        l,o=matrix(f,12,20,1,end='^Import',rot=90)
        if len(o)<20: l,o=matrix(f,12,20,1,end='^Import',rot=-90)
    print(len(o),l)
    ids='large-pelagic-piscivores large-pelagic-planktivores small-pelagics sharks demersal-piscivores large-demersal-carnivores small-demersal-carnivores small-demersal-planktivores large-herbivores small-herbivores omnivores cephalopods benthic-carnivores benthic-herbivores filter-feeders deposit-swallowers surface-deposit-feeders meiofauna zooplankton corals phytoplankton benthic-macrophytes benthic-microphytes water-column-detritus sediment-detritus'.split()
    D=bypred(o,num);print({c:round(sum(d.values()),2) for c,d in D.items()});compare('uvea-atoll',D,{str(i+1):n for i,n in enumerate(ids)})
def java():
    f=SRC+'/java-sea/src';import re
    best={}
    for rot in (False,90,-90):
        R=rows(words(f,8,rot),4);cols=None;o={}
        for y,r in R:
            t=[q for q in r if q[4].isdigit()]
            if cols is None:
                v=[int(q[4]) for q in t]
                for i in range(len(v)):
                    if v[i:i+24]==list(range(3,27)): cols={v[k]:(t[k][0]+t[k][2])/2 for k in range(i,i+24)};lo=t[i][0]-12
                continue
            k=r[0][4]
            if re.match(r'^\d+\.$',k):
                for q in r[1:]:
                    if q[0]>=lo and re.match(r'^[<>]?[\d.]+$',q[4]): o.setdefault(k[:-1],{})[min(cols,key=lambda c:abs(cols[c]-(q[0]+q[2])/2))]=q[4]
        if len(o)>len(best): best=o
    o=best;print(len(o));print(o.get('22'),o.get('25'),o.get('24'))
    q={str(i+3):b*c for i,(b,c) in enumerate([(2.43,220),(.56,70),(.31,135.05),(.1,25.05),(34.48,27.4),(.32,7.63),(2.21,12.5),(17.48,.5),(.47,70),(.19,15.75),(1.27,28.94),(.3,14.57),(.71,15.59),(.63,21.9),(.9,20.32),(.24,13.89)])}
    return o,q
def northsea():
    import re,subprocess
    t=subprocess.run(['pdftotext','-layout','-f','7','-l','7',SRC+'/north-sea-1981-ecopath/src','-'],capture_output=True,text=True).stdout
    H=[1,2,5,6,7,8,9,14,15,16,17,18,19,20,21,22,23,24,29];D={}
    t=t.replace('0.8000.8000','0.800 0').replace('0.2000.800','0.200 0.800').replace('i God','1 Cod').replace('ilSole','11 Sole').replace('0.2000.8000 ','0.200 0.800 0 ')
    for l in t.split('\n'):
        m=re.match(r'^ *(\d+)\s*([A-Z][A-Za-z. ]*?)\s*((?:[\d.]+\s+)+)',l+' ')
        if m:
            v=re.findall(r'\d\.\d{1,3}|\b0\b',m[3])
            D[m[1]]=dict(zip(map(str,H),map(float,v[:19])))
            if len(v)!=19: print('row',m[1],len(v),l)
    print({k:round(sum(v.values()),3) for k,v in D.items()})
    ids={1:'cod',2:'whiting',3:'saithe',4:'mackerel',5:'haddock',6:'herring',7:'sprat',8:'norway-pout',9:'sandeel',10:'flatfish',11:'flatfish',12:'ray',13:'horse-mackerel-group',14:'other-prey-fish',15:'young-fish',16:'copepods',17:'krill',18:'other-crustaceans',19:'bottom-animals',20:'bottom-animals',21:'bottom-animals',22:'other-invertebrates',23:'large-algae',24:'ciliates',25:'tiny-algae',26:'small-flagellates',27:'tiny-algae',28:'tiny-grazers',29:'detritus'}
    q=dict(zip(map(str,range(1,29)),[a*b for a,b in [(.57,3.2),(.66,3.6),(.65,3.3),(.46,5.8),(.83,3.8),(.84,4.6),(.55,8.6),(1.94,16.5),(2.58,13.5),(.64,2.8),(.08,4.4),(.53,2.9),(1.5,5.8),(4.4,3.5),(2,25),(10,60),(9.1,16),(16,20),(24,13),(32,13),(49,13),(13,20),(1,1),(11,133),(1,1),(4.4,500),(1,1),(1.4,2500)]]))
    compare('north-sea-1981-ecopath',D,{str(k):v for k,v in ids.items()},q)
def best(f,page,n,first,**k):
    r=[]
    for rot in (False,90,-90):
        try: r.append(matrix(f,page,n,first,rot=rot,**k))
        except Exception as e: print('rot',rot,e)
    return max(r,key=lambda x:len(x[1]))
def wgreenland():
    f=SRC+'/west-greenland-shelf/src'
    l,o=best(f,123,20,1,end='^Import',xmax=735)
    print(len(o))
    ids='baleen-whales toothed-whales seals seabirds cod-adult cod-juvenile greenland-halibut-adult greenland-halibut-juvenile redfish-adult redfish-juvenile polar-cod thorny-ray long-rough-dab other-pelagic-fish other-bottom-fish northern-shrimp benthos squid large-zooplankton small-zooplankton phytoplankton detritus'.split()
    D=bypred(o,num);print({c:round(sum(d.values()),3) for c,d in D.items()})
    compare('west-greenland-shelf',D,{str(i+1):n for i,n in enumerate(ids)})
def etp():
    f=SRC+'/eastern-tropical-pacific-tuna-ecopath/src'
    o={}
    for p,a in ((28,1),(29,19)):
        l,x=best(f,p,18,a)
        print(p,len(x))
        for k,r in x.items(): o.setdefault(k,{}).update(r)
    D=bypred(o,num);s={c:round(sum(d.values()),3) for c,d in D.items()}
    print('cells',sum(len(r) for r in o.values()),'columns not 1:',{c:v for c,v in s.items() if abs(v-1)>.004})
    ids='seabirds seabirds baleen-whales toothed-whales spotted-dolphin other-dolphins sea-turtles yellowfin-tuna bigeye-tuna billfishes billfishes billfishes dorado-wahoo dorado-wahoo sharks manta-rays skipjack-tuna albacore-bluefin frigate-bullet-tunas albacore-bluefin yellowfin-tuna bigeye-tuna billfishes billfishes billfishes dorado-wahoo dorado-wahoo sharks other-hunting-fish flyingfishes small-surface-fish midwater-fish squid-octopus pelagic-crabs mesozooplankton microzooplankton large-phytoplankton tiny-producers'.split()
    M={str(i+1):n for i,n in enumerate(ids)}
    B=[600,123,9100,31000,3500,17000,260,6500,9000,573,52,33,218,1100,400,230,26443,3026,143246,1400,8200,10000,145,127,98,2000,2730,270,16536,160603,2248532,2000000,1104801,119693,706706,826422,1,1]
    Q=[65.7,65.7,9.1,6.8,16.5,16.5,3.5,15.6,13,7.8,7.8,7.8,21.9,9.8,7.8,3.9,21.5,17,25,12.8,18.3,15.3,9,9.8,9,27.4,11.4,9.2,7.7,25.8,10.8,10.8,7,10,200,600,0,0]
    q={str(i+1):b*c for i,(b,c) in enumerate(zip(B,Q))}
    compare('eastern-tropical-pacific-tuna-ecopath',D,M,q)
    return o,D,M,q
def celestun():
    f=SRC+'/celestun-lagoon/src'
    l,o=best(f,247,16,1)
    R={k.rstrip('.'):v for k,v in o.items()};print(len(R))
    if len(R)<10:
        import re
        t=subprocess.run(['pdftotext','-layout','-f','247','-l','247',f,'-'],capture_output=True,text=True).stdout;R={}
        for x in t.split('\n'):
            m=re.match(r'^\s*(\d+)\. (\S.*?)\s{2,}(.*)$',x)
            if m:
                v=re.findall(r'(?:^|(?<=\s))(?:-|0\.\d+)(?=\s|$)',m[3]);print(m[1],len(v)) if len(v)!=16 else 0
                R[m[1]]={i+1:a for i,a in enumerate(v)}
    D=bypred(R,num);print({c:round(sum(d.values()),3) for c,d in D.items()})
    ids='micro-zoo-phyto-fishes phytoplankton-feeding-fishes microcrust-phyto-fishes microcrust-mollusc-fishes microcrust-feeding-fishes omnivorous-fishes piscivorous-fishes other-fishes zooplankton zooplankton-feeding-fishes microcrust-zoo-fishes insects microcrustaceans macrocrustaceans molluscs polychaetes phytoplankton benthic-producers detritus'.split()
    tl=dict(zip(ids,[2.883,2.421,2.818,3.008,3.049,2.486,3.553,3.033,2.010,3.085,2.998,2.01,2.04,2.601,2.222,2,1,1,1]))
    compare('celestun-lagoon',D,{str(i+1):n for i,n in enumerate(ids)},tl=tl)
def etp_fixed():
    o,D,M,q=etp()
    D['12']['22']=D['11'].pop('22')
    for a,z in (('23','22'),('24','25')): pass
    r={c:D[c].get('32') for c in D if D[c].get('32')};print('row 32 as printed',r)
    # shift the four misplaced cells so that every column adds to 1
    v={c:D[c].pop('32') for c in list(D) if int(c)>=22 and '32' in D[c]}
    need={c:round(1-sum(D[c].values()),3) for c in D if int(c)>=19}
    print('gap left by each column',{c:n for c,n in need.items() if abs(n)>.004},'values',v)
    for c,n in need.items():
        if n>.004 and any(abs(n-x)<.0015 for x in v.values()): D[c]['32']=n
    compare('eastern-tropical-pacific-tuna-ecopath',D,M,q)
def georgia():
    import re
    f=SRC+'/strait-of-georgia-orca-salmon-ecopath/src'
    ids='transient-orcas resident-orcas seals-sea-lions halibut lingcod dogfish hake hake adult-coho juvenile-coho adult-chinook juvenile-chinook demersal-fishes seabirds small-pelagics eulachon pacific-herring pacific-herring jellyfish predatory-invertebrates shellfish grazing-invertebrates carnivorous-zooplankton herbivorous-zooplankton kelp-seagrass phytoplankton detritus'.split()
    X=dict(zip(range(1,29),[186,196,207,218,229,240,251,262,273,284,295,306,317,328,339,350,363,374,385,396,407,418,429,440,452,463,474,486]))
    R=[r for r in rows(words(f,21),3) if sum(bool(re.match(r'^0\.\d+$|^1$',q[4])) for q in r[1])]
    R=sorted(R,key=lambda r:-r[0]);D={}
    # printed column order equals page order from bottom to top
    print(len(R))
    n=[24,23,22,21,20,19,18,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1]
    M_=[]
    for r in R:
        v={min(X,key=lambda k:abs(X[k]-(q[0]+q[2])/2)):float(q[4]) for q in r[1] if re.match(r'^0\.\d+$',q[4])}
        if M_ and abs(M_[-1][0]-r[0])<8 : M_[-1][1].update(v)
        else: M_.append([r[0],v])
    print(len(M_),[round(m[0]) for m in M_])
    for i,m in enumerate(M_): D[str(i+1)]={str(k):v for k,v in m[1].items()}
    print({c:(round(sum(d.values()),3),d.get('28')) for c,d in D.items()})
    D={c:{p:v for p,v in d.items() if p!='28'} for c,d in D.items()}
    B=[.003,.04,.4,.004,5.591,6.5,7.737,2.321,.198,.838,.33,1.231,12.6,.02,2.852,2.114,16,3.58,15,9.1,220.5,400,12.94,24.68]
    Q=[7.4,7.3,8.1,1.7,1.2,2.5,5,9,3.24,7.3,5.475,7.3,2.5,91.7,18,18,6.3,11.06,12,8.8,5.6,23,40,183.3]
    compare('strait-of-georgia-orca-salmon-ecopath',D,{str(i+1):n for i,n in enumerate(ids)},{str(i+1):a*b for i,(a,b) in enumerate(zip(B,Q))})
def layout_table(f,page,ncols,start,stop=None,first=1,cells=r'(?:–|-|\d*\.\d+(?:E-\d+)?|0|1)'):
    """rows 'N name v v v ...' from pdftotext -layout; returns {row:{col:value}}"""
    import re
    t=subprocess.run(['pdftotext','-layout','-f',str(page),'-l',str(page),f,'-'],capture_output=True,text=True).stdout
    t=t[t.index(start):];t=t[:t.index(stop)] if stop else t
    o={}
    for x in t.split('\n'):
        m=re.match(r'^\s*(\d+)\.?\s+(\D.*?)\s{2,}('+cells+r'(?:\s+'+cells+r')*)\s*$',x)
        if m:
            v=m[3].split()
            if len(v)!=ncols: print('SHORT',m[1],len(v),x[:120]);continue
            o[m[1]]={first+i:a for i,a in enumerate(v)}
    return o
def capeverde():
    f=SRC+'/cape-verde-shelf-ecopath/src';o={}
    for a in (layout_table(f,48,10,'Table 4.','PARAMETER'),layout_table(f,49,10,'groups 11-20','groups 21-28',11),layout_table(f,49,8,'groups 21-28',None,21)):
        for k,r in a.items(): o.setdefault(k,{}).update(r)
    print(len(o));D=bypred(o,num);print({c:round(sum(d.values()),3) for c,d in D.items()})
    ids='seabirds dolphins billfish-wahoo large-tuna billfish-wahoo small-tuna-jacks small-tuna-jacks groupers-morays open-water-sharks deep-fish rays-sharks groupers-morays rays-sharks other-bottom-fish bottom-fish bottom-fish scads reef-hunters sparids flyingfish herbivorous-fish loggerhead-turtle crustaceans echinoderms molluscs-worms bottom-animals bottom-animals zooplankton phytoplankton benthic-autotrophs detritus'.split()
    BQ=dict(zip(map(str,range(1,29)),[.02*109.5,.034*11.79,.083*6.4,2.225*11.569,.335*9.971,.712*9.872,.659*6.55,.16*2.8,.045*2.668,.255*3.844,.141*2.6,.216*3.806,.019*4.233,1.893*5.142,1.456*5.759,.002*7.175,12.05*11.366,.396*5.844,1.841*16.247,.646*14.3,.968*15.863,.126*3.5,130.48,15.042*4,25.842*7,12.843*12.5,.439*215,2.848*280]))
    compare('cape-verde-shelf-ecopath',D,{str(i+1):n for i,n in enumerate(ids)},BQ)
def terminos():
    f=SRC+'/celestun-lagoon/src'
    o=layout_table(f,255,13,'Table 2',None,3);print(len(o));D=bypred(o,num);print({c:round(sum(d.values()),3) for c,d in D.items()})
    ids='phytoplankton seagrass shrimp other-fish clupeoidae poecilidae tetraodontidae gerreidae lutjanidae sparidae zooplankton benthos other-crustaceans ariidae cichlidae detritus'.split()
    tl=dict(zip(ids,[1,1,2.294,3.014,2.127,2.11,3.122,3.082,3.386,2.368,2.123,2.361,2.421,2.901,2.57,1]))
    compare('terminos-seagrass-mangrove',D,{str(i+1):n for i,n in enumerate(ids)},tl=tl)
def coorong():
    import pdfplumber,re
    f=SRC+'/coorong-south-lagoon/src';o={}
    with pdfplumber.open(f) as doc:
        for p,first in ((113,1),(114,32)):
            ch=[c for c in doc.pages[p].chars if c['text'].strip()]
            R=[]
            for c in sorted(ch,key=lambda c:c['top']):
                if R and abs(R[-1][0]-c['top'])<1.5: R[-1][1].append(c)
                else: R.append([c['top'],[c]])
            R=[sorted(r[1],key=lambda c:c['x0']) for r in R]
            tot=[r for r in R if ''.join(c['text'] for c in r).startswith('Total1')][0]
            X=[(c['x0']+c['x1'])/2 for c in tot[5:]];w=(X[-1]-X[0])/(len(X)-1);print('columns',len(X))
            for r in R:
                t=''.join(c['text'] for c in r);m=re.match(r'^(\d\d?)(?=[A-Z])',t)
                if not m: continue
                v=['']*len(X)
                for c in r[len(m[1]):]:
                    x=(c['x0']+c['x1'])/2
                    if x>X[0]-w/2: v[min(range(len(X)),key=lambda i:abs(X[i]-x))]+=c['text']
                for i,a in enumerate(v): o.setdefault(m[1],{})[str(first+i)]=a
    D={}
    for p,r in o.items():
        for c,v in r.items():
            try: D.setdefault(c,{})[p]=float(v)
            except ValueError: print('BAD',p,c,v)
    print(len(o),len(D));print('sums off:',{c:round(sum(d.values()),6) for c,d in D.items() if abs(sum(d.values())-1)>2e-5})
    D={c:{p:v for p,v in d.items() if p!='49' and v} for c,d in D.items()}
    g={'macrophytes':[47],'phytoplankton':[46],'filamentous-algae':[45],'detritus':[48],'benthic-annelids':[37,38,39],'bentho-pelagic-crustaceans':[40],'insect-larvae-pupae':[41],'benthic-molluscs':[42,43],'zooplankton':[44],'grazing-waterfowl':[15,17,18],'diving-filter-ducks':[14,16],'shorebirds-waders':[9,10,11,12,13],'herons-ibis-spoonbills':[6,7,8],'gulls-terns':[4,5],'cormorants-grebes':[3],'australian-pelican':[2],'raptors':[1],'small-forage-fish':[30,33],'omnivorous-estuarine-fish':[31,34,35,36],'yelloweye-mullet':[29],'demersal-piscivore-fish':[23,27,28,32],'zoobenthivore-piscivore-fish':[21,24,25],'sharks-rays':[19,20],'mulloway':[22],'western-australian-salmon':[26]}
    M={str(k):n for n,v in g.items() for k in v}
    W=words(f,27);P={}
    for q in W:
        if re.match(r'^\d\d?$',q[4]) and q[0]<90:
            y=(q[1]+q[3])/2;r=sorted(z for z in W if abs((z[1]+z[3])/2-y)<4 and re.match(r'^\(?\d+\.\d+\)?$',z[4]))
            P[q[4]]=[(round(z[0]),z[4]) for z in r]
    B={k:float(v[3][1]) for k,v in P.items()};Q={k:float([z for z in v if 405<z[0]<450][-1][1]) if [z for z in v if 405<z[0]<450] else 0 for k,v in P.items()}
    q={k:B[k]*Q[k] for k in B};TL={k:float(v[0][1]) for k,v in P.items()}
    grp={}
    for k,n in M.items(): grp.setdefault(n,[]).append(k)
    tl={n:round(sum(TL[k]*(q[k] or 1) for k in ks)/sum((q[k] or 1) for k in ks),2) for n,ks in grp.items()}
    compare('coorong-south-lagoon',D,M,q,tol=2e-6,tl=tl);W=web('coorong-south-lagoon')
    print('biomass off',[(n['id'],n['metrics'].get('biomass'),round(sum(B[k] for k in grp[n['id']]),5)) for n in W['nodes'] if n.get('metrics',{}).get('biomass') is None or abs(n['metrics']['biomass']-sum(B[k] for k in grp[n['id']]))>1e-4])
def edge_table(f,page,hdr,rot=False,edge='r',tol=3,rowtol=3,numre=r'^[<>]?\d*\.\d+(?:E-\d+)?$',ymin=-1e9,ymax=1e9,rowre=r'^\d+\.?$',maxgap=None):
    """assign numbers to columns through their shared right (or left/centre) edge; hdr = list of column labels in order, matched to the
    nearest printed header label by x. Returns {row label:{col:value}}."""
    import re
    R=rows(words(f,page,rot),rowtol);R=[r for r in R if ymin<=r[0]<=ymax]
    k={'r':lambda q:q[2],'l':lambda q:q[0],'c':lambda q:(q[0]+q[2])/2}[edge]
    H=None
    for y,r in R:
        t=[q for q in r if q[4] in hdr]
        w=[q[4] for q in t]
        for i in range(len(w)):
            if w[i:i+len(hdr)]==hdr: H=[(q[0]+q[2])/2 for q in t[i:i+len(hdr)]];hy=y;break
        if H: break
    if not H: raise ValueError('no header')
    N=[(k(q),y,q,r[0][4]) for y,r in R if y>hy for q in r if re.match(numre,q[4]) and q[2]>H[0]-(H[1]-H[0])*.8]
    cl=[]
    for x,*_ in sorted(N,key=lambda n:n[0]):
        if cl and x-cl[-1][-1]<tol: cl[-1].append(x)
        else: cl.append([x])
    C=[sum(c)/len(c) for c in cl];sp=[round(max(c)-min(c),1) for c in cl]
    lab={}
    for i,c in enumerate(C): lab[i]=min(range(len(H)),key=lambda j:abs(H[j]-c+{'r':-1,'l':1,'c':0}[edge]*0))
    off=sorted(set(round(C[i]-H[lab[i]],1) for i in lab))
    if len(set(lab.values()))!=len(lab): print('column clash',page,[(round(C[i]),hdr[lab[i]]) for i in lab])
    print('page',page,'clusters',len(C),'spread max',max(sp),'offset to header',off[0],off[-1])
    o={}
    for x,y,q,l in N:
        i=min(range(len(C)),key=lambda i:abs(C[i]-x))
        if not re.match(rowre,l):
            if l not in ('Import','Sum','Total'): print('row?',l,q[4])
            continue
        o.setdefault(l.rstrip('.'),{})[hdr[lab[i]]]=q[4]
    return o
def nws():
    f=SRC+'/north-west-shelf/src';o={}
    for p,a,z in ((22,1,18),(23,1,18),(24,19,33),(25,19,33)):
        for rot in (False,90,-90):
            try: x=edge_table(f,p,[str(i) for i in range(a,z+1)],rot);break
            except ValueError: x={}
        for k,r in x.items(): o.setdefault(k,{}).update(r)
    D=bypred(o,num);print(len(o),{c:round(sum(d.values()),3) for c,d in D.items() if abs(sum(d.values())-1)>.0015})
    g={'sharks-rays':[1,2],'small-tunas':[3],'shallow-lethrinids':[4],'red-emperor':[5],'shallow-lutjanids':[6],'nemipterids':[7,8],'shallow-serranids':[9],'frypan-bream':[10],'carangids':[11,12],'small-pelagic-fish':[13],'lizardfish':[14,15],'mullids':[16,17],'triggerfish':[18],'sweetlips':[19],'ponyfish':[20],'small-fish-guild':[21,22],'medium-fish-guild':[23,24],'large-fish-guild':[25,26],'commercial-prawns':[30],'squid':[31],'benthic-invertebrates':[27,28,29],'zooplankton':[32,33],'phytoplankton':[34],'benthic-producers':[35,36],'detritus':[37]}
    import re
    t=subprocess.run(['pdftotext','-layout','-f','39','-l','39',f,'-'],capture_output=True,text=True).stdout
    P=[[float(z) for z in re.findall(r'(?<=\s)[\d.]+',l.replace('0..331','0.331'))[:4]] for l in t[t.index('Trophic group'):].split('\n')[1:] if re.search(r'\d\.\d',l)]
    print('parameter rows',len(P));M={str(k):n for n,v in g.items() for k in v}
    B={str(i+1):p[1] for i,p in enumerate(P)};q={str(i+1):p[1]*p[3] if i<33 else 1 for i,p in enumerate(P)}
    tl={n:round(sum(P[k-1][0]*q[str(k)] for k in v)/sum(q[str(k)] for k in v),2) for n,v in g.items()}
    compare('north-west-shelf',D,M,q,tol=2e-6,tl=tl)
    print('biomass off',[(n['id'],n['metrics'].get('biomass'),round(sum(B[str(k)] for k in g[n['id']]),4)) for n in web('north-west-shelf')['nodes'] if abs(n.get('metrics',{}).get('biomass',0)-sum(B[str(k)] for k in g[n['id']]))>1e-3])
def edge_any(f,p,hdr,**k):
    for rot in (False,90,-90):
        try: return edge_table(f,p,hdr,rot,**k)
        except ValueError: pass
    print('NO HEADER',p);return {}
def merge(o,x):
    for k,r in x.items(): o.setdefault(k,{}).update(r)
def hauraki():
    import re
    f=SRC+'/hauraki-gulf/src';o={};L=lambda a,z:[str(i) for i in range(a,z+1)]
    b=L(22,39)+['44','45']
    for p,h,y0,y1 in ((127,L(1,21),0,9999),(128,L(1,21),0,290),(128,b,292,9999),(129,b,0,9999)):
        merge(o,edge_table(f,p,h,edge='c',tol=6,ymin=y0,ymax=y1))
    D=bypred(o,num);print(len(o),{c:round(sum(d.values()),3) for c,d in D.items()})
    t=subprocess.run(['pdftotext','-layout','-f','126','-l','127',f,'-'],capture_output=True,text=True).stdout
    P={}
    for l in t[:t.index('Table A10a')].split('\n'):
        m=re.match(r'^\s*(\d+)\s+[A-Z]\w+\s+(\S+)\s+(\S+)\s+(\S+)',l)
        if m: P[m[1]]=(num(m[2]),num(m[4]))
    print(len(P))
    g={'seabirds':[1],'cetaceans':[2],'crayfish':[3],'crabs-and-predatory-benthos':[4,5,7],'benthic-grazers':[6,8],'bivalves-and-sessile':[10,11,12],'small-benthos':[9,13,14],'squid-octopus':[33,34],'snapper':[15],'jack-mackerels':[16],'blue-mackerel':[17],'kahawai':[21],'sharks-rig':[22,30],'other-pelagic-fish':[24,25,26,31,32],'demersal-reef-fish':[18,19,20,23,27,28,29],'gelatinous-zooplankton':[35],'macrozooplankton':[36],'mesozooplankton':[37],'microzooplankton':[38],'nanozooplankton':[39],'phytoplankton':[40],'coastal-producers':[41,42,43],'bacteria':[44,45],'carcasses':[46],'detritus':[47,48]}
    M={str(k):n for n,v in g.items() for k in v};q={k:(b or 0)*(c or 0) or 1e-12 for k,(b,c) in P.items()}
    compare('hauraki-gulf',D,M,q,tol=2e-6)
    tr={(M[p],M[c]) for p,r in o.items() for c,v in r.items() if v=='0.00'};W=web('hauraki-gulf');E={(e['prey'],e['predator']):e.get('weight','q') for e in W['edges']}
    print('trace cells',sum(v=='0.00' for r in o.values() for v in r.values()),'cross-node pairs',len([t for t in tr if t[0]!=t[1]]),'not drawn',[t for t in tr if t[0]!=t[1] and t not in E],'qual not trace',[k for k,v in E.items() if v=='q' and k not in tr])
def iceland():
    import re
    f=SRC+'/icelandic-waters-ecopath/src';o={}
    for p,a in ((81,1),(82,13),(83,25)):
        R=rows(words(f,p),2);H=None
        for y,r in R:
            if H is None:
                t=[q for q in r if q[4].isdigit()];v=[int(q[4]) for q in t]
                if v[:12]==list(range(a,a+12)): H=[q[0] for q in t[:12]]
                continue
            m=re.match(r'^(\d+)\.',r[0][4]);k=m[1] if m else ('38' if r[0][4]=='Detritus' else None)
            if not k: continue
            for q in r:
                if re.match(r'^\d\.\d+$',q[4]) or (k=='38' and q[4]=='1'):
                    j=min(range(12),key=lambda j:abs(H[j]-q[0]))
                    if abs(H[j]-q[0])>6: print('far',p,k,q)
                    if q[0]>H[0]-10: o.setdefault(k,{})[a+j]=q[4]
    D=bypred(o,num);print(len(o),{c:round(sum(d.values()),4) for c,d in D.items()})
    g={'cod':[1,2],'haddock':[3,4],'saithe':[5,6],'halibut-flatfishes':[7,12],'redfishes':[8],'herring':[9],'capelin':[10],'blue-whiting':[11],'sharks-skates-rays':[13,14,15],'seals':[16],'sand-eels':[18],'other-bottom-fishes':[19,22,23],'small-fishes':[20],'shrimps-lobsters-crabs':[17,21,32],'squid':[24],'toothed-whales':[25,27],'baleen-whales':[26,28],'seabirds':[29],'seabed-animals':[30,31],'krill':[33],'jellyfish':[34],'large-zooplankton':[35],'small-zooplankton':[36],'phytoplankton':[37],'detritus':[38]}
    B=[165513.08,517632.8,39982.04,108323,54185.86,127945.6,147582.3,496681.4,322215,1764054.6,6e5,230410.4,5e4,5e3,1e3,2093,12625,1626254,787809.3,959936.7,1070211,46153.38,138212.7,405518.1,75725,70889,44118,434857,2500.84,4734918,11573420,52331.66,7407259,35986.59,8831366,6653240,12151000,1]
    Q=[5.17496,1.8178,5.94426,2.47,4.4706,1.97499,2.13,3.1,4.5389,5.23,5.18,2.39813,3.12,2.24,1.19,14.4576,16.66668,4.9,3.1,6.52,8.33333,2.53,2.169,12,5.73042,6.58028,10.27753,4.41,39.34026,3.12,2.52167,16.6666,8.33333,22.22222,16.66667,43.33333,1e-9,1e-9]
    T=[4.26912,4.50161,3.70044,4.05975,4.21276,4.42318,4.50351,3.89096,3.56303,3.61368,3.44686,3.84468,4.22214,4.36279,4.91138,5.08692,3.0933,3.45175,3.95188,3.49632,2.60243,4.63978,4.63577,3.56069,4.56084,4.10545,4.57792,3.63664,4.42573,2.61111,2,3.7937,2.40789,3.29625,2.63158,2,1,1]
    q={str(i+1):b*c for i,(b,c) in enumerate(zip(B,Q))};tl={n:round(sum(T[k-1]*q[str(k)] for k in v)/sum(q[str(k)] for k in v),2) for n,v in g.items()}
    compare('icelandic-waters-ecopath',D,{str(k):n for n,v in g.items() for k in v},q,tol=6e-5,tl=tl)
def lape():
    f=SRC+'/lesser-antilles-pelagic-ecopath/src';o={};L=lambda a,z:[str(i) for i in range(a,z+1)]
    for p,h in ((67,L(1,15)),(68,L(16,29))): merge(o,edge_any(f,p,h,edge='r',rowre=r'^\d+$'))
    D=bypred(o,num);print(len(o),{c:round(sum(d.values()),4) for c,d in D.items()})
    B=dict(zip(map(str,range(1,32)),[.0002,.0251,.0145,.0016,.0336,.007,.0099,.0059,.0119,.0097,.0017,.0052,.29,.065,.001,.0278,.0116,.208,1.257,7.3938,.244,8.724,10.8328,.0006,.0008,1.157,.1771,40,9.636,32,15.075]))
    Q=dict(zip(map(str,range(1,32)),[73.69,12.19,5.44,9.64,13.5,5.31,4.6,15.53,19.61,7.8,17.59,9.89,7.44,10.31,31.81,20,10,24.76,7.22,14.64,14.64,15,3.55,3.5,3.5,18.33,15.86,57.7,29,0,0]))
    T=dict(zip(map(str,range(1,32)),[4.49,4.3,5.13,4.75,4.76,4.71,4.37,4.86,4.85,4.58,4.5,4.2,4.57,4.27,4.81,4.44,4.76,3.03,3.6,2.96,2.96,3.05,4.02,3.99,3.5,3.86,4.4,2,3.01,1,1]))
    g={'seabirds':[1],'baleen-whales':[2],'deep-diving-whales':[3],'killer-whales':[4],'small-dolphins-and-whales':[5],'swordfish-and-marlins':[6,7],'large-tunas':[8,10,11],'small-tunas':[9,12],'other-offshore-hunters':[13],'mackerels-and-wahoo':[14,15],'dolphinfish':[16],'pelagic-sharks':[17],'flyingfish':[18],'coastal-hunters':[19],'small-offshore-fishes':[20],'small-coastal-fishes':[21],'lanternfishes':[22],'large-midwater-fishes':[23],'sea-turtles':[24,25],'small-squids':[26],'large-squids':[27],'small-zooplankton':[28],'large-zooplankton':[29],'phytoplankton':[30],'detritus':[31]}
    q={k:B[k]*Q[k] or 1e-9 for k in B};tl={n:round(sum(T[str(k)]*q[str(k)] for k in v)/sum(q[str(k)] for k in v),2) for n,v in g.items()}
    compare('lesser-antilles-pelagic-ecopath',D,{str(k):n for n,v in g.items() for k in v},q,tol=6e-5,tl=tl)
def bamboung():
    import re
    f=SRC+'/bamboung/src';t=subprocess.run(['pdftotext','-layout','-f','61','-l','64',f,'-'],capture_output=True,text=True).stdout
    G=['Requins','Dauphins','Oiseaux','Raies','Otolithes','Barracudas','Grand capitaine','Vivaneaux','Tétrodon','Petit capitaine','Pompaneau','Carangues','Mâchoirons','Elops','Breton','Sole-langue','Sardinelle','Gerres','Ethmalose','Mulets','Pomadasys','Tilapias','Petits benthoph','Crevettes','Crabes','Macrobenthos','Meiobenthos','Zooplancton','Phytoplancton','Microphytobenth','Detritus','Import']
    D={};base=0;hdrs=[]
    for blk in re.split(r'mod[èe]le 2003 ',t)[1:]:
        L=blk.split('\n');hdrs.append(L[0]);n=0;R={}
        for l in L[1:]:
            for g in G:
                if l.strip().startswith(g):
                    v=re.findall(r'(?<=\s)\d+(?:[.,]\d+)?(?=\s|$)',l[len(g):].replace(' + ','   ').replace(' +','  '));(v and g not in R) and R.__setitem__(g,[float(x.replace(',','.')) for x in v])
        n=max(len(v) for v in R.values());bad={g:len(v) for g,v in R.items() if len(v)!=n}
        if bad: print('ragged',n,bad)
        for i in range(n): D[G[base+i]]={g:R[g][i] for g in R if R[g][i]}
        base+=n
    pages=t.split('\f')
    for pg in pages[1:4]:
        rows=[[float(x) for x in l.split()] for l in pg.split('\n') if re.fullmatch(r'\s*\d[\d.]*(\s+\d[\d.]*)+\s*',l)]
        assert len(rows)==33,len(rows)
        for i in range(len(rows[0])): D[G[base+i]]={G[r]:rows[r][i] for r in range(32) if rows[r][i]}
        base+=len(rows[0])
    print(hdrs,base);print({c:round(sum(d.values()),4) for c,d in D.items()})
    ids=dict(zip(G,'sharks dolphins birds rays croakers-catfish barracudas threadfin snappers-groupers puffers-pompanos jacks-grunts puffers-pompanos jacks-grunts croakers-catfish ladyfish flatfish-moonies flatfish-moonies sardinellas small-benthic-fish ethmalose mullets small-benthic-fish tilapias small-benthic-fish shrimps crabs macrobenthos meiobenthos zooplankton phytoplankton microphytobenthos detritus'.split()))
    for d in D.values(): d.pop('Import',None)
    compare('bamboung',D,ids)
    BQ=dict(zip(G,[.004*4.991,1,1,1,1.26*7.124,1.87*7.613,2.77*4.035,.76*4.83,1.22*6.153,1.24*9.493,.79*6.411,.75*20.308,7.01*9.729,1,.66*18.269,.8*6.513,1,3.35*13.636,1,1,1.88*9.939,1,1,1,1,1,1,1,1,1,1]))
if __name__=='__main__':
    for f in sys.argv[2:]: globals()[f]()
