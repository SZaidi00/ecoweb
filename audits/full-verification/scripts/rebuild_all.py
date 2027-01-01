import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
D=sys.argv[1];O=sys.argv[2];mp='audits/full-verification/scripts/maps.json'
need=json.load(open(D+'/need.json'));J=[]
for w,v in sorted(need.items()):
    v=[x for x in v if x not in('24','1969')]
    if w=='san-simon-bay':v=['1567']
    if len(v)==1:J.append((w,v[0]))
def g(j):return subprocess.run(['python3','audits/full-verification/scripts/rebuild.py',D,j[0],j[1],mp,'-v'],capture_output=True,text=True)
with ThreadPoolExecutor(6) as ex:R=list(ex.map(g,J))
open(O,'w').write('\n'.join(r.stdout+r.stderr[-300:] for r in R))
