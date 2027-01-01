"""setst.py SECTION ITEM VERDICT NOTE  -- record a result in ../status.json"""
import json,sys,os
f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','status.json')
S=json.load(open(f));s,i,v,n=sys.argv[1:5]
assert i in S.setdefault(s,{}) or '--new' in sys.argv, i
S[s][i]=[v,n];json.dump(S,open(f,'w'),indent=1)
