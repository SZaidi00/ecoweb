import sys,re,subprocess,collections,json
from pdf_matrix import words
from matrix_lib import web
pdf=sys.argv[1]
L=set();R=set();C=set()
for p in range(85,89):
    w=[q for q in words(pdf,p) if q[1]>120 and q[1]<720]
    y0=min(q[3] for q in w if q[4]=='code')
    hdr=[(q[0]+q[2],q[4]) for q in w if q[4].isdigit() and abs(q[3]-y0)<2.5]
    x0=min(h[0] for h in hdr)
    rows=[(q[1]+q[3],q[4]) for q in w if q[4].isdigit() and q[0]+q[2]<x0-6 and q[1]>y0]
    hdr=[h for h in hdr];C|={h[1] for h in hdr};R|={r[1] for r in rows}
    print(p,len(hdr),'cols',len(rows),'rows',end=' ')
    n=0
    for q in w:
        if q[1]>y0 and q[0]+q[2]>x0-4 and q[4]=='1':
            c=min(hdr,key=lambda h:abs(h[0]-q[0]-q[2]));r=min(rows,key=lambda r:abs(r[0]-q[1]-q[3]));L.add((r[1],c[1]));n+=1
    print(n,'ones')
print(len(R),len(C),R==C,len(L),'links; self',sum(a==b for a,b in L))
t=subprocess.run(['pdftotext','-layout','-f','58','-l','66',pdf,'-'],capture_output=True,text=True).stdout
S={}
for l in t.split('\n'):
    m=re.search(r'(?:^|\s)(\d{1,3})\s{2,}(\S.*)$',l)
    if m: S.setdefault(m[1],re.sub(r'\s{2,}',' | ',m[2]))
A=[c for c in sorted(C,key=int)]
json.dump({'L':sorted(L),'S':{c:S.get(c) for c in A}},open(sys.argv[2],'w'))
for c in A: print(c,S.get(c),'| eats',sum(b==c for a,b in L),'eaten by',sum(a==c for a,b in L))
W=web('grand-caricaie-cladietum-control')
G={'cladium-mariscus':'8','reeds-sedges-grasses':'6 20 28 31 35','marsh-herbs-mosses':'3 4 14 10 17 18 23 27 36 40 41','litter':'43','leech':'50','herbivorous-mites':'55',
'micro-predators':'54 352 358 360 365 433','web-building-spiders':'57 58 64 66 67 140 142 144 145 150 151','sheet-weaver-spiders':'75 76 81 82 83 86 87 89 90 94 96',
'hunting-spiders':'70 71 103 104 105 109 111 112 117 118 122 123 124 125 126 131 133 136 154','litter-detritivores':'174 176 181 182 184 185 186 190 192 193 276 277',
'ground-beetles':'203 204 206','plant-chewing-insects':'218 221 229 410 411 413','rove-litter-beetles':'222 234 247 252 254 256 259 267 269','predatory-biting-flies':'284 294 299 300 338',
'nectar-litter-flies':'282 283 285 286 287 288 306 307 309 312 314 315 316 319 322 324 328 330 331 332 334 341 344 346','sap-sucking-insects':'357 362 367 368 369 370 371 372 375 377 380 381 386 449 450 451 453',
'flower-visiting-wasps':'391 402 404','dragonflies-caddisflies':'414 415 417 419 422 424 426 429 430 432 455','grasshoppers-crickets':'436 442 447','grass-snake':'459','hobby':'461','reed-bunting':'463','herbivorous-mammals':'464 465','red-fox':'466'}
M={c:g for g,s in G.items() for c in s.split()};print('unmapped',C-set(M),'not in CC1',set(M)-C)
P=collections.Counter((M[a],M[b]) for a,b in L);X={k:v for k,v in P.items() if k[0]!=k[1]}
E={(e['prey'],e['predator']) for e in W['edges']}
print('pooled',len(X),'web',len(E),'missing',set(X)-E,'extra',E-set(X),'| cross raw',sum(X.values()),'within non-self',{k[0]:v-sum(a==b and M[a]==k[0] for a,b in L) for k,v in P.items() if k[0]==k[1]})
t={n['id']:1. for n in W['nodes']}
for _ in range(400):
    for n in t:
        q=[t[a] for a,b in E if b==n]
        if q: t[n]=1+sum(q)/len(q)
print('TL gaps',{n['id']:(n['trophicLevel'],round(t[n['id']],2)) for n in W['nodes'] if abs(n['trophicLevel']-t[n['id']])>.006})
eat=collections.Counter(b for a,b in E);by=collections.Counter(a for a,b in E);print({n:(eat[n],by[n]) for n in t})
print('sciomyzidae prey',[(a) for a,b in L if b in('322','324','328')][:15]); print('436/447 animal prey',[sum(int(a)>43 for a,b in L if b==c) for c in('436','447')])
print('inversions',sum(t[a]>t[b]+1e-9 for a,b in E))
