"""Every DOI in ECOSYSTEMS.md: does Crossref (or doi.org) know it, and do the first author / year near it match? usage: ledger_doi.py CACHE"""
import re,json,subprocess,sys,os,urllib.parse,unicodedata
from concurrent.futures import ThreadPoolExecutor
C=sys.argv[1];os.makedirs(C,exist_ok=True)
rows=[(i,l) for i,l in enumerate(open('ECOSYSTEMS.md').read().split('\n'),1)]
nz=lambda s:unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower()
D={}
for i,l in rows:
    for m in re.finditer(r'10\.\d{4,9}/[^\s|,;`\]]+',l):
        d=m[0]
        while d and d[-1] in '.,;:]*`' or d.count(')')>d.count('('): d=d[:-1]
        D.setdefault(d.lower(),[]).append((i,l))
def get(d):
    p=C+'/'+urllib.parse.quote(d,safe='')+'.json'
    if os.path.exists(p): return d,json.load(open(p))
    r=subprocess.run(['curl','-s','-m','20','https://api.crossref.org/works/'+urllib.parse.quote(d,safe='')],capture_output=True,text=True).stdout
    try:
        m=json.loads(r)['message'];o={'title':(m.get('title') or [''])[0],'author':[a.get('family') or a.get('name') or '' for a in m.get('author') or []],'year':(m.get('issued') or {}).get('date-parts',[[None]])[0][0]}
    except Exception:
        h=subprocess.run(['curl','-s','-m','20','-o','/dev/null','-w','%{http_code}','https://doi.org/'+d],capture_output=True,text=True).stdout;o={'doi.org':h}
    json.dump(o,open(p,'w'));return d,o
with ThreadPoolExecutor(6) as ex: R=dict(ex.map(get,D))
ok=0
for d,o in sorted(R.items()):
    ls=D[d]
    if 'doi.org' in o:
        if o['doi.org'] not in('302','301','303'): print('NOT FOUND',o['doi.org'],d,[i for i,_ in ls][:3])
        else: ok+=1
        continue
    a=[nz(x) for x in o['author'][:3]];t=[nz(l) for _,l in ls]
    A=not a or any(any(y.split()[-1] in x for y in a if y) for x in t);Y=not o['year'] or any(str(o['year']+k) in x for x in t for k in(0,1,-1))
    if A and Y: ok+=1
    else: print('CHECK',d,o['author'][:2],o['year'],o['title'][:90],'| lines',[i for i,_ in ls][:3],'' if A else 'author not in row','' if Y else 'year not in row')
print('ok',ok,'of',len(D))
