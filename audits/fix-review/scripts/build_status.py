"""Build FINDINGS-STATUS.md and NEW-PROBLEMS.md from verdicts.jsonl and new-problems.jsonl.

Usage: python3 -I build_status.py AUDIT_FINDINGS_MD REVIEW_DIR
AUDIT_FINDINGS_MD is audits/full-verification/FINDINGS.md from the audit/full-verification branch.
"""
import json, re, sys, collections
findings_md, out = sys.argv[1], sys.argv[2]
text = open(findings_md).read()
order, sev, title, where = [], {}, {}, {}
cur = None
for line in text.splitlines():
    m = re.match(r'## (Critical|High|Medium|Low)', line)
    if m: cur = m.group(1)
    m = re.match(r'### (F\d+)\. (.*)', line)
    if m:
        order.append(m.group(1)); sev[m.group(1)] = cur; title[m.group(1)] = m.group(2)
    m = re.match(r'- \*\*Where:\*\* (.*)', line)
    if m and order: where[order[-1]] = m.group(1)
v = {}
for l in open(f'{out}/verdicts.jsonl'):
    if l.strip():
        r = json.loads(l); v[r['id']] = r
counts = collections.Counter(v[f]['status'] for f in order if f in v)
lines = ['# Status of the 147 audit findings after pull requests #78 to #82', '',
         'Each finding from `audits/full-verification/FINDINGS.md` (branch audit/full-verification) is marked',
         '**verified fixed**, **not fixed**, **disputed** or **not fully checked**. "Verified fixed" is used only',
         'where I opened the source (or the finding needed none) and saw the fix in the file. "Not fully checked"',
         'means the file shows the change the audit asked for, but I could not reopen the source; the evidence',
         'names the file needed.', '',
         f'Marked so far: {sum(counts.values())} of {len(order)}. ' + ', '.join(f'{k}: {n}' for k, n in sorted(counts.items())), '']
for s in ('Critical', 'High', 'Medium', 'Low'):
    ids = [f for f in order if sev[f] == s]
    lines += [f'## {s} ({len(ids)})', '', '| No. | Where | Status | PR | Evidence |', '|---|---|---|---|---|']
    for f in ids:
        r = v.get(f)
        st = r['status'] if r else 'pending'
        ev = (r['note'] if r else '').replace('|', '\\|')
        lines.append(f"| {f} | {where.get(f,'').replace('|','/')[:80]} | **{st}** | {r['pr'] if r else ''} | {ev} |")
    lines.append('')
open(f'{out}/FINDINGS-STATUS.md', 'w').write('\n'.join(lines) + '\n')
n = [json.loads(l) for l in open(f'{out}/new-problems.jsonl') if l.strip()]
nl = ['# New problems found while reviewing the fixes', '',
      'Problems that the fix pull requests introduced or left in the changed files, with a suggested correction.', '',
      '| No. | Severity | PR | Where | Problem | Suggested correction |', '|---|---|---|---|---|---|']
for r in n:
    nl.append('| ' + ' | '.join(r[k].replace('|', '\\|') for k in ('id', 'sev', 'pr', 'where', 'problem', 'fix')) + ' |')
open(f'{out}/NEW-PROBLEMS.md', 'w').write('\n'.join(nl) + '\n')
print(dict(counts), len(n))
