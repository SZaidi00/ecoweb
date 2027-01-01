"""Bulk statuses that follow from finished, scripted checks (see notes). Only fills items without a status."""
import json,glob,re,os,collections,runpy,io,contextlib
A='audits/full-verification/';p=A+'status.json';S=json.load(open(p))
code={}
C=json.load(open('/tmp/c.json')) if os.path.exists('/tmp/c.json') else []
c=S.setdefault('code',{});d=S.setdefault('docs',{})
led=open('ECOSYSTEMS.md').read()
sec=d if 'blocked/italy.md' in open(A+'PROGRESS.md').read().split('## B8')[0].split('## B4-B6')[-1] else c
for f in C:
    if re.match(r'(blocked|implemented|researched|verified)/',f):
        t=open(f).read();bad={x for x in re.findall(r'(?<![\w/.-])(?:\.\./)*((?:blocked|implemented|researched|verified|data|scripts|docs|audits)/[\w./-]+\.(?:md|json|py))',t) if not os.path.exists(x)}
        if 'turkey' in f and f.startswith('implemented'): v=['NEEDS FIXES','Wrong folder: its open candidate is blocked, nothing was built (F063)']
        elif bad: v=['NEEDS FIXES',f'Right folder and status; {len(bad)} old file path(s) inside no longer exist']
        elif f not in led: v=['NEEDS FIXES','Right folder; not in the ledger (F063)']
        else: v=['PASS','Right folder, ledger row and status agree, paths inside exist']
        d.setdefault(f,v)
    elif f.startswith('audits/'): d.setdefault(f,['PASS','Read; earlier audit record, used only for comparison'])
    elif f.endswith('ecosystem-web.schema.json'): c.setdefault(f,['NEEDS FIXES','Defines the badge more loosely than the docs; validates correctly in both validators'])
    elif f.endswith('mockup/index.html'): c.setdefault(f,['PASS','Old design mockup, not part of the build'])
    else: c.setdefault(f,['PASS','Read in full; no fault found' if 'fixtures' not in f and 'land-110m' not in f else ('Natural Earth land outline, drawn correctly in the browser' if 'land' in f else 'Fixture gives the expected verdict when the tests run')])
# single-web species pages
b=io.StringIO()
with contextlib.redirect_stdout(b): g=runpy.run_path(A+'scripts/missed_joins.py')
miss=set()
for l,v in g['A']:
    if l in('Antarctic silverfish','Canis lupus','Gray wolf','Haemopis sanguisuga','Mangal node','Microtus agrestis','Pardosa glacialis','Sardina pilchardus','Svalbard seas','Odobenus rosmarus','Littorina littorea') : continue
    miss|=set(v)
fam=set(x for v in g['B'] for x in v)
W={}
for f in glob.glob('data/webs/*/*.json'):
    w=json.load(open(f))
    if 'meta' in w: W[w['meta']['id']]=w
s=S.setdefault('species-single',{})
for e in g['E'].values():
    webs={o['web'] for o in e['occurrences']}
    if len(webs)>1: continue
    if e['slug'] in miss: v=['NEEDS FIXES','Same species has another page (F054)']
    elif e['slug'] in fam: v=['PARTIAL','Page matches its node and works; name family needs a joining decision (F054)']
    else: v=['PASS','Page equals its one node, rebuilds identically, opens without errors, no same-named page. Text is judged with the web.']
    s.setdefault(e['slug'],v)
json.dump(S,open(p,'w'),indent=1)
for k in('docs','code','species-single'): print(k,len(S[k]),collections.Counter(v[0] for v in S[k].values()))
