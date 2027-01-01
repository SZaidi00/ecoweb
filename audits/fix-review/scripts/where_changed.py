"""For each audit finding, list the web files it names and the fix steps that changed them.

Usage: python3 -I where_changed.py REPO AUDIT_FINDINGS_MD
Reads git history only; changes nothing.
"""
import re, subprocess, sys, json, pathlib
repo, findings = sys.argv[1], sys.argv[2]
steps = ['origin/main', 'origin/fix/step-1-critical-webs', 'origin/fix/step-2-high-webs',
         'origin/fix/step-3-high-app', 'origin/fix/step-4-medium', 'origin/fix/step-5-low']
names = ['#78', '#79', '#80', '#81', '#82']
def git(*a):
    return subprocess.run(['git', '-C', repo, *a], capture_output=True, text=True).stdout
ids = {}
for p in git('ls-tree', '-r', '--name-only', steps[-1], 'data/webs').split():
    if p.endswith('.json') and p.count('/') == 3:
        ids[pathlib.Path(p).stem] = p
changed = []
for a, b in zip(steps, steps[1:]):
    changed.append(set(git('diff', '--name-only', a, b).split()))
text = open(findings).read()
out = {}
for blk in re.split(r'\n### ', text)[1:]:
    num = blk.split('.')[0]
    where = re.search(r'\*\*Where:\*\* (.*)', blk).group(1)
    webs = [i for i in ids if re.search(r'(?<![a-z0-9-])' + re.escape(i) + r'(?![a-z0-9-])', where)]
    rec = {}
    for w in webs:
        rec[w] = [n for n, c in zip(names, changed) if ids[w] in c]
    out[num] = {'where': where, 'webs': rec}
json.dump(out, sys.stdout, indent=1)
