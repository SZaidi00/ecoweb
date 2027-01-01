"""Damiano & Lercari 2022 Table 2A (two page pictures, SciELO PDF pp. 19-20), typed by hand from the picture, checked against printed sums and Table 1A trophic levels."""
from matrix_lib import *
G='Tt Pb Of Sb Gg Ub Sq GP Fl Sg Pr Ms Om MA Rv MY CY CA Hb LG Sc Ra ZC Pf Rb Po Sh My Ob Be Cf He Lb ZH Ph De Di'.split()
# picture 1: prey row -> {predator:value}
P1=dict(
Ub='Tt .004 Pb .01996 Of .00202 Sb .00802 Ub .002 GP .001 Sg .00091 Ms .001 Om .00095',
Sq='Pb .18164 Of .00404 Sb .00501 Gg .01602 Sq .06306 GP .02498 Fl .00596 Sg .00501 Om .02298 CY .00044',
GP='Tt .0002 Sb .06414 Gg .22122 Ub .02098 GP .02697 Sg .00501 Om .02697',
Fl='Of .00505 Sb .002 Gg .01301 GP .05195 Fl .09443 Sg .02004 Ms .01097 Om .02997 MY .00501',
Sg='Of .02119 GP .04296 Fl 0 Sg .00501 Ms .01196',
Pr='Of .02119 Sb .001 Fl 0 Sg .01002 Ms .01196 Om .00999 CY .00037',
Ms='Of .02119 Gg .01201 Fl 0 Sg .01603',
Om='Pb .00096 Of .0001 Sb .00911 Gg .00501 Ub .00999 GP .00989 Fl 0 Sg .00095 Pr .00055 Ms .01097 Om .01998',
MA='Tt .65934 Pb .01098 Of .10495',
MY='Tt .2038 Pb .22855 Of .21899 Sb .30465 GP .04795 Fl .1004 Sg .02906 Pr .02497 Ms .01097 Om .12298 MY .0006 CY .01907',
CY='Tt .002 Pb .23853 Of .26945 Sb .12427 Gg .1031 Ub .45557 GP .04096 Fl 0 Sg .22047 Pr .02697 Ms .01196 Om .03297 MY .02005 CY .02108',
CA='Tt .06394 Pb .01098 Of .05248 Gg .31131 Ub .20081',
Hb='Gg .002 Ms .01196 Om .00999 MY .001',
LG='Gg .002 Ms .01296',
Sc='Tt .00599 Pb .08583 Of .02018 Sb .05311 Gg .07407 Ub .003 GP .053 Sg .0481 Pr .10189 Ms .01097 Om .05795 MA .01401 MY .01203 CY .00095',
Ra='Of .02119 Gg .02603 Ub .01199 GP .04985 Sg .01904 Ms .01196 Om .00999',
ZC='GP .001 Om .002 MA .01201 MY .0001 CY .01004',
Pf='Tt .06094 Pb .06587 Of .13624 Sb .0842 Gg .05105 Ub .01499 Sq .68268 GP .04795 Fl .11531 Sg .00902 Pr .04695 Ms .0012 Om .03597 MA .00601 MY .00902 CY .00088',
Po='Pb .002 Sq .01101 GP .00999 Fl .00895 Pr .04895 Ms .08574 Om .19391 MA .02703 MY .09021',
Sh='Pb .06887 Sb .00075 Gg .00701 Ub .2078 Sg .05111 Pr .19679 Om .15186 MA .05606 MY .6074 CY .56205',
My='Rv .11111',
Ob='Sb .00975 Gg .03804 Ub .01998 Sq .24324 GP .4036 Fl .334 Sg .00301 Pr .22876 Ms .58225 Om .04596 MA .07007 MY .00401 CY .00089',
Be='Ub .00095 Om .06594 MA .79079 Rv .61428',
Cf='Rv .10794',He='Ub .005 Pr .04995 MA .001 CY .00502',Lb='Rv .16667',
ZH='GP .003 Om .002 MA .01301 MY .0451 CY .09033',
De='Sb .0531 Gg .10611 Ub .02098 GP .11389 Fl .33 Sg .402 Pr .11088 Ms .1 MY .14333 CY .09434',
Di='Of .051 Sb .1 Ub .026 Fl .0113 Ms .004')
P2=dict(Ub='Pf .00035',Sq='CA .0009 Ra .00092 Pf .00878',Pr='CA .0001 Hb .00013',Om='CA .0019 Pf .00097',Rv='Hb .0361 Sc .04709',
MY='CA .08016 Sc .00501 Ra .01204',CY='CA .03607 Sc .00501 Ra .01204 Pf .0004',Hb='Hb .07621',LG='LG .02792 Ra .00301',Sc='CA .03807 Sc .00501 Ra .01003',
ZC='Sc .00802 ZC .1003 Pf .00997 Rb .01491 Po .01502 Sh .00299',Pf='CA .00902 Hb .0006 Sc .002 Ra .01892 Pf .00897',Rb='Hb .34597 Rb .04374 Po .00087',
Po='Sc .22946 Ra .13944 Po .02203 Sh .00898',Sh='CA .17133 Sc .09719 Ra .10433 Pf .01396 Sh .04991',My='Hb .05716 Rb .1294',
Ob='CA .00902 LG .02193 Sc .00902 Ra .00903 Pf .00299 Po .004 Sh .00088 My 0 Ob .02196',Be='CA .00095 LG .10469 Sc .0002 Ra .15549',Cf='Sc .0521 Ra .05516',
He='Sc .04709 Ra .00208 Po .00092 Sh .00092',Lb='LG .56032 Sc 0 Ra .00301',ZH='Sc .00802 ZC .3009 Pf .38989 Rb .03479 Po .03504 Sh .02296 My .045',
Ph='ZC .2006 Pf .20542 Rb .3008 Po .30637 Sh .12378 My .7 Ob .42515 Be .8 Cf .8 Lb .8 ZH .59702',
De='CA .2575 Hb .2858 LG .285 Sc .35671 Ra .474 ZC .1003 Pf .26524 Rb .47575 Po .616 Sh .64983 My .25 Ob .48 Be .2 Cf .2 He 1 Lb .2 ZH .0995')
IMP=dict(Pb=.07485,Of=.05,Sb=.19,Gg=.01201,GP=.071,Sg=.155,Pr=.16383,Ms=.11,Om=.11489,MY=.06214,CY=.19571,CA=.39677,Hb=.19856,Sc=.12826,ZC=.29789,Pf=.10271,Sh=.13975,Ob=.073,ZH=.30348)
D={}
for P in(P1,P2):
    for prey,s in P.items():
        t=s.split()
        for a,b in zip(t[::2],t[1::2]):
            assert a in G and prey not in D.get(a,{}),(prey,a);D.setdefault(a,{})[prey]=float(b)
