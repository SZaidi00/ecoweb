"""HTTP-check every sourceUrl. usage: url_check.py OUTFILE"""
import json,glob,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
L=[(json.load(open(f))['meta']['id'],json.load(open(f))['meta']['sourceUrl']) for f in sorted(glob.glob('data/webs/*/*.json'))]
def g(x):
    r=subprocess.run(['curl','-sL','-m','25','-o','/dev/null','-w','%{http_code}|%{content_type}|%{size_download}|%{url_effective}',x[1]],capture_output=True,text=True)
    return f'{x[0]}|{x[1]}|{r.stdout}'
with ThreadPoolExecutor(10) as ex: open(sys.argv[1],'w').write('\n'.join(ex.map(g,L)))
