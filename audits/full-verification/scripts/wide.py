"""Webs whose open original prints a one-to-one matrix: Sirinhaem, Eritrea, Leyte."""
import sys
from autopool import *
S=sys.argv[1]
def go(web,pdf,pages,n,rot=0,fix={},tol=6e-4,**k):
    D,N=tables(S+'/dl/'+pdf,pages,n,rot=rot,**k)
    print(web,sum(map(len,D.values())),'cells; columns not 1:',{c:round(sum(d.values()),3) for c,d in sorted(D.items()) if abs(sum(d.values())-1)>.0025})
    M=automap(web,N,fix);compare(web,D,M,tol=tol);return D,N,M
if __name__=='__main__':
    go('sirinhaem-estuary','sirinhaem',(30,),25,numre=r'^\d\.\d+$')
