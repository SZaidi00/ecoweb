import sys;from emf_text import texts
def matrix(d):
    D={};names={}
    for i in(2,3):
        o,_=texts(f'{d}/word/media/image{i}.emf')
        cols=[(x[3][2],int(x[2])) for x in o if x[1]<100 and x[2].isdigit()]   # right edges
        rows=[(x[1],int(x[2])) for x in o if x[1]>100 and x[0]<150 and x[2].isdigit()]
        for x in o:
            if x[1]>100 and x[0]>=150 and x[0]<260:
                y=min(rows,key=lambda r:abs(r[0]-x[1]));names[y[1]]=x[2] if abs(y[0]-x[1])<20 else names.get(y[1])
            if x[1]>100 and x[0]>600:
                try: v=float(x[2])
                except ValueError: print('?',x[2]);continue
                c=min(cols,key=lambda c:abs(c[0]-x[3][2]+0));r=min(rows,key=lambda r:abs(r[0]-x[1]))
                if abs(r[0]-x[1])>20: print('row?',x);continue
                D.setdefault(c[1],{})[r[1]]=v
    return D,names
if __name__=='__main__':
    D,n=matrix(sys.argv[1]);print(n);print(sum(len(d) for d in D.values()),'entries');print({c:round(sum(d.values()),3) for c,d in sorted(D.items())})
    if len(sys.argv)>2:
        import re,html;sys.path.insert(0,__file__.rsplit('/',1)[0]);from matrix_lib import compare
        x=open(sys.argv[2],encoding='utf8').read();T=[[html.unescape(re.sub('<[^>]+>','',c)).strip() for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S)] for r in re.findall(r'<tr[^>]*>(.*?)</tr>',x,re.S)]
        if len(sys.argv)>3: [print(r) for r in T[:60]];sys.exit()
        q={};tl={}
        for r in T:
            if r and r[0].isdigit() and int(r[0])<46:
                f=[float(re.sub(r'[^\d.]','',v) or 0) for v in r[2:]];q[int(r[0])]=(f[3]*f[5]);tl[int(r[0])]=f[0]
        g='phytoplankton seaweeds small-zooplankton large-zooplankton shrimps squid-octopus crabs-lobsters corals-worms-shellfish corals-worms-shellfish corals-worms-shellfish shore-fish shore-fish shore-fish small-open-water-fish tunas-billfish tunas-billfish lanternfish bathypelagic-fish demersal-fish demersal-fish demersal-fish deep-bottom-fish deep-bottom-fish deep-bottom-fish other-caught-bottom-fish other-caught-bottom-fish other-caught-bottom-fish sharks-rays other-caught-bottom-fish other-caught-bottom-fish alfonsinos alfonsinos blackspot-seabream deep-bottom-fish other-caught-bottom-fish sharks-rays sharks-rays sharks-rays tunas-billfish sea-turtles seabirds dolphins baleen-whales toothed-whales detritus'.split()
        compare('azores-open-ocean-ewe',D,{i+1:v for i,v in enumerate(g)},q=q,tol=.02)
        t={i:1. for i in range(1,46)}
        for _ in range(3000):
            for c,d in D.items(): t[c]=1+sum(v*t[p] for p,v in d.items())/sum(d.values())
        print('unpooled TL from Supp. Table 1 vs printed Table 1, gaps >0.02:',{c:(round(t[c],2),tl[c]) for c in D if abs(t[c]-tl[c])>.02})
