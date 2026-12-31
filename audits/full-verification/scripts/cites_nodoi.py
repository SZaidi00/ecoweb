"""Citations without a DOI: check database entries (Mangal) and look papers up in Crossref by title. usage: OUT.json WEB..."""
import json,sys,re,glob,urllib.request,urllib.parse,time,difflib
W={f.split('/')[-1][:-5]:f for f in glob.glob('data/webs/*/*.json')};out={}
def share(t,c):
    a,b=[re.sub(r'\W+',' ',x.lower()).strip() for x in (t,c)]
    return round(difflib.SequenceMatcher(None,a,b,autojunk=False).find_longest_match(0,len(a),0,len(b)).size/max(1,len(a)),2)
def get(u):
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'citation-check/1.0'}),timeout=25))
        except Exception as e: err=e;time.sleep(2)
    return {'err':str(err)}
for w in sys.argv[2:]:
    for c in json.load(open(W[w]))['meta']['citations']:
        if re.search(r'10\.\d{4,5}/',c): continue
        m=re.search(r'network[ /](\d+)',c)
        if 'angal' in c and m:
            n=get('https://mangal.io/api/v2/network/'+m[1]);d=get(f"https://mangal.io/api/v2/dataset/{n.get('dataset_id')}");r=get(f"https://mangal.io/api/v2/reference/{d.get('ref_id')}")
            out[c]=[w,'MANGAL',n.get('name'),n.get('description'),r.get('first_author'),r.get('year'),r.get('doi')]
        elif re.search(r'EcoBase|GlobalWeb|GitHub',c): out[c]=[w,'DB']
        else:
            r=get('https://api.crossref.org/works?rows=3&select=DOI,title,author,issued,container-title,volume,page&query.bibliographic='+urllib.parse.quote(c[:280]))
            L=[]
            for i in r.get('message',{}).get('items',[]):
                t=(i.get('title') or [''])[0];L.append([share(t,c),i['DOI'],t[:110],(i.get('author') or [{}])[0].get('family'),i.get('issued',{}).get('date-parts',[[None]])[0][0],(i.get('container-title') or [''])[0][:40],i.get('volume'),i.get('page')])
            out[c]=[w,'CROSSREF',sorted(L,key=lambda x:-x[0])[:1]]
        time.sleep(.3)
json.dump(out,open(sys.argv[1],'w'),indent=1)
