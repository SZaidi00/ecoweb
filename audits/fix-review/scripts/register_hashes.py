"""Check audits/AUDIT-REGISTER.md hashes against the web files at the working tree.

Usage: python3 -I register_hashes.py REPO BASE_REV
For every web file changed between BASE_REV and the working tree, finds the register rows that name the web
and reports whether any recorded 64-hex hash equals the file's current SHA-256, and whether the last row does.
"""
import hashlib, pathlib, re, subprocess, sys, collections
repo, base = pathlib.Path(sys.argv[1]), sys.argv[2]
reg = (repo / 'audits/AUDIT-REGISTER.md').read_text().splitlines()
rows = collections.defaultdict(list)
for line in reg:
    m = re.match(r'\| `([a-z0-9-]+)`', line)
    if m:
        rows[m.group(1)].append(re.findall(r'\b[0-9a-f]{64}\b', line))
changed = [p for p in subprocess.run(['git', '-C', str(repo), 'diff', '--name-only', base, '--', 'data/webs'],
           capture_output=True, text=True).stdout.split() if p.count('/') == 3 and p.endswith('.json')]
ok = last_ok = 0; bad = []; missing = []
for p in changed:
    wid = pathlib.Path(p).stem
    f = repo / p
    if not f.exists():
        continue
    h = hashlib.sha256(f.read_bytes()).hexdigest()
    rs = rows.get(wid)
    if not rs:
        missing.append(wid); continue
    allh = {x for r in rs for x in r}
    lasth = [x for r in rs if r for x in r][-1:] if any(rs) else []
    if h in allh: ok += 1
    else: bad.append((wid, h[:12], [x[:12] for x in lasth]))
    if lasth and lasth[0] == h: last_ok += 1
print(f'changed web files still present: {len([p for p in changed if (repo/p).exists()])}')
print(f'current hash recorded in the register: {ok}; last recorded hash equals current: {last_ok}')
print(f'no register row: {len(missing)} {missing[:20]}')
print(f'hash not recorded: {len(bad)}')
for b in bad[:40]: print('  ', b)
