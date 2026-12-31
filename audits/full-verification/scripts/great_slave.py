import re,sys
from matrix_lib import compare
T=open(sys.argv[1]).read();b=T[T.rindex('Table 3. Balanced diet matrix'):T.rindex('Table 4. Trophic transfer')]
ids='lake-trout northern-pike inconnu walleye burbot ciscoes sculpins lake-whitefish arctic-grayling round-whitefish suckers chub other-fish mysis-relicta zooplankton amphipods other-benthos phytoplankton detritus'.split()
D={i:{} for i in range(1,18)}
for l in b.split('\n'):
    m=re.match(r'\s*(\d+)\s+([A-Za-z ]+?)\s+((?:-|[\d.]+)(?:\s+(?:-|[\d.]+)){16})\s*$',l)
    if m and int(m[1])<20:
        for j,v in enumerate(m[3].split()):
            if v!='-' and float(v): D[j+1][int(m[1])]=float(v)
t=T[T.rindex('Table 2. Balanced parameter'):];tl={}
for i,m in enumerate(re.finditer(r'^ ([A-Z][A-Za-z ]+?)\s{3,}(\d\.\d)\s+(\d+\.\d+)',t,re.M)):
    if i<19: tl[ids[i]]=float(m[2])
print(len(tl));compare('great-slave-lake',D,{i+1:x for i,x in enumerate(ids)},tl=tl)
