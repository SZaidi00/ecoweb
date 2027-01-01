"""Rebuild links from a raw source link list and compare with a web.
Taxa are assigned to a node only if the node's own id/name/alias/description names them; ambiguous ones are listed.
usage: rebuild.py MANGALDIR WEB NET [maps.json] [-v]"""
import json,glob,re,sys,itertools,unicodedata,os
def nz(s): return re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip()
def stem(w): 
    for a,b in(('ies','y'),('ves','f'),('ses','s'),('s','')): 
        if w.endswith(a) and len(w)>len(a)+2:return w[:-len(a)]+b
    return w
def st(s): return ' '.join(stem(w) for w in nz(s).split())
def web(w): return json.load(open(glob.glob(f'data/webs/*/{w}.json')[0]))
def cands(name,W,idf):
    n=st(name);res={}
    for x in W['nodes']:
        sc=0;T=st(x['id'].replace('-',' '));D=st(x['displayName']);A=[st(a) for a in x.get('alsoKnownAs',[])];Q=' '+st(x['description'])+' '
        if n in(T,D):sc=100
        elif n in A:sc=90
        elif f' {n} ' in Q:sc=60-min(40,Q.index(f' {n} ')/40)
        else:
            tk=[t for t in n.split() if len(t)>3 and t not in('unidentified','other','sp','spp','larva','larvae','adult')]
            if tk:
                hit=sum(f' {t} ' in f' {T} {D} '+Q for t in tk)/len(tk)
                if hit==1:sc=30
                elif hit>=.5:sc=12*hit
        if sc:res[x['id']]=sc
    return dict(sorted(res.items(),key=lambda k:-k[1]))
def load(d,net):
    j=json.load(open(f'{d}/{net}.json'));N={n['id']:n['original_name'] for n in j['node']}
    E=[(N.get(i['node_from'],'?%s'%i['node_from']),N.get(i['node_to'],'?%s'%i['node_to']),i.get('value'),i.get('type')) for i in j['interaction']]
    return sorted(set(N.values())),E,j
def compare(W,E,M,flip):
    src={}
    for a,b,v,t in E:
        if flip:a,b=b,a
        for p in M.get(a,[None]):
            for q in M.get(b,[None]):
                if p and q: src.setdefault((p,q),[]).append((a,b,v))
    we={(e['prey'],e['predator']):e.get('weight') for e in W['edges']}
    return [k for k in src if k not in we],[k for k in we if k not in src],src,we
if __name__=='__main__':
    d,w,net=sys.argv[1:4];W=web(w);mp=json.load(open(sys.argv[4])) if len(sys.argv)>4 and sys.argv[4]!='-v' else {}
    mp=mp.get(w,{}); names,E,j=load(d,net);M={};amb=[];un=[]
    for n in names:
        if n in mp: M[n]=[mp[n]] if mp[n] else [];continue
        c=cands(n,W,None);k=list(c)
        if not k: un.append(n);M[n]=[]
        elif len(k)==1 or c[k[0]]>c[k[1]]+8: M[n]=[k[0]]
        else: amb.append((n,k[:4]));M[n]=[k[0]]
    best=min((compare(W,E,M,f)[:2]+(f,) for f in(0,1)),key=lambda r:len(r[0])+len(r[1]))
    f=best[2];score=lambda:sum(map(len,compare(W,E,M,f)[:2]))
    cur=score()
    for _ in range(3):
        ch=False
        for n,ks in amb+[(n,list(cands(n,W,None))) for n in names if n not in mp and n not in un]:
            for k in ks:
                old=M[n]
                if [k]==old: continue
                M[n]=[k];s2=score()
                if s2<cur: cur=s2;ch=True
                else: M[n]=old
        if not ch:break
    amb=[(n,M[n][0]) for n,_ in amb];best=compare(W,E,M,f)[:2]+(f,)
    mis,ex,f=best;_,_,src,we=compare(W,E,M,f)
    print(f'### {w} net{net}: src {len(names)} taxa {len(E)} links types {set(e[3] for e in E)} | web {len(W["nodes"])}n {len(W["edges"])}e {W["meta"]["provenance"]} | from=prey:{not f} | missing {len(mis)} extra {len(ex)} | unmapped {un} | ambiguous {amb}')
    # weights: prey pools add, predator pools average; trophic level: 1+mean (or weighted mean) of recorded foods
    T={x['id']:x for x in W['nodes']}
    if any('weight' in e for e in W['edges']):
        D={}
        for a,b,v,t in E:
            if f:a,b=b,a
            D.setdefault(b,{});D[b][a]=max(v,D[b].get(a,0)) if (a,b) in D else v
        mem={}
        for n,v in M.items():
            for y in v: mem.setdefault(y,[]).append(n)
        bad=[]
        for e in W['edges']:
            if 'weight' not in e: continue
            ps=[p for p in mem.get(e['predator'],[]) if p in D]
            if not ps: continue
            ex_=sum(sum(D[p].get(q,0) or 0 for q in mem.get(e['prey'],[])) for p in ps)/len(ps)
            if abs(ex_-e['weight'])>6e-4: bad.append((e['prey'],e['predator'],'web',e['weight'],'source',round(ex_,4)))
        print('  WEIGHT mismatches:',len(bad),bad[:12])
    B=[k for k in W['edges']];lv={i:(1.0 if T[i]['functionalRole'] in('producer','detritus') else T[i]['trophicLevel']) for i in T}
    inc={i:[(e['prey'],e.get('weight',1)) for e in B if e['predator']==i] for i in T}
    for _ in range(300):
        for i in T:
            if inc[i] and T[i]['functionalRole'] not in('producer','detritus'): lv[i]=1+sum(lv[p]*w for p,w in inc[i])/sum(w for _,w in inc[i])
    off=[(i,T[i]['trophicLevel'],round(lv[i],2)) for i in T if abs(lv[i]-T[i]['trophicLevel'])>0.011]
    print('  TL differing from drawn-link recalculation:',len(off),off[:25])
    empty=[x['id'] for x in W['nodes'] if x['id'] not in {y for v in M.values() for y in v}]
    if empty:print('  nodes with no source taxon:',empty)
    if '-v' in sys.argv or len(mis)+len(ex)<14:
        for m in mis: print('  MISSING',m,src[m][:3])
        for e in ex: print('  EXTRA',e,we[e])
