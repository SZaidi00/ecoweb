"""sumatra-rainforest-energy-web: own numpy version of the published method (Potapov et al. 2024, figshare 24648438). usage: DIR (needs numpy scipy pandas openpyxl)"""
import sys,os,collections,warnings,numpy as np,pandas as pd
from scipy.stats import norm
warnings.simplefilter('ignore');sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from matrix_lib import web
D=sys.argv[1];rd=lambda f,s:pd.ExcelFile(f'{D}/{f}.xlsx').parse(s)
A=rd('Data_All_raw','Raw data');A=A[A.System=='F'];M=rd('Data_metabolicRates','Raw_metabolicRates').set_index('MetabolicType');RS=rd('Data_Resources','Data_Resources')
P={'canopy-hunters':['Canopy.Diptera','Canopy.Parasitic Hymenoptera','Canopy.Coleoptera_Staphylinidae'],'canopy-spiders':['Canopy.Araneae'],'insect-birds':['Invertebrate.aboveground','Invertebrate.ground','Invertebrate.multistrata'],'omnivore-birds':['Omnivore.aboveground','Omnivore.ground'],'fruit-birds':['FruiNect.aboveground.big','FruiNect.aboveground.small'],'canopy-ants':['Canopy.Formicidae'],'canopy-mixed':['Canopy.Coleoptera_Elateridae','Canopy.Coleoptera_Other','Canopy.Hemiptera','Canopy.Orthoptera','Canopy.Acari'],'canopy-plant-eaters':['Canopy.Blattodea','Canopy.Coleoptera_Chrysomelidae','Canopy.Coleoptera_Curculionidae','Canopy.Collembola','Canopy.Lepidoptera','Canopy.Psocoptera','Canopy.Thysanoptera'],'centipedes':['Chilopoda'],'ground-ants':['Formicidae_Predators/scavengers'],'soil-arachnids':['Araneae','Opiliones','Pseudoscorpiones','Schizomida'],'predatory-mites':['Mesostigmata','Prostigmata'],'other-soil-hunters':['Diptera','Diplura_Predators','Hemiptera_Heteroptera predators','Hymenoptera_Parasitoids'],'soil-beetles':['Coleoptera_Predators','Coleoptera_Herbivores','Coleoptera_Decomposers'],'cockroaches-termites':['Blattodea','Termites'],'springtails-kin':['Collembola','Protura','Pauropoda','Symphyla','Diplura_Detritivores','Psocoptera'],'moss-mites':['Oribatida'],'soil-plant-eaters':['Hemiptera_Auchenorrhyncha','Hemiptera_Heteroptera herbivores','Hemiptera_Sternorrhyncha','Lepidoptera','Orthoptera','Thysanoptera'],'millipedes-woodlice':['Diplopoda','Isopoda'],'earthworms':['Lumbricina'],'plants':['Resources: Living plant material'],'litter':['Resources: Leaf and root litter'],'soil-matter':['Resources: Soil organic matter'],'bacteria':['Resources: Bacteria'],'fungi':['Resources: Fungi']}
nd={g:k for k,v in P.items() for g in v};G=set(A.Guild.str.strip())|set(RS.Guild);print('groups',len(G),'mapped once',len(nd)==sum(map(len,P.values())),'unmapped',G-set(nd),'unknown',set(nd)-G)
ef=lambda n:round(float(np.exp(.471*n*100-2.097)/(1+np.exp(.471*n*100-2.097))),2)
F=collections.Counter();TLs=collections.defaultdict(list);bm=collections.Counter();ab=be=0
for pl,L in A.groupby('Plot'):
    r=pd.concat([L,RS],ignore_index=True);g=[x.strip() for x in r.Guild];n=len(r);res=np.array(r.Group=='Resource');ver=np.array(r.Group=='Birds');inv=~res&~ver
    c=lambda k:np.array(r[k],float);mm,ms=c('MassMean_mg'),c('MassSD_mg');pm=np.where(res,1,mm-2*c('PPMRopt'));ps=np.where(res,1,np.maximum(1,1.5*ms));O=np.ones((n,n))
    for i in np.where(~res)[0]:
        for j in np.where(~res)[0]:
            x=np.linspace(min(mm[i]-8*ms[i],pm[j]-8*ps[j]),max(mm[i]+8*ms[i],pm[j]+8*ps[j]),4001);O[i,j]=round(np.trapezoid(np.minimum(norm.pdf(x,mm[i],ms[i]),norm.pdf(x,pm[j],ps[j])),x),3)
    S=np.array([c(k) for k in('above','epi','hemi','eu')]);Y=1-np.nansum(np.abs(S[:,:,None]-S[:,None,:]),0)/np.nansum(S[:,:,None]+S[:,None,:],0)
    B=c('Biomass_mg_sqm');b=np.round(np.sqrt(B/np.nansum(B)),5)/1.6455
    X=np.nan_to_num(O*c('Protection')[:,None]*Y*b[:,None]);X[res]=0;s=X.sum(0);X=X/np.where(s>0,s,1);a=lambda k:np.nan_to_num(np.where(c(k)==.5,.2,c(k)))
    X[ver]*=a('Vert');X[inv]*=a('Invt');ri=np.where(res)[0]
    for i,k in zip(ri,'PLSBF'): X[i]=a(k)
    X[np.diag_indices(n)]*=.25;s=X.sum(0);X=X/np.where(s>0,s,1);X[:,res]=0;X=np.round(X,5)
    m=M.reindex(r.MetabolicType);T=273.15+25.2;W=np.nan_to_num(np.exp(m.ln_i0_watt.values+m.PerMass_Exponent.values*np.log(10**mm/1000)-m.E.values/(m.Boltzmann_eVK.values*T)));W[res]=0
    e=np.array([ef(v) for v in c('Proportion.N')]);cs=X.sum(0);X=X/np.where(cs>0,cs,1);f=np.linalg.solve(np.diag(X.T@e+(cs==0))-X,W*np.nan_to_num(B)/1000);Q=X*f*1000
    t=Q/np.where(Q.sum(0)>0,Q.sum(0),1);base=np.array([2. if x in('Resources: Bacteria','Resources: Fungi') else 1. for x in g]);tl=np.linalg.solve(np.eye(n)-t.T,base)
    for i in range(n):
        bm[nd[g[i]]]+=0 if res[i] else B[i]/8000;TLs[nd[g[i]]].append((tl[i],Q[:,i].sum()))
        for j in range(n):
            if Q[i,j]>0: F[nd[g[i]],nd[g[j]]]+=Q[i,j]/8
    q=Q.sum(0);can=np.array([x=='Canopy arthropods' or x=='Birds' for x in r.Group]);ab+=q[can].sum()/8;be+=q[~can].sum()/8
