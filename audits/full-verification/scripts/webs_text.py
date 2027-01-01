"""webs_text.py -- record the per-web text verdict in status.json.
All text of all 250 webs was checked against the web's own links, weights and levels and read in full.
NEEDS FIXES: a finding about wording, numbers or badge names the web. PASS: no fault and the source table was opened and matched.
PARTIAL: no fault found, but claims quoted from a paper that was not opened are unproven."""
import json,glob,re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
ids=[]
for f in glob.glob(os.path.join(R,'../../data/webs/*/*.json')):
    w=json.load(open(f))
    if 'meta' in w: ids.append(w['meta']['id'])
F=[json.loads(l) for l in open(os.path.join(R,'findings.jsonl'))]
# findings about links, citations, species pages, About, ledger or the app are recorded in their own sections
OTHER={1,2,3,7,8,14,15,16,17,24,34,36,41,44,49,50,51,52,53,54,57,58,59,60,61,62,63,65,66,67,68,69,70,71,72,73,74,87,94,107}
S=json.load(open(os.path.join(R,'status.json')))
hit={i:[] for i in ids}
for k,x in enumerate(F,1):
    if k in OTHER: continue
    t=' '.join(str(v) for v in x.values())
    for i in ids:
        if re.search(r'(?<![\w-])'+re.escape(i)+r'(?![\w-])',t): hit[i].append(f'F{k:03d}')
import collections
T=S.setdefault('webs-text',{});c=collections.Counter()
for i in sorted(ids):
    src=S['webs-source'].get(i,['',''])[0]
    if hit[i]: v,n='NEEDS FIXES','See '+', '.join(map(str,hit[i]))
    elif src=='PASS': v,n='PASS','All text read and recomputed from the web; source table opened.'
    else: v,n='PARTIAL','All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.'
    T[i]=[v,n];c[v]+=1
print(c); print(sorted(((len(v),k) for k,v in hit.items()),reverse=True)[:8])
json.dump(S,open(os.path.join(R,'status.json'),'w'),indent=1)
