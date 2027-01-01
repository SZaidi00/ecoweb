"""Every 'X n%' or 'X (n%)' pair in a consumer's description, where X names another node: compare with the edge weight. Also bare percentages that match no weight of the node."""
import json,glob,re,collections,sys
c=collections.Counter()
only=sys.argv[1:]
for f in sorted(glob.glob('data/webs/*/*.json')):
    W=json.load(open(f));w=W['meta']['id']
    if only and w not in only: continue
    if not any('weight' in e for e in W['edges']): continue
    inc=collections.defaultdict(dict);out=collections.defaultdict(dict)
    for e in W['edges']:
        if 'weight' in e: inc[e['predator']][e['prey']]=e['weight'];out[e['prey']][e['predator']]=e['weight']
    for n in W['nodes']:
        d=re.sub(r'Diet by weight[^:]*:.*?(?=\. [A-Z]|\.$)','',n['description'])
        sm=re.search(r'The table also gives (\d+(?:\.\d+)?)% of feeding within the group itself',d);im=re.search(r'Another (\d+(?:\.\d+)?)% comes from outside',d)
        if sm or im:
            tot=sum(inc[n['id']].values())+(float(sm[1])/100 if sm else 0)+(float(im[1])/100 if im else 0)
            if abs(tot-1)>.012: print('TOTAL',w,n['id'],'drawn+self+import =',round(tot,4))
            d=re.sub(r'(The table also gives|Another) \d+(?:\.\d+)?%','',d)
        vals=[x*100 for x in list(inc[n['id']].values())+list(out[n['id']].values())]
        s=100-sum(inc[n['id']].values())*100
        bad=[]
        for m in re.finditer(r'(\d+(?:\.\d+)?)\s?%',d):
            v=float(m[1]);dec=len(m[1].split('.')[1]) if '.' in m[1] else 0;t=.51*10**-dec+1e-9
            if any(abs(v-x)<=t for x in vals+[s]): continue
            # sums of two or three weights
            V=list(inc[n['id']].values());ok=any(abs(v-100*(a+b))<=t for i,a in enumerate(V) for b in V[i+1:])
            if ok: continue
            bad.append((m[1],d[max(0,m.start()-70):m.end()+25].replace('\n',' ')))
        for b in bad: c[w]+=1;print(w,'|',n['id'],'|',b[0],'|',b[1])
print(sum(c.values()),len(c),c.most_common(80))
