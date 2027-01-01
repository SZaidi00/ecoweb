"""azerbaijan-tetrapod-mosaic from Zenodo 5759911 + TETRA-EU names + Natural Earth. usage: DIR(master.pkl, RData, img, vat.dbf, ne.json) SPECIES_CODES.csv  (venv: rdata rasterio pyproj shapely pandas)"""
import sys,os,re,csv,json,struct,collections,numpy as np,pandas as pd,rdata,rasterio
from pyproj import Transformer;from shapely.geometry import shape,Point;from shapely.prepared import prep
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from matrix_lib import web
D=sys.argv[1]
b=rdata.read_rda(D+'/BARMdiet_binFUNDLINKS_50.RData')['BARMdiet.binary'];B=pd.DataFrame(b.values,index=[str(x) for x in b.coords['dim_0'].values],columns=[str(x) for x in b.coords['dim_1'].values])
M=pd.read_pickle(D+'/master.pkl');pc=[c for c in M.columns if 'age' in c.lower()][0];M=M.set_index(pc);print('master',M.shape)
r=rasterio.open(D+'/reference_grid_10km.img');a=r.read(1);d=open(D+'/reference_grid_10km.img.vat.dbf','rb').read();n,h,l=struct.unpack('<IHH',d[4:12])
V={int(d[h+k*l+1:h+k*l+11]):d[h+k*l+30:h+k*l+40].decode().strip() for k in range(n)}
az=prep(shape([f for f in json.load(open(D+'/ne.json'))['features'] if f['properties']['ADMIN']=='Azerbaijan'][0]['geometry']))
T=Transformer.from_crs(3035,4326,always_xy=True);C=[]
for i,j in zip(*np.where(a<2**31-1)):
    x,y=r.xy(i,j)
    if x>7.3e6-1.2e6 and y<2.9e6:
        lo,la=T.transform(x,y)
        if 44<lo<51 and 38<la<42.2 and az.contains(Point(lo,la)): C.append((V[int(a[i,j])],lo,la))
print('cells',len(C),'mean lat %.4f lon %.4f'%(np.mean([c[2] for c in C]),np.mean([c[1] for c in C])),'bbox',min(c[1] for c in C),max(c[1] for c in C),min(c[2] for c in C),max(c[2] for c in C))
P=M.loc[[c[0] for c in C if c[0] in M.index]];print('in master',len(P))
P=P.apply(pd.to_numeric,errors='coerce').fillna(0).astype('int32');sp=[c for c in P.columns if P[c].sum()>0];miss=[c for c in sp if c not in B.columns];sp=[c for c in sp if c in B.columns]
print('species',len(sp),'not in diet table',miss)
q=(P[sp].values>0).astype('int32');co=(q.T@q)>0
S=B.loc[sp,sp].values>0;print('cannibal flags',int(np.diag(S).sum()));np.fill_diagonal(S,False);L=S&co;print('realised species links',int(L.sum()),'before shared-cell rule',int(S.sum()))
W=web('azerbaijan-tetrapod-mosaic');nm={}
for x in csv.DictReader(open(sys.argv[2],encoding='latin1'),delimiter=';' if ';' in open(sys.argv[2],encoding='latin1').readline() else ','):
    k=list(x);nm[x.get('Species ID') or x[k[0]]]=x.get('Species') or x[k[1]]
G={};un=[]
for z in W['nodes']:
    m=re.search(r'pooling (\d+) species \((.*?)[;)]',z['description'])
    if m:
        for s in m[2].split(','): G[s.strip()]=z['id']
code={}
for c in sp:
    g=G.get((nm.get(c) or '').replace('_',' ').strip())
    if g: code[c]=g
    else: un.append((c,nm.get(c)))
print('named in web',len(G),'codes matched',len(code),'unmatched',un,'web names unused',sorted(set(G)-{(nm.get(c) or '').replace('_',' ').strip() for c in sp})[:9])
if len(un)==1: code[un[0][0]]='woodpeckers-insectivores'
E=collections.Counter()
for i,j in zip(*np.where(L)):
    p,c=code.get(sp[j]),code.get(sp[i])
    if p and c: E[p,c]+=1
base={'OtherPlantParts':'plant-foliage','SeedsNutsGrains':'seeds-grains','Fruits':'fruits-berries','Invertebrates':'invertebrates','Fish':'fish-prey'};R=set()
for f,nn in base.items():
    for c in sp:
        if B.loc[c,f]>0 and c in code: R.add((nn,code[c]))
cross={k for k in E if k[0]!=k[1]};w={(e['prey'],e['predator']) for e in W['edges']}
print('within',sum(v for k,v in E.items() if k[0]==k[1]),'cross',sum(v for k,v in E.items() if k[0]!=k[1]),'guild links',len(cross),'food links',len(R),'web',len(w));print('missing',{k:E[k] for k in (cross|R)-w},'extra',w-cross-R)
