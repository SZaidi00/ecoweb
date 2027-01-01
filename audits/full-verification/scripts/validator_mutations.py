"""Feed deliberately broken copies of a web to validate.py and see which documented rules it enforces."""
import json,copy,subprocess,tempfile,pathlib,sys
R=pathlib.Path(__file__).resolve().parents[3]
src=json.load(open(R/'data/webs/marine/prince-william-sound.json'))
def run(muts,fname='prince-william-sound.json',extra=None):
    w=copy.deepcopy(src); muts(w)
    with tempfile.TemporaryDirectory() as d:
        p=pathlib.Path(d)/w['meta'].get('biome','marine'); p.mkdir()
        (p/fname).write_text(json.dumps(w))
        if extra: extra(p,w)
        r=subprocess.run([sys.executable,str(R/'scripts/pipeline/validate.py'),'--webs-dir',d],capture_output=True,text=True)
        return r.returncode,[l for l in r.stdout.splitlines() if l.startswith('error')][:2]
def s(path,v):
    def f(w):
        o=w
        for k in path[:-1]: o=o[k]
        o[path[-1]]=v
    return f
def dupedge(w): w['edges'].append(copy.deepcopy(w['edges'][0]))
def pos_tl(w): w['nodes'][0]['trophicLevel']=0.5
def tl_basal_high(w):
    n=next(n for n in w['nodes'] if n['functionalRole']=='producer'); n['trophicLevel']=3
def basal_eats(w):
    n=next(n for n in w['nodes'] if n['functionalRole']=='producer'); w['edges'].append({'prey':w['edges'][0]['predator'],'predator':n['id'],'qualitative':True})
def layout_bad(w): w['nodes'][0]['layout']['y']=100-w['nodes'][0]['layout']['y']
def lat(w): w['meta']['lat']=95
tests={'baseline':lambda w:None,'file name != meta.id':None,'invalid date 2026-13-45':s(['meta','dateCurated'],'2026-13-45'),
'sourceUrl not a URL':s(['meta','sourceUrl'],'not a url'),'duplicate edge':dupedge,'trophicLevel 0.5':pos_tl,'producer at TL 3':tl_basal_high,
'producer that eats an animal':basal_eats,'layout y order broken':layout_bad,'lat 95':lat,'curator empty':s(['meta','curator'],''),
'tagline 121 chars':s(['meta','tagline'],'x'*121),'whitespace citation':s(['meta','citations'],[' '])}
for k,m in tests.items():
    if k=='file name != meta.id': print(k,run(lambda w:None,fname='something-else.json'))
    else: print(k,run(m))
