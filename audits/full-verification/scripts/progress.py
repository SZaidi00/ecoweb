"""Regenerate PROGRESS*.md from status.json. status.json: {section: {item: [verdict, note]}}. Items absent there are 'not started'."""
import json,glob,re,pathlib,collections,subprocess
R=pathlib.Path(__file__).resolve().parents[3];A=R/'audits/full-verification'
st=json.load(open(A/'status.json')) if (A/'status.json').exists() else {}
COMMIT='2affd5690c8ec0a603178833f57537d1cc3318ea'
W=[]
for f in sorted(glob.glob(str(R/'data/webs/*/*.json'))): W.append((pathlib.Path(f).stem,str(pathlib.Path(f).relative_to(R)),json.load(open(f))))
sp=json.load(open(R/'data/species/index.json'))['entries']
about=(R/'apps/web/src/pages/AboutPage.tsx').read_text().split('const webSources')[1]
ab=re.findall(r'name:\s*(?:\'((?:[^\'\\]|\\.)*)\'|"([^"]*)")',about); ab=[a or b for a,b in ab]
L=(R/'ECOSYSTEMS.md').read_text().split('\n');led=[]
sec=0
for i,l in enumerate(L,1):
    if l.startswith('## 11'): sec=1
    if sec and l.startswith('|') and not re.match(r'^\|[\s:|-]+$',l) and not l.startswith('| Candidate |'): led.append((f'L{i} '+l.split('|')[1].strip(),''))
docs=[p for p in subprocess.run(['git','ls-files'],cwd=R,capture_output=True,text=True).stdout.split('\n') if (p.endswith('.md') or p in('CITATION.cff','LICENSE')) and not p.startswith('audits/full')]
code=[p for p in subprocess.run(['git','ls-files','apps','packages','scripts','.github','data/species/synonyms.json','data/species/index.json','data/webs/index.json','package.json','eslint.config.js'],cwd=R,capture_output=True,text=True).stdout.split('\n') if p and not p.endswith('.md')]
cmds=['npm ci','npm run build','npm test','npm run lint','npm run validate:data','npm run test:pipeline','build:index regeneration','build:species-index regeneration','every KNOWN_EXCEPTIONS entry','every validator warning (2037)','cascade engine vs independent implementation']
S=[('webs-source','A. Web: source links and weights rebuilt',[(w,p) for w,p,_ in W]),
('webs-citation','A. Web: citations and DOIs',[(w,p) for w,p,_ in W]),
('webs-text','A. Web: nodes, text, place and badge',[(w,p) for w,p,_ in W]),
('species-joined','B1. Species pages joining more than one web',[(e['slug'],f"{len(set(e['webs']))} webs") for e in sp if len(set(e['webs']))>1]),
('about','B2. About page sources',[(a,'') for a in ab]),
('docs','B4-B6. Documents',[(d,'') for d in docs]),
('code','B8. Code and config files',[(c,'') for c in code]),
('commands','B3, B7, B9. Commands and rules',[(c,'') for c in cmds]),
('app','B10. App views',[(f'web page: {w}','') for w,_,_ in W]+[(x,'') for x in ['landing map','biome cards and grid','phone-sized screen','keyboard use','species index page','species entry pages (all)','About page']])]
S2={'PROGRESS-species.md':('species-single','B1. Species pages for a single web',[(e['slug'],e['webs'][0]) for e in sp if len(set(e['webs']))==1]),
'PROGRESS-ledger.md':('ledger','B4. Ledger rows',led)}
tot=collections.Counter();lines=[]
def table(key,title,items):
    c=collections.Counter();o=[f'## {title} ({len(items)})','','| Item | File or detail | Status | Note |','|---|---|---|---|']
    for a,b in items:
        v,n=st.get(key,{}).get(a,['not started','']);c[v]+=1
        o.append(f"| {a} | {b} | {v} | {n.replace('|','/')} |")
    return c,o
summ=[]
for k,t,i in S:
    c,o=table(k,t,i);summ.append((t,len(i),c));lines+=o+['']
for fn,(k,t,i) in S2.items():
    c,o=table(k,t,i);summ.append((f'[{t}]({fn})',len(i),c));(A/fn).write_text('# '+t+'\n\n'+'\n'.join(o)+'\n')
V=['PASS','NEEDS FIXES','FAIL','UNVERIFIED','PARTIAL','DEFERRED','not started']
h=['# Full verification: progress','',f'Audited commit: `{COMMIT}` (main). Branch: `audit/full-verification`. Regenerate with `python3 audits/full-verification/scripts/progress.py`.','',
'- **PASS / NEEDS FIXES / FAIL**: fully checked.','- **UNVERIFIED**: the source could not be opened; the note names the file needed.','- **PARTIAL**: some checks done, not all. Not finished.','- **DEFERRED**: waiting for the owner to approve site access. Still to be done, not skipped.','',
'| Section | Items | '+' | '.join(V)+' |','|---|---|'+'---|'*len(V)]
for t,n,c in summ: h.append(f'| {t} | {n} | '+' | '.join(str(c[v]) for v in V)+' |')
T=sum(n for _,n,_ in summ);h.append(f'| **Total** | {T} | '+' | '.join(str(sum(c[v] for _,_,c in summ)) for v in V)+' |')
extra=(A/'NOTES.md');h+=['','See [FINDINGS.md](FINDINGS.md) for every finding.','']
(A/'PROGRESS.md').write_text('\n'.join(h+lines)+'\n');print('\n'.join(h[10:]))
bad={k:[x for x in v if x not in {a for a,_ in dict((s[0],s[2]) for s in list(S)+list(S2.values()))[k]}] for k,v in st.items()};print({k:v for k,v in bad.items() if v})
