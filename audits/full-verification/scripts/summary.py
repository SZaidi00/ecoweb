"""summary.py -- write audits/full-verification/SUMMARY.md from status.json and findings.jsonl."""
import json,glob,re,collections
A='audits/full-verification/';ST=json.load(open(A+'status.json'));F=[json.loads(l) for l in open(A+'findings.jsonl')]
W={json.load(open(f))['meta']['id']:(f,json.load(open(f))) for f in glob.glob('data/webs/*/*.json')}
R=open('audits/AUDIT-REGISTER.md').read().split('## Full verification of all 250 webs')[1]
V=dict(re.findall(r'^\| `([^`]+)` \|.*?\| \*\*([A-Z ]+)\*\* \|',R,re.M));assert len(V)==250
C=collections.Counter
S=C(x['sev'] for x in F);vc=C(V.values())
c=lambda s:str(s).replace('|','/').replace('\n',' ')
names={'webs-source':'Web links and weights against the source','webs-citation':'Web citations','webs-text':'Web text, levels, pin, badge','species-joined':'Species pages joining several webs','species-single':'Species pages in one web','about':'About page entries','ledger':'ECOSYSTEMS.md rows','docs':'Other documents and research files','code':'Code and validator','commands':'Commands (build, test, lint, validate)','app':'App in a real browser'}
order=['PASS','NEEDS FIXES','FAIL','PARTIAL','UNVERIFIED']
tot=settled=0;T=[]
for k,n in names.items():
    q=C(v[0] for v in ST[k].values());assert set(q)<=set(order),q
    N=sum(q.values());d=N-q['PARTIAL']-q['UNVERIFIED'];tot+=N;settled+=d
    T.append(f'| {n} | {N} | {d} | '+' | '.join(str(q[o]) for o in order)+' |')
fails=[i for i,v in V.items() if v=='FAIL']
o=['# Full verification: summary','',
'Independent check of the whole repository at commit `2affd5690c8ec0a603178833f57537d1cc3318ea`. Nothing outside `audits/` was changed.','',
f"**Status: not finished.** {settled:,} of {tot:,} checks have a final verdict ({settled/tot:.0%}). The rest need files that could not be downloaded, or a decision that was not re-made. They are listed below, so nothing here should be read as \"all clear\" for those items.",'',
'## Results','',
'| Web verdict | Webs |','|---|---|',*[f'| {k} | {vc[k]} |' for k in('PASS','NEEDS FIXES','FAIL','UNVERIFIED')],'',
f"FAIL means a Critical or High finding, or a failed source check. UNVERIFIED means no fault was found, but a source could not be opened in full. A web marked NEEDS FIXES or FAIL can also have an unopened source; the batch files say which.",'',
'| Finding severity | Count |','|---|---|',*[f'| {k} | {S[k]} |' for k in('Critical','High','Medium','Low')],'',
'| Area | Items | Final verdict | '+' | '.join(order)+' |','|---|---|---|---|---|---|---|---|',*T,'',
'PARTIAL means some of the check was done. For most ECOSYSTEMS.md rows it means the paths, DOIs and numbers agree with the linked note, but the decision to accept or reject the web was not made again.','',
'At the audited commit all commands finish without errors: `npm ci`, `build`, `test`, `lint`, `validate:data` (250 webs, 2,037 warnings) and `test:pipeline` (33 passed). `index.json` and `data/species` match the build output exactly. The removal simulation agreed with a separate implementation on the end state of all 5,574 single removals; the percentages it shows do not (F001).','',
'## Webs to fix first','',*[f'- `{i}`: '+(', '.join(f'F{k:03d}' for k,x in enumerate(F,1) if x['sev'] in('Critical','High') and re.search(r'(?<![\w-])'+re.escape(i)+r'(?![\w-])',str(x['item']))) or ST['webs-source'][i][1]) for i in sorted(fails)],'',
'## All findings, ranked','','Full evidence for each is in [FINDINGS.md](FINDINGS.md) under the same number.','']
for sv in('Critical','High','Medium','Low'):
    o+=[f'### {sv} ({S[sv]})','','| No. | Where | Problem | Proposed fix |','|---|---|---|---|']
    o+=[f"| F{k:03d} | {c(x['item'])} | {c(x['title'])} | {c(x['fix'])} |" for k,x in enumerate(F,1) if x['sev']==sv]+['']
o+=['## Files the owner needs to download','','Each source is closed, refuses automated downloads, or shows a bot check. Nothing was worked around.','','### No independent source opened yet','','| Web | File or table needed |','|---|---|']
o+=[f'| `{i}` | {c(v[1])} |' for i,v in sorted(ST['webs-source'].items()) if v[0]=='UNVERIFIED']
o+=['','### Partly checked, one source still missing','','| Web | What was checked, what is missing |','|---|---|']
mg=lambda v:'Mangal copy' in v[1] and 'paper itself not opened' in v[1].lower()
o+=[f'| `{i}` | {c(v[1])} |' for i,v in sorted(ST['webs-source'].items()) if v[0]=='PARTIAL' and not mg(v)]
M=[i for i,v in sorted(ST['webs-source'].items()) if v[0]=='PARTIAL' and mg(v)]
o+=['',f'### Links rebuilt from a database copy, paper not opened ({len(M)} webs)','','The links match the open Mangal database. That does not prove the database matches the paper: for `del-mar-kelp-bed-web` and `los-monegros-salt-lakes` the paper was opened later and it did not.','','| Web | Paper needed |','|---|---|']
o+=[f"| `{i}` | {c(W[i][1]['meta']['citations'][0])} |" for i in M]
H=[i for i,(f,w) in W.items() if 'human-reviewed' in w['meta'].get('curator','')]
o+=['',f'## Webs labelled "human-reviewed" ({len(H)})','','This claim cannot be checked from the repository. Please confirm that a person reviewed each one, or remove the words.','',', '.join(f'`{i}`' for i in sorted(H)),'']
open(A+'SUMMARY.md','w').write('\n'.join(o)+'\n');print(settled,tot,vc,S,len(M),len(H))
