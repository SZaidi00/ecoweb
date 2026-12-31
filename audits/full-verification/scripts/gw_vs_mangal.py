"""gw_vs_mangal.py GWDIR MANGALDIR -- compare each web's GlobalWeb matrix with its Mangal network, taxon by taxon."""
import csv,json,sys,re,difflib
G,D=sys.argv[1:3]
P={'chihuahuan-rabbit-carrion':(193,1548),'cape-ann-tidal-inlet-webs':(111,1106),'crystal-river-power-plant-web':(70,80),'elkhorn-slough-macginitie-web':(6,85),'knysna-estuary-web':(2,924),'long-island-ddt-estuary-web':(3,26),'mondego-benthic':(259,1066),'pamlico-oligohaline-web':(16,28),'sapelo-salt-marsh-web':(5,3259),'st-marks-seagrass-web':(288,97),'tapong-bay-lagoon-ecopath':(265,89),'deep-creek-desert-stream':(207,1517),'duffin-creek-seasonal-webs':(280,1581),'es-george-amphibian-pond-web':(84,1523),'gatun-lake-pre-invasion':(117,1511),'kentucky-springbrook-web':(209,1481),'lake-malawi-rocky-shore':(38,1466),'lake-ontario-offshore-web':(279,1595),'lake-texoma-cove-web':(46,1518),'linesville-creek-web':(64,1532),'nz-pine-harvest-stream-webs':(236,1569),'ovre-heimdalsvatn':(126,1522),'upper-mississippi-dam19-web':(67,1458),'vilas-temporary-pond-webs':(263,1498),'welsh-dee-tributaries-web':(213,1590),'yellowstone-thermal-spring':(203,1459),'yorkshire-streams-percival-web':(210,3258),'ithaca-dung-insect-web':(200,1507),'cape-flattery-intertidal-web':(53,1487),'cape-sandy-beach-web':(74,1521),'del-mar-kelp-bed-web':(43,94),'northern-california-current-webs':(320,2470),'pacific-upwelling-plankton-web':(42,1284),'san-diego-sand-bottom-web':(37,83),'southern-scotia-sea-web':(342,1474),'tropical-epipelagic-parin-web':(41,103),'duke-forest-rotting-log-webs':(183,1497),'oxshott-pine-insect-web':(151,1566),'nepenthes-ampullaria-web':(132,1450),'monterey-rocky-intertidal-webs':(106,1514)}
n=lambda s:re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
def gw(k):
    r=list(csv.reader(open(f'{G}/WEB{k}.csv',encoding='latin-1')));h=r[1];E={}
    for x in r[2:]:
        if not x or not x[0].strip(): continue
        for c,v in zip(h[1:],x[1:]):
            if c.strip() and v.strip() and v.strip() not in('0','0.0'):
                try: E[n(x[0]),n(c)]=float(v)
                except ValueError: E[n(x[0]),n(c)]=v
    return E
def mg(k):
    j=json.load(open(f'{D}/{k}.json'));N={x['id']:n(x['original_name']) for x in j['node']}
    return {(N[i['node_from']],N[i['node_to']]):i['value'] for i in j['interaction'] if i['node_from'] in N and i['node_to'] in N}
if __name__=='__main__':
    for w,(a,b) in P.items():
        try: A,B=gw(a),mg(b)
        except FileNotFoundError as e: print(w,'no file',e);continue
        na={x for e in A for x in e};nb={x for e in B for x in e};T={}
        left=nb-na
        for x in na:
            if x in nb: T[x]=x
        for x in na-nb:
            c=difflib.get_close_matches(x,left,1,.75)
            if c: T[x]=c[0];left.discard(c[0])
        A2={(T.get(p,p),T.get(q,q)):v for (p,q),v in A.items()}
        F=min((B,{(q,p):v for (p,q),v in B.items()}),key=lambda z:len(set(A2)^set(z)))
        d=[(k,A2[k],F[k]) for k in A2 if k in F and isinstance(A2[k],float) and F[k] is not None and abs(A2[k]-F[k])>1e-6]
        print(f'{w}: GW{a} {len(A)} links, Mangal {b} {len(B)}; only GW {len(set(A2)-set(F))} only Mangal {len(set(F)-set(A2))} value diff {len(d)}',list(set(A2)-set(F))[:6],list(set(F)-set(A2))[:6],d[:3])
