"""Minimal xlsx reader (stdlib). usage: xl.py FILE [sheet] [rows]; sheets(path) -> {name: rows}"""
import zipfile,re,html,sys
import xml.etree.ElementTree as T
N='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}';R='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
def sheets(p):
    z=zipfile.ZipFile(p);ss=[]
    if 'xl/sharedStrings.xml' in z.namelist(): ss=[''.join(t.text or '' for t in s.iter(N+'t')) for s in T.fromstring(z.read('xl/sharedStrings.xml'))]
    rel={r.get('Id'):r.get('Target') for r in T.fromstring(z.read('xl/_rels/workbook.xml.rels'))};O={}
    for s in T.fromstring(z.read('xl/workbook.xml')).iter(N+'sheet'):
        rows=[]
        for r in T.fromstring(z.read('xl/'+rel[s.get(R)].replace('/xl/',''))).iter(N+'row'):
            d={}
            for c in r.iter(N+'c'):
                i=0
                for ch in re.match('[A-Z]+',c.get('r'))[0]: i=i*26+ord(ch)-64
                v=c.find(N+'v');x=v.text if v is not None else ''.join(t.text or '' for t in c.iter(N+'t'))
                d[i-1]=ss[int(x)] if c.get('t')=='s' and x else x
            rows.append([d.get(i,'') for i in range(max(d,default=-1)+1)])
        O[s.get('name')]=rows
    return O
if __name__=='__main__':
    for n,r in sheets(sys.argv[1]).items():
        print('##',n,len(r))
        if len(sys.argv)<3 or sys.argv[2]==n:
            for x in r[:int(sys.argv[3]) if len(sys.argv)>3 else 3]: print(x[:70])
