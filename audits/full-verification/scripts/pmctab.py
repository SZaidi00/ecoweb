"""Print the tables of a PMC article XML, one row per line. usage: FILE.xml [table-number]"""
import sys,xml.etree.ElementTree as E
r=E.parse(sys.argv[1]).getroot();w=int(sys.argv[2]) if len(sys.argv)>2 else None
for n,t in enumerate(r.iter('table-wrap'),1):
    lab=''.join(t.find('label').itertext()) if t.find('label') is not None else '?';cap=t.find('caption')
    print('###',n,lab,' '.join(''.join(cap.itertext()).split())[:300] if cap is not None else '')
    if w is None or w==n:
        for tr in t.iter('tr'): print(' ¦ '.join(' '.join(''.join(c.itertext()).split())+(f"<{c.get('colspan')}>" if c.get('colspan','1')!='1' else '') for c in tr))
        f=t.find('table-wrap-foot'); print('FOOT',' '.join(''.join(f.itertext()).split())[:800] if f is not None else '')
