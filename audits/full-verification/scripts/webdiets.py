"""Print each eater and its foods. usage: WEB"""
import sys,collections;sys.path.insert(0,__file__.rsplit('/',1)[0])
from matrix_lib import web
d=collections.defaultdict(list)
for e in web(sys.argv[1])['edges']: d[e['predator']].append(e['prey']+(f":{e['weight']}" if 'weight' in e else ''))
for k,v in d.items(): print(k,'<-',', '.join(v))
