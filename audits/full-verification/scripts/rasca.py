"""rasca-forest-soil: own numpy version of the published method (Henneron et al., figshare 31700881). usage: WORKBOOK PLOT   (needs numpy, scipy)"""
import sys,os,math,collections,numpy as np
from scipy.integrate import quad;from scipy.stats import norm
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from xl import sheets;from matrix_lib import web
S=sheets(sys.argv[1]);h=S['trophic.nodes'][0];T=[r+['']*(len(h)-len(r)) for r in S['trophic.nodes'][1:] if r and r[0].isdigit()];C=lambda n:[r[h.index(n)] for r in T]
f=lambda x:float(x) if x not in('','NA') else np.nan
n=len(T);G=C('TrophicGroup');nam=C('TrophicGuild');cat=C('BroadCategory');b=[i for i in range(n) if cat[i]=='Resource'];m=[i for i in range(n) if cat[i]=='Microbes'];fa=[i for i in range(n) if i not in b+m]
print(n,'guilds',len(b),'resources',len(m),'microbes',len(fa),'fauna')
RC=['LivR','PR','LLit','RLit','WLit','S','BaGn','BaGp','FuM','FuS','FuW','FuP','Fa'];R=np.nan_to_num(np.array([[f(x) for x in C(c)] for c in RC]))
one=R[[0,1,2,3,4,6,7,8,9,10,11]]==1;omn=[i for i in fa if one[:,i].any() and R[12,i]==1]
R[R==.5]=.2
with np.errstate(all='ignore'):
    R=R/R.sum(0)
    for i in omn: R[:12,i]=.5*R[:12,i]/R[:12,i].sum()
for i in omn: R[12,i]=.5
R=np.nan_to_num(R)
MM=np.array([f(x) for x in C('MassMean')]);SD=np.array([f(x) for x in C('MassSD')]);opt=(0.330-.159*MM)*np.array([f(x) for x in C('PPMRopt')]);pm=MM-opt;ps=SD*np.array([f(x) for x in C('PPMRwidth')])
O=np.ones((n,n))
for r in range(n):
    for c in range(n):
        if not math.isnan(MM[r]) and not math.isnan(MM[c]):
            x=np.linspace(min(MM[r]-9*SD[r],pm[c]-9*ps[c]),max(MM[r]+9*SD[r],pm[c]+9*ps[c]),20001);O[r,c]=round(np.trapezoid(np.minimum(norm.pdf(x,MM[r],SD[r]),norm.pdf(x,pm[c],ps[c])),x),3)
pr=np.prod([[f(x) for x in C(k)] for k in('Carnivore','Agility','PhysicalProtection','Metabolites')],axis=0)
V=np.nan_to_num(np.array([[f(x) for x in C(k)] for k in('epi','hemi','eu')]));Sp=np.array([[1-np.abs(V[:,i]-V[:,j]).sum()/(V[:,i]+V[:,j]).sum() for j in range(n)] for i in range(n)])
H=S['food.web.biomass'][0];Q=[r for r in S['food.web.biomass'][1:] if len(r)>1 and r[1]==sys.argv[2]];Q.sort(key=lambda r:int(r[H.index('Trophic.numb')]));g=lambda k:np.array([f(r[H.index(k)]) for r in Q]);print('rows',len(Q),'order ok',[int(r[H.index('Trophic.numb')]) for r in Q]==[int(x[0]) for x in T])
B=g('Dry.biomass');A=B[:,None]*O*pr[:,None]*Sp
def sc(ix,pref):
    X=A[ix]*(R[ix] if pref else 1);s=np.nansum(X,0);w=R[ix].sum(0) if pref else R[12]
    with np.errstate(all='ignore'): A[ix]=X/s*w
sc(b,1);sc(m,1);sc(fa,0);A=np.nan_to_num(A);print('column sums',{round(x,6) for x in A.sum(0)})
L=.471*g('PropN')*100-2.097;e=np.exp(L)/(1+np.exp(L));t=np.mean(g('Soil.Temp'));T0=293.15;k=(t-T0)/(.00008617343*t*T0);z=lambda a:math.exp(a)*math.exp(.164*k)/(1+math.exp(a)*math.exp(.164*k))
for i in range(n):
    e[i]+= z(.179)-.545 if i==0 else z(-1.670)-.158 if 2<=i<=5 else z(2.266)-.906
e[1]=1;Ef=np.ones((n,n));Ef[:,len(b)+len(m):]=e[:,None];Ef[A==0]=0
cs=A.sum(0);D=A/np.where(cs>0,cs,1);U=D*Ef;v=U.sum(0)+(cs==0);F=np.linalg.solve(np.diag(v)-D,g('Met.rate.J'));X=D*F;print('negative flux',(F<-1e-9).any(),'total flux %.2f'%X.sum())
N=dict(zip(['Living plant roots','Photosynthates and rhizodeposits','Litter','Soil organic matter'],['living-plant-roots','rhizodeposits','litter','soil-organic-matter']));W=web('rasca-forest-soil');ids={x['id'] for x in W['nodes']}
for x in set(G)-set(N): N[x]=next(i for i in ids if i==x.lower().replace(' ','-') or i==x.lower().replace('plant pathogen','plant-pathogen').replace(' ','-'))
P=collections.Counter();tot=collections.Counter()
for i in range(n):
    for j in range(n):
        if X[i,j]>0: P[N[G[i]],N[G[j]]]+=X[i,j];tot[N[G[j]]]+=X[i,j]
E={(a['prey'],a['predator']):a['weight'] for a in W['edges']};M={k:v/tot[k[1]] for k,v in P.items()}
print('self',{k[0]:round(100*v,2) for k,v in M.items() if k[0]==k[1]});K={k:v for k,v in M.items() if k[0]!=k[1]}
print('links',len(K),'web',len(E),'missing',{k:v for k,v in K.items() if k not in E},'extra',set(E)-set(K));d=[(k,E[k],round(K[k],5)) for k in E if k in K and abs(E[k]-K[k])>6e-4 and not(E[k]==.001 and K[k]<.001)];print('different',len(d),d[:12])
bm=collections.Counter()
for i in range(n): bm[N[G[i]]]+=0 if math.isnan(B[i]) else B[i]
print('biomass',[(x['id'],x['metrics']['biomass'],round(bm[x['id']],3)) for x in W['nodes'] if x.get('metrics') and abs(x['metrics']['biomass']-bm[x['id']])>.006*max(1,bm[x['id']])])
