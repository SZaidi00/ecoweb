import sys,re,subprocess
from autopool import *
pdf=sys.argv[1]
def basic(p,n):
    t=subprocess.run(['pdftotext','-layout','-f',str(p),'-l',str(p),pdf,'-'],capture_output=True,text=True).stdout;q={};tl={};nm={}
    for l in t.split('\n'):
        m=re.match(r'^\s*(\d+)\s+([A-Z][A-Za-z\. *]+?)\s{2,}(.*)$',l)
        if m and int(m[1])<=n:
            f=[float(x) for x in re.findall(r'\d+\.\d+',m[3])];g=int(m[1]);nm[g]=m[2];tl[g]=f[0]
            if len(f)>3 and g not in(40,41,42): q[g]=f[1]*f[3]
    return q,tl,nm
for w,p,pp,n in(('ebrie-lagoon-ecopath',46,(48,49),42),('nokoue-lagoon-ecopath',47,(50,),31)):
    q,tl,nm=basic(p,n);D,N=tables(pdf,pp,n);print(w,len(nm),sum(map(len,D.values())),{c:round(sum(d.values()),3) for c,d in sorted(D.items()) if abs(sum(d.values())-1)>.0011})
    M=automap(w,nm,{37:'molluscs'} if n==42 else {26:'molluscs',15:'eleotris-sleepers'});print('barracuda fish prey',sum(1 for p in D[1] if p<35));compare(w,D,M,q=q,tol=6e-4)
