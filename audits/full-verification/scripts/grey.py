"""Thermaikos Table A3: find grey cells that carry no number, list the pooled links they would add."""
import sys,glob
sys.argv=[sys.argv[0],sys.argv[1]]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open(__file__.replace('grey.py','greek.py')).read())
from PIL import Image
im=Image.open(glob.glob(S+'th*.png')[0]).convert('RGB');k=100/72
W=words(S+'thermaikos-mmc1.pdf',9);R=rows(W,4);cx=None;ry={}
for y,r in R:
    i=[(q,int(q[4])) for q in r if q[4].isdigit()]
    if len(i)>20 and cx is None: cx={g:(q[0]+q[2])/2 for q,g in i}
    elif cx and r[0][4].isdigit() and r[0][0]<60: ry[int(r[0][4])]=y
import collections
g=[]
for p,y in ry.items():
    for c,x in cx.items():
        cnt=collections.Counter(im.getpixel((int(x*k)+dx,int(y*k)+dy)) for dx in(-4,0,4) for dy in(-2,0,2));col=cnt.most_common(1)[0][0]
        if max(col)<245 and max(col)-min(col)<12 and max(col)>120: g.append((c,p,p in T.get(c,{})))
e=[(c,p) for c,p,h in g if not h];print('grey',len(g),'empty grey',len(e),'cols',len(cx),'rows',len(ry))
E_={(x['predator'],x['prey']) for x in web('thermaikos-gulf-ecopath')['edges']};new=collections.defaultdict(set)
for c,p in e:
    a,b=M[c],M[p]
    if a!=b and (a,b) not in E_: new[a].add(b)
print(sum(map(len,new.values())));[print(a,sorted(v)) for a,v in sorted(new.items())]
