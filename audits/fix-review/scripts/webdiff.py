"""Show a structured difference for one web between two git revisions.

Usage: python3 -I webdiff.py REPO WEB_ID [OLD_REV] [NEW_REV] [--text]
Prints changed meta fields, added/removed nodes and edges, changed weights,
and (with --text) changed node descriptions.
"""
import json, subprocess, sys
args = [a for a in sys.argv[1:] if not a.startswith('--')]
repo, wid = args[0], args[1]
old = args[2] if len(args) > 2 else 'origin/main'
new = args[3] if len(args) > 3 else 'origin/fix/step-5-low'
text = '--text' in sys.argv
def load(rev):
    names = subprocess.run(['git', '-C', repo, 'ls-tree', '-r', '--name-only', rev, 'data/webs'],
                           capture_output=True, text=True).stdout.split()
    p = [n for n in names if n.endswith('/' + wid + '.json')]
    if not p:
        return None
    return json.loads(subprocess.run(['git', '-C', repo, 'show', f'{rev}:{p[0]}'],
                                     capture_output=True, text=True).stdout)
a, b = load(old), load(new)
if a is None or b is None:
    print('missing in', old if a is None else new); sys.exit()
for k in sorted(set(a['meta']) | set(b['meta'])):
    if a['meta'].get(k) != b['meta'].get(k):
        print(f'META {k}:\n  - {a["meta"].get(k)}\n  + {b["meta"].get(k)}')
na = {n['id']: n for n in a['nodes']}; nb = {n['id']: n for n in b['nodes']}
for i in na.keys() - nb.keys(): print('NODE removed', i)
for i in nb.keys() - na.keys(): print('NODE added', i, nb[i]['displayName'])
for i in na.keys() & nb.keys():
    for f in ('displayName', 'kind', 'trophicLevel', 'functionalRole', 'alsoKnownAs', 'externalLinks', 'metrics'):
        if na[i].get(f) != nb[i].get(f):
            print(f'NODE {i} {f}: {na[i].get(f)} -> {nb[i].get(f)}')
    if text and na[i]['description'] != nb[i]['description']:
        print(f'DESC {i}:\n  - {na[i]["description"]}\n  + {nb[i]["description"]}')
ea = {(e['prey'], e['predator']): e.get('weight', 'Q') for e in a['edges']}
eb = {(e['prey'], e['predator']): e.get('weight', 'Q') for e in b['edges']}
for k in sorted(ea.keys() - eb.keys()): print('EDGE removed', k, ea[k])
for k in sorted(eb.keys() - ea.keys()): print('EDGE added', k, eb[k])
for k in sorted(ea.keys() & eb.keys()):
    if ea[k] != eb[k]: print('EDGE weight', k, ea[k], '->', eb[k])
print(f'nodes {len(na)}->{len(nb)} edges {len(ea)}->{len(eb)}')
