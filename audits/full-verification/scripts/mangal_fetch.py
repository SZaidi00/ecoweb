"""Download every Mangal network referenced by a web. usage: mangal_fetch.py OUTDIR"""
import json,glob,re,sys,os,urllib.request
from concurrent.futures import ThreadPoolExecutor
O=sys.argv[1];need={}
for f in glob.glob('data/webs/*/*.json'):
    m=json.load(open(f))['meta'];t=' '.join([m['sourceUrl'],m['licenseNote']]+m['citations'])
    if 'angal' not in t: continue
    ids=set(re.findall(r'network[/ =#]+(\d+)',t))
    for g in re.findall(r'networks? ((?:#?\d+(?:[ ,/&–-]|and|to)*)+)',t): 
        ids|=set(re.findall(r'\d+',g))
        for a,b in re.findall(r'(\d+)\s*(?:–|-|to)\s*(\d+)',g):
            if 0<int(b)-int(a)<40: ids|={str(x) for x in range(int(a),int(b)+1)}
    need[m['id']]=sorted(ids,key=int)
json.dump(need,open(O+'/need.json','w'),indent=1)
def g(n):
    p=f'{O}/{n}.json'
    if os.path.exists(p): return
    try:
        r={}
        r['net']=json.load(urllib.request.urlopen(f'https://mangal.io/api/v2/network/{n}',timeout=25))
        for k in('node','interaction'):
            r[k]=[];pg=0
            while True:
                d=json.load(urllib.request.urlopen(f'https://mangal.io/api/v2/{k}?network_id={n}&count=5000&page={pg}',timeout=30));r[k]+=d;pg+=1
                if len(d)<5000:break
        json.dump(r,open(p,'w'))
    except Exception as e: print(n,e)
with ThreadPoolExecutor(6) as ex:list(ex.map(g,sorted({x for v in need.values() for x in v})))
for w,v in sorted(need.items()):
    print(w,[(n,(lambda d:(len(d['node']),len(d['interaction']),d['net']['description'][:60]))(json.load(open(f'{O}/{n}.json')))) if os.path.exists(f'{O}/{n}.json') else (n,'MISSING') for n in v])
