"""Download an article from PMC's official open-data bucket. usage: OUTDIR PMCID [PMCID ...] (skips figures unless --fig)"""
import sys,re,os,urllib.request,urllib.parse
fig='--fig' in sys.argv;a=[x for x in sys.argv[1:] if x!='--fig'];B='https://pmc-oa-opendata.s3.amazonaws.com/'
for p in a[1:]:
    x=urllib.request.urlopen(f'{B}?list-type=2&prefix={p}.&max-keys=300',timeout=60).read().decode()
    K=re.findall(r'<Key>([^<]+)</Key>.*?<Size>(\d+)</Size>',x)
    if not K: print(p,'NOT IN BUCKET');continue
    os.makedirs(f'{a[0]}/{p}',exist_ok=True)
    for k,s in K:
        n=os.path.basename(k)
        if not fig and re.search(r'\.(jpg|gif|png|tif)$',n,re.I) : continue
        if int(s)>60e6: print(p,'BIG',n,s);continue
        d=f'{a[0]}/{p}/{n}'
        if not os.path.exists(d): open(d,'wb').write(urllib.request.urlopen(B+urllib.parse.quote(k),timeout=120).read())
        print(p,n,s)
