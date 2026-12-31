"""Read a diet matrix from a PDF by word position. words(pdf,page) -> [(x0,y0,x1,y1,text)]
matrix(pdf,page,cols,...) assigns each number to the nearest column label and each row to its leading number or name."""
import subprocess,re,html
def words(pdf,page,rot=False):
    x=subprocess.run(['pdftotext','-bbox','-f',str(page),'-l',str(page),pdf,'-'],capture_output=True,text=True).stdout
    w=[(float(a),float(b),float(c),float(d),html.unescape(t)) for a,b,c,d,t in re.findall(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>',x)]
    if rot==90: w=[(b,-c,d,-a,t) for a,b,c,d,t in w]
    if rot==-90: w=[(-d,a,-b,c,t) for a,b,c,d,t in w]
    return w
def rows(w,tol=3):
    R=[]
    for q in sorted(w,key=lambda q:(q[1]+q[3])/2):
        y=(q[1]+q[3])/2
        if R and abs(R[-1][0]-y)<tol: R[-1][1].append(q)
        else: R.append([y,[q]])
    return [(y,sorted(r)) for y,r in R]
def matrix(pdf,page,ncol,header_first,start=None,end=None,rot=False,tol=3,align='c',xmin=-1e9,xmax=1e9,numre=r'^[<>]?[\d.,·]+$',hdr=None):
    R=rows([q for q in words(pdf,page,rot) if q[2]<=xmax],tol);out={};cols=None;labels={}
    for y,r in R:
        if cols is None:
            t=[q for q in r if q[0]>=xmin and re.match(r'^\d+$',q[4])];t=[q for q in t]
            seq=[q for q in t]
            for i in range(len(seq)):
                if int(seq[i][4])==header_first and len(seq)-i>=ncol and [int(z[4]) for z in seq[i:i+ncol]]==(hdr or list(range(header_first,header_first+ncol))):
                    cols={int(z[4]):{'c':(z[0]+z[2])/2,'r':z[2],'l':z[0]}[align] for z in seq[i:i+ncol]};lo=seq[i][0]-14
            continue
        txt=' '.join(q[4] for q in r)
        if end and re.search(end,txt): break
        if not r or not re.match(r'^\d+$',r[0][4]): 
            continue
        k=r[0][4];nm=' '.join(q[4] for q in r[1:] if q[2]<lo or not re.match(numre,q[4]));labels[k]=nm;out.setdefault(k,{})
        for q in r[1:]:
            if q[0]>=lo and re.match(numre,q[4]):
                p={'c':(q[0]+q[2])/2,'r':q[2],'l':q[0]}[align];c=min(cols,key=lambda c:abs(cols[c]-p))
                if c in out[k]: print('CLASH',k,c,out[k][c],q[4])
                out[k][c]=q[4]
    return labels,out
def bypred(out,num):
    D={}
    for p,r in out.items():
        for c,v in r.items(): D.setdefault(str(c),{})[p]=num(v)
    return D