tot=collections.Counter()
for (i,j),v in F.items(): tot[j]+=v
print('energy above %.1f below %.1f'%(ab,be),'springtail share %.3f'%(tot['springtails-kin']/sum(tot.values())),'earthworm weight share %.3f'%(bm['earthworms']/sum(bm.values())))
Q={k:v/tot[k[1]] for k,v in F.items()};print('self %',{k[0]:round(100*v,2) for k,v in Q.items() if k[0]==k[1]});W=web('sumatra-rainforest-energy-web');E={(a['prey'],a['predator']):a['weight'] for a in W['edges']}
Q={k:v for k,v in Q.items() if k[0]!=k[1]};miss={k:round(v,6) for k,v in Q.items() if k not in E};print('links',len(E),'extra',set(E)-set(Q),'missing >0.0005',{k:v for k,v in miss.items() if v>.0005},'\nsmall ones',len(miss),sorted(miss))
d=sorted([(abs(E[k]-Q[k]),k,E[k],round(Q[k],4)) for k in E if k in Q],reverse=True);print('max diffs',d[:8],'over .001:',sum(x[0]>.001 for x in d))
for x in W['nodes']:
    v=TLs[x['id']];w=sum(b for a,b in v);t=sum(a*b for a,b in v)/w if w else v[0][0];b=(x.get('metrics') or {}).get('biomass')
    if abs(t-x['trophicLevel'])>.011 or(b and abs(b-bm[x['id']])>.0006): print('  node',x['id'],x['trophicLevel'],round(t,3),b,round(bm[x['id']],4))
