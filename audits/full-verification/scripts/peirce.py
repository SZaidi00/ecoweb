"""upper-peirce-reservoir: authors' Predation Matrix for Reservoir 6. usage: 'Reservoir 6 Predation Matrix.csv'"""
import sys,csv;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import compare
R=list(csv.reader(open(sys.argv[1],encoding='utf-8-sig')))
h=[x.strip() for x in R[0][1:]];print(h,[r[0] for r in R[1:]])
D={c:{} for c in h}
for r in R[1:]:
    for c,v in zip(h,r[1:]):
        if v and float(v): D[c][r[0].strip()]=float(v)
D={k:v for k,v in D.items() if v}
M={'CM':'channa-micropeltes','COr':'chitala-ornata','CT':'cichla-temensis','OM':'oxyeleotris-marmorata','GAu':'glossogobius-aureus','CS':'channa-striata','GA':'geophagus-altifrons','SF':'scleropages-formosus','MJ':'monopterus-javanensis','OG':'osphronemus-goramy','HB':'heterotilapia-buttikoferi'}
for x in set(h)|{r[0].strip() for r in R[1:]}:
    if x not in M: M[x]={'chironomidae':'chironomid-midges','bivalvia':'bivalves','gastropoda':'gastropods','decapoda':'decapods','odonata':'odonata','trichoptera':'trichoptera','copepoda':'copepods'}.get(x.lower().replace('.',' '),x.lower().replace('.','-').replace(' ','-'))
print('cells',sum(map(len,D.values())),'min',min(v for d in D.values() for v in d.values()));compare('upper-peirce-reservoir',D,M,tol=5e-5)
