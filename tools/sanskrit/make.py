#!/usr/bin/env python3
"""Makes src/sanskrit.js, the Sanskrit grammar course. Our own lessons and sentences; the word forms are derived from Panini's rules with vidyut,
with hand corrections in tables.py where the engine is wrong.   pip install vidyut ; python3 tools/sanskrit/make.py"""
import json,sys; from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import drills2; from base import COURSE
ORDER='gsound gsandhi gnoun gcase gpron guse gverb gtense groot gsuffix gsmall gcompound gsentence gnumber gpanini gread'.split()
def out():
    o=[]
    for k in ORDER:
        c=[c for c in COURSE if c['k']==k][0]; d={x:c[x] for x in('k','title','name','desc') if x in c}
        if 'table' in c: d['table']=c['table']
        d['levels']=[{**{x:l[x] for x in('code','group','name','note','text','mix') if x in l},**({'sets':[[a,b,['|'.join(r) for r in t]] for a,b,t in l['sets']]} if 'sets' in l else {'items':l['items']})} for l in c['levels']]
        o.append(d)
    return '/* Sanskrit grammar course, made by tools/sanskrit/make.py. Exercises: [question, answer, wrong answers, English]. Tables: [word, meaning, rows]. */\nconst SANSKRIT_COURSE='+json.dumps(o,ensure_ascii=False,separators=(',',':'))+';\n'
if __name__=='__main__': Path(__file__).resolve().parents[2].joinpath('src/sanskrit.js').write_text(out(),encoding='utf-8')
