"""Re-test two blocked ledger rows. usage: foodweb_final.csv MOESM3.xlsx MOESM4.xlsx (needs openpyxl)"""
import csv,sys,collections,openpyxl
R=list(csv.DictReader(open(sys.argv[1],encoding='latin-1')))
for s in sorted({r['site'] for r in R}):
    q=[r for r in R if r['site']==s];f={r['cons_fam'] for r in q};l={r['lev2'] for r in q};E={(r['cons_fam'],r['lev2']) for r in q}
    print(s,'families',len(f),'foods',len(l),'nodes',len(f|l),'shark/ray families',len({r['cons_fam'] for r in q if r['cons_class']=='Elasmobranchii'}),'links to unnamed fish %.1f%%'%(100*sum(b=='Actinopterygii' for a,b in E)/len(E)))
w=openpyxl.load_workbook(sys.argv[2],read_only=True)
t=openpyxl.load_workbook(sys.argv[3],read_only=True)['Table 1'];ty={r[2]:r[1] for r in list(t.iter_rows(values_only=True))[2:] if r[2] is not None}
print('basal ids',sorted(k for k,v in ty.items() if v==0))
for s in w:
    E=[r[:2] for r in list(s.iter_rows(values_only=True))[1:] if r[0] is not None]
    bc=sum(ty.get(a)==0 for a,b in E);cc=sum(ty.get(a)==1 and ty.get(b)==1 for a,b in E)
    print(s.title,'links',len(E),'basal listed as Consumer',bc,'consumer-consumer',cc,'ids without type',sorted({x for e in E for x in e if x not in ty}))
