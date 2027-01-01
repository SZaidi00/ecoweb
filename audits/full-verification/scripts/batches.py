"""batches.py -- write batch-01.md ... batch-25.md (10 webs each) and the full-verification table in audits/AUDIT-REGISTER.md.
Overall verdict: FAIL if the source check failed or a Critical/High finding names the web; NEEDS FIXES if any check found a fault;
UNVERIFIED if no fault was found but a source could not be opened in full; PASS only if every check is complete."""
import json,glob,re,hashlib,collections,os,datetime
A='audits/full-verification/';ST=json.load(open(A+'status.json'));F=[json.loads(l) for l in open(A+'findings.jsonl')]
COMMIT='2affd569';W=[]
for f in sorted(glob.glob('data/webs/*/*.json')): W.append((f,json.load(open(f))))
APP={65,66,67,69,70,107,1}  # findings about the app or an index, which mention webs only as examples
def hits(i):
    r=re.compile(r'(?<![\w-])'+re.escape(i)+r'(?![\w-])')
    return [(k,x) for k,x in enumerate(F,1) if k not in APP and r.search(' '.join(map(str,x.values())))]
rows=[];n=0;tot=collections.Counter()
for old in glob.glob(A+'batch-*.md'): os.remove(old)
for b in range(0,len(W),10):
    n+=1;o=[f'# Batch {n:02d}','',f'Webs {b+1}-{min(b+10,len(W))} of {len(W)}, at commit `{COMMIT}`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.','','| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |','|---|---|---|---|---|---|'];D=[]
    for f,w in W[b:b+10]:
        i=w['meta']['id'];s,c,t=(ST[k].get(i,['not started','']) for k in('webs-source','webs-citation','webs-text'));a=ST['app'].get('web page: '+i,['not started',''])
        H=hits(i);own=[x for x in H if i in str(x[1]['item']) and x[1]['sev'] in('Critical','High')]
        vs=[s[0],c[0],t[0],a[0]]
        v='FAIL' if 'FAIL' in vs or own else 'NEEDS FIXES' if 'NEEDS FIXES' in vs else 'PASS' if set(vs)=={'PASS'} else 'UNVERIFIED'
        tot[v]+=1;o.append(f'| `{i}` | **{v}** | {s[0]} | {c[0]} | {t[0]} | {a[0]} |')
        op=[(k,x) for k,x in(('Source',s),('Citations',c)) if x[0] in('PARTIAL','UNVERIFIED','DEFERRED','not started')]
        D+=['',f"## {i}",'',f"`{f}`: {len(w['nodes'])} nodes, {len(w['edges'])} links, badge {w['meta']['provenance']}, label \"{w['meta'].get('curator','')}\"",'',f'- Source and links: {s[0]}. {s[1]}',f'- Citations: {c[0]}. {c[1]}',f'- Text: {t[0]}. {t[1]}',f'- App: {a[0]}. {a[1]}']
        D+=[f"- F{k:03d} ({x['sev']}): {x['title']}" for k,x in H]
        opn='; '.join(f'{k}: {x[1] or "source not opened yet"}' for k,x in op).replace('|','/') or 'none'
        rows.append(f"| `{i}` | `{f}` | `{COMMIT}` | `{hashlib.sha256(open(f,'rb').read()).hexdigest()}` | {datetime.date.today()} | **{v}** | {'Links and weights; ' if s[0] in('PASS','NEEDS FIXES','FAIL') else ''}all text, levels, pin, removals, browser | {opn} | [batch-{n:02d}](full-verification/batch-{n:02d}.md){' '+', '.join(f'F{k:03d}' for k,_ in H) if H else ''} |")
    open(A+f'batch-{n:02d}.md','w').write('\n'.join(o+D)+'\n')
R='audits/AUDIT-REGISTER.md';t=open(R).read();M='\n## Full verification of all 250 webs\n';t=t.split(M)[0].rstrip('\n')+'\n'
t+=M+f'\nIndependent check of the whole repository at `{COMMIT}`. PASS means every check is complete. UNVERIFIED means no fault was found but at least one source could not be opened in full. Overall: '+', '.join(f'{k} {v}' for k,v in tot.most_common())+'. Details: [full-verification/PROGRESS.md](full-verification/PROGRESS.md).\n\n| Web id | File | Audited at commit | Web file SHA-256 at audit | Audit date (UTC) | Verdict | Checked in full | Still open / unverified | Report |\n|---|---|---|---|---|---|---|---|---|\n'+'\n'.join(rows)+'\n'
open(R,'w').write(t);print(tot,n)
