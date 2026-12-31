"""team_vb.py FILE.xlsx -- rebuild team-tropical-mammal-webs from sheet VB of the paper's supplement (codes 1 known, 2 inferred)."""
import openpyxl,json,sys
w=json.load(open('data/webs/terrestrial-forest/team-tropical-mammal-webs.json'))
s=openpyxl.load_workbook(sys.argv[1],data_only=True)['VB']
R=list(s.iter_rows(values_only=True));h=next(i for i,r in enumerate(R) if r[2]=='Species')
H=[str(c).strip() if c else '' for c in R[h]]
src={}
for r in R[h+1:]:
    if not r[2]: print('row',r[:4]);continue
    for c,v in zip(H[3:],r[3:]):
        if c and str(v) not in('0','na','None'): src[(c,str(r[2]).strip())]=str(v)
def lat(n):
    import re
    for u in n.get('externalLinks',[]):
        m=re.search(r'wiki/([^#?]+)',u['url'] if isinstance(u,dict) else u)
    return n
for n in w['nodes']: print(n['id'],n['displayName'],n.get('scientificName'),n.get('alsoKnownAs'),n['trophicLevel'])
print(H[3:]);print(len(src),src)
print(len(w['edges']));print([(e['prey'],e['predator'],e.get('weight')) for e in w['edges']])
print(w['meta']['licenseNote'])
A={n['alsoKnownAs'][0]:n['id'] for n in w['nodes']}
S={(A[a],A[b]) for (a,b),v in src.items() if v=='1'};E={(e['prey'],e['predator']) for e in w['edges']}
print('RESULT known',len(S),'web',len(E),'missing',S-E,'extra',E-S,'possible',sum(v=='2' for v in src.values()))
L={n['id']:n['trophicLevel'] for n in w['nodes']};T={i:2.0 for i in L}
for _ in range(99):
    for i in L:
        p=[T[a] for a,b in S if b==i]
        if p: T[i]=1+sum(p)/len(p)
print('TL off',{i:(L[i],round(T[i],2)) for i in L if abs(L[i]-T[i])>.006})
