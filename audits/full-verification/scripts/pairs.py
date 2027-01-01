"""'prey (n%)' / 'n% prey' pairs in descriptions vs that very link's weight (catches a number pinned to the wrong node)."""
import json,glob,re,collections,sys
ST=set('and other the of small large medium fish fishes food its from eating feeding group groups'.split())
def tok(s): return {re.sub(r'(ies|es|s)$','',t) for t in re.findall(r'[a-z]{4,}',s.lower()) if t not in ST}
n_ok=0;R=[]
for f in sorted(glob.glob('data/webs/*/*.json')):
    W=json.load(open(f));w=W['meta']['id'];N={n['id']:n for n in W['nodes']};inc=collections.defaultdict(dict);out=collections.defaultdict(dict)
    for e in W['edges']:
        if 'weight' in e: inc[e['predator']][e['prey']]=e['weight'];out[e['prey']][e['predator']]=e['weight']
    T={i:tok(n['displayName'])|tok(i.replace('-',' ')) for i,n in N.items()}
    for n in W['nodes']:
        d=re.sub(r'Diet by weight[^:]*:.*?(?=\. [A-Z]|\.$)','',n['description'])
        for m in re.finditer(r"([A-Za-z'’ &/-]{3,60}?) ?\((?:about |~)?(\d+(?:\.\d+)?)\s?%\)",d):
            ph=re.split(r'\b(?:and|eats?|by|on|of|with|from|mostly|plus|in|as|for)\b',m[1])[-1]or m[1];t=tok(ph)
            if not t: continue
            c=[i for i in N if i!=n['id'] and t<=T[i]] 
            if len(c)!=1: continue
            c=c[0];v=float(m[2]);dec=len(m[2].split('.')[1]) if '.' in m[2] else 0;tol=.51*10**-dec+1e-9
            a=inc[n['id']].get(c);b=out[n['id']].get(c)
            if any(x is not None and abs(100*x-v)<=tol for x in(a,b)): n_ok+=1;continue
            R.append((w,n['id'],m[0].strip()[-70:],c,'eats',a,'eaten by',b))
print('matching pairs',n_ok,'not matching',len(R));cc=collections.Counter(r[0] for r in R);print(cc)
for r in R: print(*r,sep=' | ')
