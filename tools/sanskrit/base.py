"""Shared helpers: pick one clear form, build levels, check words."""
from sk import *
from vidyut.kosha import Kosha
import re,csv
COURSE=[]
try: K=Kosha('/tmp/vdata/kosha')     # only for checking sentences by hand
except Exception: K=None
VO={'द्':'त्','ग्':'क्','ड्':'ट्','ब्':'प्'}
def tidy(l):
    o=[x for x in l if not(x[-2:] in VO and x[:-2]+VO[x[-2:]] in l)]
    if any(x.endswith(('तात्','ताद्')) for x in o) and len(o)>1: o=[x for x in o if not x.endswith(('तात्','ताद्'))] or o
    o=[x for x in o if not(re.search('स्सु$',x) and x[:-4]+'ःसु' in l)]
    return o
def cells(t): return [[' / '.join(tidy(c)[:2]) for c in r] for r in t]
def kind(k,title,name,desc,**o): COURSE.append(dict(k=k,title=title,name=name,desc=desc,levels=[],**o)); return COURSE[-1]
def L(code,name,note,group=None,**o): d=dict(code=code,name=name,note=note,**({'group':group} if group else {}),**o); COURSE[-1]['levels'].append(d); return d
def rows(t): 
    o=[]
    for r in t.strip().split('\n'):
        p=[x.strip() for x in r.split('|')]; p+=['']*(4-len(p)); o.append([p[0],p[1],[x.strip() for x in p[2].split(';') if x.strip()],p[3]])
    return o
def known(w):
    s=Y(w); c={s}
    if s.endswith('H'): c|={s[:-1]+'s',s[:-1]+'r'}
    if s.endswith('M'): c.add(s[:-1]+'m')
    return any(K.get(x) for x in c)
def words(t): return re.findall('[\u0900-\u0963\u0970-\u097f]+',t)
