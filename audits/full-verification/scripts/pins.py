"""pins.py WORLD_ATLAS_DIR -- is each web's pin on land or sea (Natural Earth 1:10m), how far from the coast, and in which country?"""
import json,glob,math,sys,os
D=sys.argv[1]
def load(fn,obj):
    t=json.load(open(os.path.join(D,fn)));s=t['transform']['scale'];tr=t['transform']['translate'];A=[]
    for a in t['arcs']:
        x=y=0;p=[]
        for dx,dy in a: x+=dx;y+=dy;p.append((x*s[0]+tr[0],y*s[1]+tr[1]))
        A.append(p)
    def ring(r):
        o=[]
        for i in r:
            q=A[i] if i>=0 else A[~i][::-1]; o+=q[1:] if o else q
        return o
    out=[]
    g=t['objects'][obj]
    for x in g.get('geometries',[g]):
        ps=x['arcs'] if x['type']=='MultiPolygon' else [x['arcs']] if x['type']=='Polygon' else []
        out.append((x.get('properties',{}).get('name',''),[[ring(r) for r in p] for p in ps]))
    return out
def inr(x,y,r):
    c=False
    for (a,b),(d,e) in zip(r,r[1:]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
def inside(x,y,ps): return any(inr(x,y,p[0]) and not any(inr(x,y,h) for h in p[1:]) for p in ps)
def dist(x,y,rings):
    k=math.cos(math.radians(y));m=1e9
    for r in rings:
        for (a,b),(d,e) in zip(r,r[1:]):
            if abs(b-y)>4 and abs(e-y)>4: continue
            ax,ay,dx,dy=(a-x)*k,b-y,(d-x)*k,e-y
            vx,vy=dx-ax,dy-ay;L=vx*vx+vy*vy;t=0 if L==0 else max(0,min(1,-(ax*vx+ay*vy)/L))
            m=min(m,math.hypot(ax+t*vx,ay+t*vy))
    return m*111.2
C=load('countries-10m.json','countries');land=[p for _,ps in C for p in ps]
LD=load('land-10m.json','land');lr=[r for _,ps in LD for p in ps for r in p];lp=[p for _,ps in LD for p in ps]
for f in sorted(glob.glob('data/webs/*/*.json')):
    w=json.load(open(f))
    if 'meta' not in w: continue
    m=w['meta'];x,y=m['lng'],m['lat'];L=inside(x,y,lp);d=dist(x,y,lr)
    c=next((n for n,ps in C if inside(x,y,ps)),'')
    sea=m['biome'] in('marine',)
    print(f"{'LAND' if L else 'sea '} {d:6.0f}km {c:28.28} {m['biome'][:8]:8} {m['id']:42} {m['location'][:70]}",'<<<' if (sea and L and d>3) or (m['biome'] not in('marine','estuary') and not L and d>2) or (m['biome']=='estuary' and d>25) else '')
