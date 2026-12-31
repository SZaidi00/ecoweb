"""volume / first page / issue / journal in each citation vs its Crossref record. usage: refetch_vol.py CACHE_OUT (fetches api.crossref.org once per DOI)"""
import json,glob,re,sys,os,subprocess,urllib.parse,time,unicodedata
C=sys.argv[1];os.makedirs(C,exist_ok=True)
def get(d):
    p=f"{C}/{urllib.parse.quote(d,safe='')}.json"
    if not os.path.exists(p):
        r=subprocess.run(['curl','-s','-m','20','https://api.crossref.org/works/'+urllib.parse.quote(d,safe='')],capture_output=True,text=True).stdout
        try:m=json.loads(r)['message']
        except Exception:m={}
        json.dump({k:m.get(k) for k in('volume','issue','page','container-title','type','title','article-number')},open(p,'w'));time.sleep(.15)
    return json.load(open(p))
n=0
for f in sorted(glob.glob('data/webs/*/*.json')):
    m=json.load(open(f))['meta']
    for i,c in enumerate(m['citations']):
        ds=[x.rstrip('.').lower() for x in re.findall(r'10\.\d{4,9}/[^\s;,)\]]+',c)]
        if not ds: continue
        r=get(ds[0]); 
        if not r.get('container-title') or r['type']!='journal-article': continue
        n+=1;p=[];v=r['volume'];pg=(r['page'] or r.get('article-number') or '').split('-')[0]
        t=c.split('10.')[0]
        if v and not re.search(rf'(?<!\d){re.escape(v)}(?!\d)',t): p.append(f'volume {v}')
        if pg and not re.search(rf'(?<!\d){re.escape(pg)}(?!\d)',t): p.append(f'page {r["page"] or pg}')
        if p: print(m['id'],i,ds[0],p,'|',c[-330:-20] if len(c)>330 else c)
print('compared',n)
