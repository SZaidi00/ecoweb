"""Find every DOI cited in the 250 webs and ask PMC's official converter which have an open PMC copy. usage: OUT.json"""
import re,json,glob,sys,urllib.request,urllib.parse,time,collections
D=collections.defaultdict(set)
for f in glob.glob('data/webs/*/*.json'):
    t=open(f).read();i=json.loads(t)['meta']['id']
    for x in re.findall(r'10\.\d{4,9}/[^\s"\\,;\]]+',t):
        x=x.rstrip('.').lower()
        while x.endswith(')') and x.count('(')<x.count(')'): x=x[:-1]
        D[x.rstrip('.')].add(i)
ids=sorted(D);out={}
for k in range(0,len(ids),100):
    u='https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?format=json&ids='+','.join(urllib.parse.quote(x,safe='') for x in ids[k:k+100])
    try: r=json.load(urllib.request.urlopen(u,timeout=60))
    except Exception as e: print('ERR',k,e);continue
    for x in r['records']:
        if x.get('pmcid'): out[x['pmcid']]=[x['doi'],sorted(D[x['doi'].lower()])]
    time.sleep(.4)
json.dump(out,open(sys.argv[1],'w'),indent=1);print(len(ids),'DOIs',len(out),'in PMC')
