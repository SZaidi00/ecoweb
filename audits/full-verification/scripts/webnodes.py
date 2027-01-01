"""Print a web's nodes. usage: WEB [desc|note]"""
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import web
w=web(sys.argv[1])
for n in w['nodes']: print(n['id'],'|',n['displayName'],'|',n.get('scientificName'),'|',n.get('trophicLevel'),'|',n.get('metrics'),('|'+n.get('description','')) if 'desc' in sys.argv else '')
if 'note' in sys.argv: print(w['meta']['licenseNote']);print(w['meta']['tagline'],w['meta'].get('provenance'),w['meta'].get('location'))
