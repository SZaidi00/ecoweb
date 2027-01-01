"""Independent removal calculation. usage: casc.py WEB NODE [...]  prints collapsed/severe/stressed by wave"""
import json,glob,sys
def load(w): return json.load(open(glob.glob(f'data/webs/*/{w}.json')[0]))
def run(d,x):
    ids=[n['id'] for n in d['nodes']];S={}
    for i in ids:
        L=[e for e in d['edges'] if e['predator']==i];s=sum(e.get('weight',0) for e in L);q=sum('qualitative' in e for e in L);r=max(0,1-s) if q else 0;t=s+r
        S[i]=[(e['prey'],((r/q) if 'qualitative' in e else e['weight'])/t if t else 0) for e in L]
    gone={x};waves=[];lost=lambda i:round(sum(v for p,v in S[i] if p in gone),6)
    while True:
        a=[i for i in ids if i not in gone and lost(i)>.7]
        if not a: break
        waves.append(a);gone|=set(a)
    f={i:lost(i) for i in ids if i not in gone and lost(i)>0}
    return waves,{i:v for i,v in f.items() if v>=.3},{i:v for i,v in f.items() if v<.3}
if __name__=='__main__':
    d=load(sys.argv[1])
    for x in sys.argv[2:] or [n['id'] for n in d['nodes']]:
        w,s,t=run(d,x);print(x,'| collapses',sum(map(len,w)),w,'| severe',s,'| stressed',t)
