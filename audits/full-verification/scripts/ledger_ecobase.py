"""Ledger rows that quote EcoBase models: compare claims with the EcoBase dump (mirror idocarmel1/globalpprestimation)."""
import re,json,sys;sys.path.insert(0,__file__.rsplit('/',1)[0]);import eco
M={k:(v['model'][0] if isinstance(v['model'],list) else v['model']) for k,v in json.load(open(eco.R+'../source_data/model_metadatas.json')).items()}
S=json.load(open('audits/full-verification/status.json'))['ledger'];L=open('ECOSYSTEMS.md').read().split('\n')
c=0
for k,v in S.items():
    n=int(re.match(r'L(\d+)',k)[1]);row=L[n-1]
    ids=[]
    for m in re.finditer(r'EcoBase[ -]*(?:models?|model\s*no\.?|registry)?\s*#?((?:\d{1,3}(?!\d))(?:\s*(?:/|&|,|and|–|vs)\s*#?\d{1,3}(?!\d))*)',row): ids+=re.findall(r'\d{1,3}',m[1])
    ids=[i for i in dict.fromkeys(ids)]
    if not ids: continue
    c+=1
    for i in ids:
        if i not in M: print(n,row.split('|')[1].strip(),i,'NOT IN DUMP');continue
        m=M[i];x=f"{m.get('model_name')} y{m.get('model_year')} p{m.get('model_period')} N{m.get('num_group')} A{m.get('area')}"
        try:
            N,D,A=eco.load(int(i));e=sum(len(d) for d in D.values());s=sum(p==q for p,d in D.items() for q in d);x+=f" cons{len(D)} links{e} self{s} imp{sum((a['diet_imp'] or 0)>0 for a in A.values())}"
        except Exception as ex: x+=' (no matrix)';e=s=None
        g=re.findall(r'(\d+)[- ]*(?:functional |living )?(?:groups|FGs|N Groups)',row);lk=re.findall(r'(\d+)\s*(?:links|nonzero|non-zero|cells|positive)',row)
        fl=[]
        if g and str(m.get('num_group')) not in g: fl.append(('groups',g))
        if lk and e and not {str(e),str(e-s)}&set(lk): fl.append(('links',lk))
        print(n,v[0][:4],row.split('|')[1].strip(),i,x,'FLAG' if fl else '',fl or '')
print(c,'rows')
