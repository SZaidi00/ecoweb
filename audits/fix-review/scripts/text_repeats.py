"""Find node descriptions that repeat the same trophic-level sentence, at one revision.

Usage: python3 -I text_repeats.py REPO REV
"""
import json, re, subprocess, sys, collections
repo, rev = sys.argv[1], sys.argv[2]
files = [f for f in subprocess.run(['git', '-C', repo, 'ls-tree', '-r', '--name-only', rev, 'data/webs'], capture_output=True, text=True).stdout.split() if f.count('/') == 3]
pat = re.compile(r'Trophic level (\d+(?:\.\d+)?)[^.]*\.\s+Trophic level \1\b')
hits = collections.Counter(); ex = {}
for f in files:
    w = json.loads(subprocess.run(['git', '-C', repo, 'show', f'{rev}:{f}'], capture_output=True, text=True).stdout)
    for n in w['nodes']:
        if pat.search(n['description']):
            hits[w['meta']['id']] += 1; ex.setdefault(w['meta']['id'], n['id'])
print(rev, 'webs', len(hits), 'descriptions', sum(hits.values()))
for k, v in hits.most_common(): print(f'  {k}: {v} (e.g. {ex[k]})')
