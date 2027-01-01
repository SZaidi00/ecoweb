"""F014 review check: apply each audit mutation to a copy of a real web and run validate.py on it.

Usage: python3 -I validator_mutations.py REPO OUT_DIR
Writes mutated copies to OUT_DIR only; reports whether validate.py rejected each one.
"""
import json, subprocess, sys, pathlib, copy
repo, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
base = json.loads((repo / 'data/webs/marine/barents-sea.json').read_text())
prod = next(n for n in base['nodes'] if n['functionalRole'] == 'producer')
top = max(base['nodes'], key=lambda n: n['trophicLevel'])
low = next(n for n in base['nodes'] if n['functionalRole'] == 'primary-consumer')
def m_name(w): return 'wrong-name'
cases = {
    'file name differs from meta.id': (lambda w: None, 'wrong-name'),
    'date 2026-13-45': (lambda w: w['meta'].update(dateCurated='2026-13-45'), None),
    'sourceUrl not a URL': (lambda w: w['meta'].update(sourceUrl='not a url'), None),
    'producer at trophic level 3': (lambda w: [n.update(trophicLevel=3) for n in w['nodes'] if n['id'] == prod['id']], None),
    'producer eats an animal': (lambda w: w['edges'].append({'prey': low['id'], 'predator': prod['id'], 'qualitative': True}), None),
    'layout contradicts trophic levels': (lambda w: [n['layout'].update(y=1) for n in w['nodes'] if n['id'] == top['id']], None),
    'citation of spaces only': (lambda w: w['meta']['citations'].append('   '), None),
}
for label, (change, name) in cases.items():
    w = copy.deepcopy(base); change(w)
    d = out / label.replace(' ', '_'); d.mkdir(parents=True, exist_ok=True)
    f = d / f"{name or w['meta']['id']}.json"
    f.write_text(json.dumps(w))
    r = subprocess.run([sys.executable, str(repo / 'scripts/pipeline/validate.py'), str(f)], capture_output=True, text=True)
    errs = [l for l in r.stdout.splitlines() if l.startswith('error')]
    print(f"{label}: exit {r.returncode}; {errs[0][:140] if errs else 'no error line'}")
