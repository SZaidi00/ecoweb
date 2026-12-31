"""lake-vortsjarv from figshare 19089959 tinw_a_2031813_sm5047.docx (Table S1). usage: FILE"""
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from docxtab import tables;from matrix_lib import compare
T=tables(sys.argv[1])[0];h=T[0]
O='large-phytoplankton small-phytoplankton emergent-macrophytes floating-macrophytes submerged-macrophytes protozooplankton metazooplankton macrozoobenthos ruffe roach bleak white-bream bream smelt perch eel pikeperch-larvae pikeperch-juveniles pikeperch-adults pike-larvae pike-juveniles pike-adults detritus'.split()
D={}
for r in T[1:]:
    for c,v in zip(h[2:],r[2:]):
        if v: D.setdefault(int(c),{})[int(r[0])]=float(v)
print({O[c-1]:round(sum(d.values()),3) for c,d in D.items()})
compare('lake-vortsjarv',D,{i+1:n for i,n in enumerate(O)})
