"""Compare every DOI's Crossref/DataCite record with the citation text that carries it. usage: citation_check.py DOIS.json CACHE_DIR"""
import json,sys,re,glob,urllib.parse,unicodedata,html
D=json.load(open(sys.argv[1]));C=sys.argv[2]
W={json.load(open(f))['meta']['id']:json.load(open(f))['meta'] for f in glob.glob('data/webs/*/*.json')}
n=lambda s:re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFKD',html.unescape(re.sub('<[^>]+>','',s))).encode('ascii','ignore').decode().lower()).strip()
for d,uses in D.items():
    r=json.load(open(C+'/'+urllib.parse.quote(d,safe='')+'.json'))
    if 'err' in r: print('ERR',r['err'],d,sorted(set(map(tuple,uses)))[:3]);continue
    t=n((r['title'] or [''])[0]);y=((r['issued'] or {}).get('date-parts') or [[None]])[0][0]
    a=[n(x.get('family') or x.get('name') or '') for x in (r['author'] or [])]
    for w,where in sorted(set(map(tuple,uses))):
        if where=='licenseNote': continue
        txts=W[w]['citations'] if where=='sourceUrl' else [W[w]['citations'][int(where[3:])]]
        txt=n(' '.join(txts)); tw=[x for x in t.split() if len(x)>3]
        cov=sum(x in txt.split() for x in tw)/max(1,len(tw))
        p=[]
        if cov<.9:p.append(f'title{cov:.2f}: {t[:110]}')
        if y and str(y) not in txt:p.append(f'year {y}')
        if a and a[0] and a[0] not in txt:p.append(f'first author {a[0]}')
        if p:print(w,where,d,'|',' ; '.join(p),'| CIT:',(txts[0] if where!='sourceUrl' else '(source)')[:170])
