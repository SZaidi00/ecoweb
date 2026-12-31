"""Shared helpers: read a numbered diet matrix by word position from PDF pages; map source groups to web nodes by the names in the page's own text; compare."""
import re,sys
from pdf_matrix import words,rows
from matrix_lib import web,compare
from rebuild import cands
NUM=r'^[<(]?-?\d*[.,]\d+\)?%?$|^\d+%?$'
def val(s):
    s=re.sub(r'[<()%]','',s).replace(',','.')
    try: return float(s)
    except ValueError: return None
def tables(pdf,pages,nmax,rot=False,tol=4,maxd=14,align='c',ymin=0,ymax=1e9,xname=None,hdrmin=5,numre=NUM,start_zero=False,carry=False):
    """header row = a row of >=hdrmin increasing integers; data rows start with their number 1..nmax"""
    D={};N={};clash=[]
    cols=None
    for pg in pages:
        if not carry: cols=None
        for y,r in rows([q for q in words(pdf,pg,rot)],tol):
            if y<ymin or y>ymax: continue
            t=[q[4] for q in r];ints=[(q,int(q[4])) for q in r if re.match(r'^\d+$',q[4]) and int(q[4])<=nmax]
            seq=[i for _,i in ints]
            if len(ints)>=hdrmin and len(ints)>=.8*len([x for x in t if re.match(r'^[\d.,]+$',x)]) and seq==sorted(seq) and len(set(seq))==len(seq) and seq[-1]-seq[0]>=len(seq)-1 and not any('.' in x for x in t if re.match(r'^[\d.]+$',x) and not x.endswith('.')):
                f=(lambda q:(q[0]+q[2])/2) if align=='c' else (lambda q:q[2]) if align=='r' else (lambda q:q[0])
                cols={i:f(q) for q,i in ints};x0=min(q[0] for q,_ in ints)-10;continue
            if not cols: continue
            m=re.match(r'^(\d+)[.)]?$',t[0])
            if not m or int(m[1])>nmax: continue
            g=int(m[1]);nm=' '.join(q[4] for q in r[1:] if q[2]<x0 and not re.match(NUM,q[4]));N.setdefault(g,nm)
            for q in r[1:]:
                if q[0]<x0-6 or not re.match(numre,q[4]): continue
                c=min(cols,key=lambda c:abs(cols[c]-f(q)));v=val(q[4])
                if abs(cols[c]-f(q))>maxd: print('  far',pg,g,q[4],round(f(q)),c,round(cols[c]));continue
                if g in D.get(c,{}): clash.append((pg,g,c,D[c][g],v))
                D.setdefault(c,{})[g]=v
    if clash: print('  CLASH',clash[:10])
    return D,N
def automap(w,N,fix={}):
    W=web(w);M={};low=[]
    for g,n in N.items():
        if g in fix: M[g]=fix[g];continue
        n2=re.sub(r'[*]|\bspp?\b\.?','',n);k=cands(n2,W,None);ks=list(k)
        if not ks: low.append((g,n,'-'));continue
        M[g]=ks[0]
        if k[ks[0]]<25 or (len(ks)>1 and k[ks[1]]>k[ks[0]]-6): low.append((g,n,[(a,round(k[a])) for a in ks[:3]]))
    inv={}
    for g,x in M.items(): inv.setdefault(x,[]).append(f'{g}:{N[g]}')
    print('MAP',{k:v for k,v in inv.items()});print('CHECK',low)
    return M
