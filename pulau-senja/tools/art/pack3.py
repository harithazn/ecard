# packs only the two sheets of the other rooms again (a second instead of half a minute): same code as pack.py, everything else of map.json stays
import re;s=open('pack.py').read();i=s.index("for p in sorted(glob.glob('b3/*_pv.png'))");j=s.index("for p in sorted(glob.glob('o3/x_*.json'))");k=s.index("GR=[")
s=s[:i]+s[j:];s=s.replace("M={};A=[]","J=json.load(open(OUT+'map.json'));M={k:v for k,v in J['m'].items() if k[0]!='x'};A=[]").replace("    ks=[k for k in L if ok(k)]\n","    ks=[k for k in L if ok(k)]\n    if not ks: A.append(name)\n").replace("json.dump({'a':A,'m':M,'lamp':LAMP,'smoke':SMOKE}","json.dump({'a':A,'m':M,'lamp':J['lamp'],'smoke':J['smoke']}")
exec(s)
