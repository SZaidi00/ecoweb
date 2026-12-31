"""Karnataka Table 3 is a scan; values below typed from the page image (row: nonzero values left to right with printed column)."""
from matrix_lib import web
import collections
ids={1:'marine-mammals',2:'sharks',3:'skates-rays',4:'large-pelagics',5:'tunas',6:'cephalopods',7:'large-benthopelagics',8:'large-benthic-carnivores',9:'medium-benthic-carnivores',10:'small-benthic-carnivores',11:'small-benthopelagics',12:'mackerel',13:'clupeids',14:'anchovies',15:'crabs-lobsters',16:'shrimps',17:'benthic-omnivores',18:'heterotrophic-benthos',19:'meiobenthos',20:'micro-nekton',21:'large-zooplankton',22:'micro-zooplankton',23:'phytoplankton',24:'detritus'}
tl=[4.06,4.45,3.59,4.18,4.14,4.18,4.15,4.14,3.19,2.68,3.88,2.0,2.95,3.49,2.89,3.02,2.55,2.32,2.02,3.24,2.58,2.0,1,1]
R={4:{2:.192,4:.078},6:{1:.071,2:.107,4:.079,6:.031,7:.062,8:.057,12:.005},7:{2:.134,3:.002,4:.105,6:.031},8:{1:.073,3:.013,4:.042,6:.129,7:.061,8:.023,11:.046},9:{2:.025,4:.056,7:.009,8:.025},
10:{1:.201,2:.010,3:.352,4:.126,5:.002,6:.122,7:.064,8:.065,11:.048},11:{2:.003,3:.022,4:.027,5:.056,7:.146,8:.001},12:{4:.092,6:.059,8:.007},13:{1:.045,2:.110,3:.003,4:.057,5:.211,6:.044,7:.062,8:.004,11:.003},
14:{1:.036,2:.143,3:.171,4:.087,5:.229,6:.231,7:.005,8:.266,11:.211,15:.037},15:{3:.027,4:.035,6:.021,7:.091,8:.084},16:{1:.428,2:.034,3:.006,4:.015,5:.480,6:.325,7:.112,8:.169,11:.171,15:.003},
17:{1:.142,2:.224,3:.075,4:.164,5:.016,6:.038,7:.128,8:.189,9:.057,10:.041,11:.045},18:{2:.003,3:.198,8:.002,9:.013,10:.010,11:.002,13:.002,14:.013,15:.140,16:.012,17:.197,18:.020},
19:{2:.008,5:.007,9:.004,10:.051,11:.040,14:.012,15:.596,16:.154,17:.214,18:.143,19:.021},20:{3:.004,4:.015,7:.168,8:.114,9:.258,10:.099,11:.189,13:.125,14:.121,16:.015,18:.013},
21:{1:.003,7:.001,9:.312,10:.127,11:.134,13:.322,14:.631,15:.504,16:.045,17:.069,19:.588},22:{9:.007,10:.131,11:.012,13:.157,14:.188,16:.010,17:.001,18:.041,19:.002,20:.281,21:.584},
23:{9:.004,10:.026,11:.027,12:.893,13:.297,14:.006,15:.006,16:.022,17:.102,18:.001,19:.075,20:.416,21:1.0},24:{2:.008,3:.126,4:.022,6:.053,8:.344,9:.515,10:.067,11:.107,12:.098,13:.029,14:.224,15:.299,16:.522,17:.624,18:.976,19:.043}}
W=web('karnataka-arabian-sea');rev={v:k for k,v in ids.items()}
E={(rev[e['prey']],rev[e['predator']]):e['weight'] for e in W['edges']}
print('edges',len(E));moved=0;SELF=collections.defaultdict(float)
for p,row in R.items():
    w=sorted((c,v) for (a,c),v in E.items() if a==p);src=sorted(row.values());ww=sorted(v for _,v in w)
    d=collections.Counter(src);d.subtract(collections.Counter(ww));d={k:v for k,v in d.items() if v}
    ch={c:v for c,v in w if row.get(c)!=v};
    if d or ch: print(p,ids[p],'| value difference (source minus web):',d,'| columns changed:',{ids[c]:v for c,v in ch.items()});moved+=len(ch)
    for v,n in d.items():
        if n==1: SELF[(p,p)]=v
print('moved',moved,'self',{ids[k[0]]:v for k,v in SELF.items()})
A=dict(E);A.update(SELF)
for c in range(1,23):
    s=sum(v for (a,b),v in A.items() if b==c);t=1+sum(v*tl[a-1] for (a,b),v in A.items() if b==c)/s
    print(c,ids[c],'sum',round(s,3),'TL calc',round(t,2),'print',tl[c-1],'' if abs(t-tl[c-1])<.011 and abs(s-1)<.0021 else '<<<')
