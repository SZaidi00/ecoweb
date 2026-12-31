"""scor.py -- read a SCOR network file: names, living count, biomass, flows {(i,j):v}"""
def read(p):
    L=[l.rstrip() for l in open(p,encoding='latin-1')];n,l=map(int,L[1].split()[:2]);names=[x.strip() for x in L[2:2+n]];k=2+n;V=[];cur=[]
    for s in L[k:]:
        t=s.split()
        if not t: continue
        if t[0]=='-1': V.append(cur);cur=[];continue
        cur.append(t)
    vec=lambda r:{int(a):float(b) for a,b in (x[:2] for x in r)}
    F={(int(a),int(b)):float(c) for a,b,c in (x[:3] for x in V[4])}
    return names,l,vec(V[0]),F,[vec(x) for x in V[1:4]]
if __name__=='__main__':
    import sys
    for p in sys.argv[1:]:
        n,l,B,F,_=read(p);print(p.split('/')[-1],len(n),l,len(F));print([(i+1,x,B.get(i+1)) for i,x in enumerate(n)])
