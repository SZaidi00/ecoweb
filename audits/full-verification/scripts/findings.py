"""findings.jsonl -> FINDINGS.md. Add with: python3 findings.py add SEV ITEM TITLE EVIDENCE FIX"""
import json,sys,pathlib
A=pathlib.Path(__file__).resolve().parents[1];F=A/'findings.jsonl'
if len(sys.argv)>2:
    with open(F,'a') as f: f.write(json.dumps(dict(zip(['sev','item','title','evidence','fix'],sys.argv[2:7])),ensure_ascii=False)+'\n')
R=[json.loads(l) for l in open(F)];O=['Critical','High','Medium','Low']
o=['# Findings','','Nothing has been fixed. Ranked by severity. Generated from `findings.jsonl`.','']
for s in O:
    r=[(i,x) for i,x in enumerate(R,1) if x['sev']==s];o+=[f'## {s} ({len(r)})','']
    for i,x in r: o+=[f"### F{i:03d}. {x['title']}",'',f"- **Where:** {x['item']}",f"- **Evidence:** {x['evidence']}",f"- **Proposed fix:** {x['fix']}",'']
(A/'FINDINGS.md').write_text('\n'.join(o));print({s:sum(x['sev']==s for x in R) for s in O})
