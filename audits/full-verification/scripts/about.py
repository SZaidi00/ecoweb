"""About page source list vs web metadata: one entry per web, href = a source of that web, authors/year in the note match the citations."""
import re,json,glob,collections,unicodedata
t=open('apps/web/src/pages/AboutPage.tsx').read();b=t[t.index('const webSources'):];b=b[:b.index('\n]\n')]
lit=lambda x:''.join(re.findall(r"'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\"",x) and [a or c for a,c in re.findall(r"'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\"",x)]).replace("\\'","'")
E=[]
for m in re.finditer(r'\{\s*name:(.*?),\s*href:(.*?),\s*note:(.*?),?\s*\},',b,re.S): E.append(tuple(lit(x) for x in m.groups()))
W={json.load(open(f))['meta']['name']:json.load(open(f))['meta'] for f in glob.glob('data/webs/*/*.json')}
print(len(E),'entries;',len(W),'webs')
c=collections.Counter(e[0] for e in E);print('dups',[k for k,v in c.items() if v>1]);print('about only',[k for k in c if k not in W]);print('web only',[k for k in W if k not in c])
nz=lambda s:unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
hc=collections.Counter(e[1] for e in E);print('shared hrefs',[(k,v,[e[0] for e in E if e[1]==k]) for k,v in hc.items() if v>1])
for n,h,note in E:
    m=W.get(n)
    if not m: continue
    allt=nz(' '.join(m['citations'])+' '+m['licenseNote']+' '+m['sourceUrl']);p=[]
    if h!=m['sourceUrl'] and nz(h) not in allt: p.append(f'href not in web: {h} | web {m["sourceUrl"]}')
    ys=set(re.findall(r'\b(?:18|19|20)\d\d\b',note));miss=[y for y in ys if y not in allt]
    if miss: p.append(f'years {miss}')
    au=[w for w in re.findall(r'\b[A-ZÀ-Ý][a-zà-ÿ\'’-]{3,}\b',note.split('(')[0] if False else note)]
    un=[w for w in au if nz(w) not in allt and nz(w) not in nz(m['name']+' '+m['location'])]
    p.append(('words not in web: '+','.join(un)) if len(un)>2 else '') 
    p=[x for x in p if x]
    if p: print('*',n,'|',' ; '.join(p)[:330],'| NOTE:',note[:200])
