"""TL checks for two GATEWAy webs that set no-food groups at 2 (mill-stream) and join namesakes (gearagh)."""
import re,pickle,collections,json,sys,glob
N,F,E=pickle.load(open(sys.argv[1],'rb'));D=__file__.rsplit('/',1)[0]
src=open(D+'/gateway_maps2.py').read()
def run(web,merge,two):
    b=re.search(r"M\('%s','([^']+)','''(.*?)'''"%web,src,re.S);f=b[1];r=[l.split(' <- ') for l in b[2].replace('\\\\','\\').strip().split('\n')]
    m={}
    for g in F[f]:
        lab=f"{N[g][1]}|{ {'adults':'adult','larvae':'larva'}.get(N[g][4],N[g][4]) }"
        m[g]=next(n for n,p in r if re.search(p,lab))
    k={g:(N[g][1] if merge else g) for g in F[f]}
    if merge: k={g:('litter-alder-etc:'+N[g][1] if m[g]=='leaf-litter-and-detritus' and 'Porc' in N[g][1] and not merge else k[g]) for g in k}
    prey=collections.defaultdict(set)
    for a,c in E[f]:
        if k[a]!=k[c]: prey[k[a]].add(k[c])
    K=set(k.values());node={}
    for g in F[f]:
        if k[g] not in node or prey: node.setdefault(k[g],set()).add(m[g])
    print(web,'groups',len(K),'groups in >1 of my nodes',{x:v for x,v in node.items() if len(v)>1})
    t={x:(2. if any(re.search(two,n) for n in node[x]|({N[x][1]} if x in N else set())) else 1.) for x in K}
    for _ in range(4000):
        for x in K:
            if prey[x]: t[x]=1+sum(t[p] for p in prey[x])/len(prey[x])
    w=json.load(open(glob.glob('data/webs/*/%s.json'%web)[0]))
    for n in w['nodes']:
        mem=[t[x] for x in K if n['id'] in node[x]];v=sum(mem)/len(mem)
        if abs(v-n['trophicLevel'])>.006: print('  ',n['id'],n['trophicLevel'],round(v,3))
run('mill-stream-chalk-web',False,'Aphelo|Oligoch|Piscic|Serratella')
run('gearagh-forest-floor',True,'microfungi|bacteria')
