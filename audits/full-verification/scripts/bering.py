"""eastern-/western-bering-sea vs NOAA-TM-AFSC-130 tables B4 / B5 (diet), read by word position. usage: PDF WEB"""
import sys,os,re,subprocess,collections,html
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from matrix_lib import web
pdf,wid=sys.argv[1:3];E=wid.startswith('eastern')
raw=subprocess.run(['pdftotext','-bbox',pdf,'-'],capture_output=True,text=True).stdout.split('<page ')[1:]
def words(p): return [(float(a),float(b),float(c),float(d),html.unescape(t)) for a,b,c,d,t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',p)]
tag='B4' if E else 'B5';pg=[p for p in raw if re.search(r'>Table</word>\s*<word[^>]*>'+tag,p) and '>Prey<' in p];print('pages',len(pg))
D=collections.defaultdict(dict);names={};S={}
for p in pg:
    w=words(p);ys=collections.defaultdict(list)
    rot=max(x[3] for x in w)
    for x in w: ys[round((x[1]+x[3])/2)].append(x)
    keys=sorted(ys);L=[];
    for k in keys:
        if L and k-L[-1][0]<=3: L[-1][1].extend(ys[k])
        else: L.append([k,list(ys[k])])
    L=[sorted(v) for k,v in L];hd=next(l for l in L if any(x[4]=='Prey' for x in l));cols=[(( x[0]+x[2])/2,x[2],int(x[4])) for x in hd if x[4].isdigit()]
    if not cols:
        i=L.index(hd);cols=[((x[0]+x[2])/2,x[2],int(x[4])) for x in L[i+1] if x[4].isdigit()]
    left=min(c[0] for c in cols)-14
    for l in L[L.index(hd)+1:]:
        nm=' '.join(x[4] for x in l if x[0]<left-1 and not re.fullmatch(r'\d+',x[4]));num=[x for x in l if x[0]>=left-1 and re.fullmatch(r'[\d.]+',x[4])]
        if not nm: continue
        for x in num:
            c=min(cols,key=lambda c:abs(c[0]-(x[0]+x[2])/2));(S if nm.startswith('Sum') else D[nm])[c[2] if nm.startswith('Sum') else c[2]]=float(x[4])
print('rows',list(D));bad={c:(round(sum(D[n].get(c,0) for n in D),3),S.get(c)) for c in range(1,40) if any(c in D[n] for n in D)};print('column sums',{c:v for c,v in bad.items() if abs(v[0]-1)>.006})
NE={'Baleen':'baleen-whales','Toothed':'toothed-whales','Sperm':'toothed-whales','Walrus':'walrus-bearded-seals','Seals':'seals','Steller':'steller-sea-lions','Seabirds':'seabirds','Adult':'adult-pollock','Juv':'juvenile-pollock','P. cod':'pacific-cod','P. hal':'flatfishes','Greenl':'flatfishes','Arrow':'flatfishes','Small fl':'flatfishes','Skates':'skates-sculpins','Sculp':'skates-sculpins','Sable':'deepwater-fishes','Rockf':'deepwater-fishes','Macr':'deepwater-fishes','Zoar':'deepwater-fishes','Tanner':'crabs','Snow':'crabs','King':'crabs','Shrimp':'shrimp','Epif':'benthic-invertebrates','Infa':'benthic-invertebrates','Benthic amph':'benthic-amphipods','P. herr':'pacific-herring','P. salm':'pacific-salmon','Ceph':'cephalopods','Forage':'forage-fish','Jelly':'jellyfish','Large':'large-zooplankton','Copep':'copepods','Phyto':'phytoplankton','Pelagic d':'detritus','Benthic d':'detritus','Detrital':'detritus'}
order=[n for n in D] ;f=lambda n:next((v for k,v in NE.items() if n.startswith(k)),None)
full=['Baleen','Toothed','Sperm','Walrus','Seals','Steller','Seabirds','Adult','Juv','P. cod','P. hal','Greenl','Arrow','Small fl','Skates','Sculp']+(['Sable','Rockf'] if E else [])+['Macr','Zoar','Tanner','Snow','King','Shrimp','Epif','Infa','Benthic amph','P. herr','P. salm','Ceph','Forage','Jelly','Large','Copep','Phyto','Pelagic d','Benthic d','Detrital']
num={i+1:NE[k] for i,k in enumerate(full)};Q={}
if not E:
    t=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout;t=t[t.index('Appendix Table B2. ECO'):t.index('Appendix Table B3. ECO')];pass
    for a in sys.argv[3:]: k,v=a.split('=');Q[int(k)]=float(v)
P=collections.defaultdict(float);mem=collections.defaultdict(list)
for i in num:
    if any(i in D[n] for n in D): mem[num[i]].append(i)
for g,m in mem.items():
    q=[Q.get(i,1) for i in m]
    for i,z in zip(m,q):
        for n in D:
            if f(n): P[f(n),g]+=D[n].get(i,0)*z/sum(q)
W=web(wid);X={(e['prey'],e['predator']):e.get('weight') for e in W['edges']};_all=dict(P);P={k:v for k,v in P.items() if v>0 and k[0]!=k[1]}
print('self',{k[0]:round(v,4) for k,v in P.items() if k[0]==k[1] and v>0} if 0 else {k[0]:round(v,4) for k,v in _all.items() if k[0]==k[1] and v>0});print('src',len(P),'web',len(X),'missing',{k:round(v,5) for k,v in P.items() if k not in X},'extra',{k:X[k] for k in X if k not in P});print('diff',{k:(X[k],round(P[k],4)) for k in X if k in P and abs(X[k]-P[k])>.0011})
