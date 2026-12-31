"""eco.py WEB MODEL [seq=node ...] -- rebuild an EcoBase web from the EcoBase model file (mirror: idocarmel1/globalpprestimation).
Pools: prey add; predator columns averaged by consumption (B*Q/B) and, as a second try, equally."""
import json,glob,sys,html
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from autopool import automap
from matrix_lib import web,compare
R='/home/user/idocarmel1/globalpprestimation/common_reference_data/ecobase/models/'
F=lambda x:None if x in(None,'-9999','') else float(x)
def load(n):
    g=json.load(open(glob.glob(f'{R}{n}_{n}_*.json')[0]))['group'];N={};D={};A={}
    for x in g:
        s=int(x['group_seq']);N[s]=html.unescape(x['group_name']).strip();d=(x.get('diet_descr')or{}).get('diet') or []
        if isinstance(d,dict): d=[d]
        dd={}
        for z in d:
            v=float(z['proportion'])
            if v>0: dd[int(z['prey_seq'])]=dd.get(int(z['prey_seq']),0)+v
        A[s]={k:F(x[k]) for k in('biomass','pb','qb','ee','pp','diet_imp','export','respiration','gs')}
        if dd and (A[s]['qb'] or 0)>0 : D[s]=dd
    return N,D,A
def tl(N,D):
    t={i:1. for i in N}
    for _ in range(3000):
        for i,d in D.items():
            s=sum(d.values());t[i]=1+sum(t[p]*v for p,v in d.items())/(s if s else 1)
    return t
if __name__=='__main__':
    w,n=sys.argv[1:3];fix={};fl=[a for a in sys.argv[3:] if a.startswith('-')]
    for a in sys.argv[3:]:
        if '=' in a:
            k,v=a.split('=')
            for q in k.split(','): fix[int(q)]=v
    N,D,A=load(n)
    if '-l' in fl:
        t=tl(N,D)
        for i in sorted(N): print(i,N[i],'TL',round(t[i],2),'B',A[i]['biomass'],'QB',A[i]['qb'],'sum',round(sum(D.get(i,{}).values()),3),'imp',A[i]['diet_imp'])
    M=automap(w,dict(sorted(N.items())),fix);q={i:(A[i]['biomass'] or 0)*(A[i]['qb'] or 0) for i in D}
    if '-q' in fl: compare(w,D,M,q=q,tl=tl(N,D))
    else: compare(w,D,M,tl=tl(N,D))
    if '-b' in fl:
        W=web(w);
        for x in W['nodes']:
            b=(x.get('metrics')or{}).get('biomass')
            if b is not None:
                s=sum(A[i]['biomass'] or 0 for i in M if M[i]==x['id'])
                if abs(s-b)>max(1e-3,.005*abs(b)): print('  biomass',x['id'],b,round(s,5))
    # official balanced trophic levels, pooled by consumption
    J=json.load(open(R.replace('models/','source_data/model_datas.json')));r=(J.get(str(n)) or {}).get('group') or []
    T={int(x['group_seq']):float(x['tl']) for x in r if x.get('tl')};BO={int(x['group_seq']):(float(x['biomass'] or 0),float(x['qb'] or 0)) for x in r}
    W=web(w);bad=[]
    for x in W['nodes']:
        g=[i for i in M if M[i]==x['id'] and i in T]
        if not g: continue
        qs=[BO[i][0]*max(BO[i][1],0) for i in g];s=sum(qs)
        q_=sum(a*T[i] for a,i in zip(qs,g))/s if s else 1.;eq=sum(T[i] for i in g)/len(g);bs=sum(BO[i][0] for i in g);bw=sum(BO[i][0]*T[i] for i in g)/bs if bs else 0
        if abs(x['trophicLevel']-q_)>.0061: bad.append((x['id'],x['trophicLevel'],'Q',round(q_,3),'mean',round(eq,3),'B',round(bw,3)))
    print('  official TL: nodes checked',len(W['nodes']),'differ',bad)
    print('  own recursion vs official max diff',round(max([abs(tl(N,D)[i]-T[i]) for i in D if i in T] or [9]),4), 'import groups',sum((A[i]['diet_imp'] or 0)>0 for i in N))