TL=dict(Tt=3.9,Pb=3.9,Of=3.7,Sb=3.5,Gg=3.7,Ub=3.6,Sq=3.4,GP=3.2,Fl=2.9,Sg=2.9,Pr=3,Ms=3,Om=3,MA=3,MY=2.9,Rv=3,CY=2.9,CA=2.8,Hb=2.8,LG=2.7,Sc=2.7,Ra=2.5,ZC=2.5,Pf=2.4,Rb=2.2,Po=2,Sh=2,My=2,Ob=2,Be=2,Cf=2,He=2,Lb=2,ZH=2,Ph=1,De=1,Di=1)
BQ=dict(Tt=(.011,14.585),Pb=(.0142,27.295),Of=(.0186,17.182),Sb=(.0097,71.678),Gg=(.0142,3.208),Ub=(.1381,4.119),Sq=(.0653,15),GP=(.4308,4.409),Fl=(.7651,2.967),Sg=(1.7128,3.009),Pr=(.512,6.485),Ms=(.6772,4.57),Om=(.2193,5.912),MA=(6.0159,3.013),MY=(4.9077,6.314),Rv=(15.189,2.824),CY=(9.7492,7.15),CA=(7.0798,3.465),Hb=(.2079,8.091),LG=(2.81,7.587),Sc=(3.612,4.012),Ra=(7.1773,2.857),ZC=(1.1586,62.305),Pf=(4.3807,6.425),Rb=(.2304,14.182),Po=(16.422,17.189),Sh=(46.582,14.488),My=(27.868,6.785),Ob=(1.6838,16.141),Be=(23.961,7.873),Cf=(11.928,7.418),He=(1.718,8.981),Lb=(11.476,7.524),ZH=(5,325.089))
q={k:a*b for k,(a,b) in BQ.items()}
T=dict(TL)
for _ in range(300):
    for c in D: T[c]=1+sum(v*T[p] for p,v in D[c].items())/sum(D[c].values())
for c in D:
    s=sum(D[c].values())+IMP.get(c,0)
    if abs(s-1)>.0025 or abs(T[c]-TL[c])>.12: print(c,'sum',round(s,4),'TL calc',round(T[c],2),'printed',TL[c])
M=dict(Tt='bottlenose-dolphin',Pb='franciscana-dolphin',Of='south-american-sea-lion',Sb='seabirds',Gg='tope-shark',Ub='brazilian-codling',Sq='squids',GP='demersal-bottom-fishes',Sc='demersal-bottom-fishes',Pr='demersal-bottom-fishes',Hb='demersal-bottom-fishes',Fl='flatfishes',Sg='coastal-sharks-and-rays',Ms='coastal-sharks-and-rays',Ra='coastal-sharks-and-rays',Om='hake-and-other-marine-fishes',MA='whitemouth-croaker-adult',MY='whitemouth-croaker-juvenile',CA='striped-weakfish-adult',CY='striped-weakfish-juvenile',Pf='pelagic-fishes',Rv='whelks',LG='whelks',Cf='asian-clam',Be='bivalves-and-mussels',My='bivalves-and-mussels',Lb='bivalves-and-mussels',Sh='shrimps',Po='polychaetes-and-benthos',He='polychaetes-and-benthos',Rb='polychaetes-and-benthos',Ob='polychaetes-and-benthos',ZC='zooplankton',ZH='zooplankton',Ph='phytoplankton',De='detritus',Di='fishery-discards')
if __name__=='__main__':
    D={c:{p:v for p,v in d.items() if v>0} for c,d in D.items()}
    compare('rio-de-la-plata',D,M,q=q,tol=1.5e-3)
    P=pool(D,M,q);F={}
    for (a,b),v in P.items(): F.setdefault(b,{})[a]=round(v,4)
    for c in('zooplankton','polychaetes-and-benthos','striped-weakfish-adult','whelks','demersal-bottom-fishes','coastal-sharks-and-rays','bivalves-and-mussels','brazilian-codling'): print(c,dict(sorted(F[c].items(),key=lambda z:-z[1])))
