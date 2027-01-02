"""Sanskrit worksheets: derives every noun, number and verb form again from Panini's rules with vidyut, and compares.
Needs: pip install vidyut"""
import asyncio
from common import *
from playwright.async_api import async_playwright
from vidyut.prakriya import *
from vidyut.lipi import transliterate as tr, Scheme as S
V=Vyakarana(); N=(Vacana.Eka,Vacana.Dvi,Vacana.Bahu); G={'m':Linga.Pum,'f':Linga.Stri,'n':Linga.Napumsaka}
slp=lambda x:tr(x,S.Devanagari,S.Slp1); dev=lambda ps:[tr(p.text,S.Slp1,S.Devanagari) for p in ps]
def noun(stem,g): p=Pratipadika.nyap(stem) if g=='f' else Pratipadika.basic(stem); return [dev(V.derive(Pada.Subanta(pratipadika=p,linga=G[g],vibhakti=Vibhakti.Prathama,vacana=n))) for n in N]
def stem(w):   # from the form for one, back to the stem
    s=slp(w); return {'धनुः':'Danus'}.get(w) or (s[:-1] if s[-1] in 'Hm' else s)
ROOT={'खादति':'KAdf~','पिबति':'pA\\','पश्यति':'df\\Si~r','क्रीडति':'krIqf~','पठति':'paWa~'}
NUM=[('eka',0),('dvi',1),('tri',2),('catur',2),('paYcan',2),('zaz',2),('saptan',2),('azwan',2),('navan',2),('daSan',2)]
async def main():
    async with async_playwright() as p:
        b=await launch(p); pg=await b.new_page(); await pg.add_init_script(NO_GUIDE); await pg.goto(URL); await pg.wait_for_timeout(600)
        d=await pg.evaluate("({words:[...SA_FIRST_V,...SA_FIRST_C],verbs:SA_VERBS,nums:SA_COUNT,eg:KINDS.savacana.levels.map(l=>l.eg)})"); await b.close()
    bad=[]; n=0
    for w,_,_,_,g,two,many in d['words']:
        f=noun(stem(w),g); n+=3
        if w=='धनुः': f=[['धनुः'],['धनुषी'],['धनूंषि']]   # the engine keeps स here; the textbooks have ष
        if not(w in f[0] and two in f[1] and many in f[2]): bad.append((w,two,many,f))
    for eg,g in zip(d['eg'],'mnf'):
        f=noun(stem(eg[0]),g); n+=3
        if not all(x in y for x,y in zip(eg,f)): bad.append((eg,f))
    for w,x in {**d['verbs'],'पठति':['पठति','पठतः','पठन्ति']}.items():
        for form,num in zip(x,N):
            n+=1; f=dev(V.derive(Pada.Tinanta(dhatu=Dhatu.mula(ROOT[w],Gana.Bhvadi),prayoga=Prayoga.Kartari,lakara=Lakara.Lat,purusha=Purusha.Prathama,vacana=num)))
            if form not in f: bad.append((form,f))
    for w,(s,i) in zip(d['nums'],NUM):
        n+=1; f=noun(s,'n')[i]
        if w not in f and not(w=='षट्' and 'षड्' in f): bad.append((w,f))
    import sys,subprocess; from pathlib import Path
    R=Path(__file__).resolve().parent.parent; sys.path.insert(0,str(R/'tools/sanskrit')); import make
    if make.out()!=(R/'src/sanskrit.js').read_text(encoding='utf-8'): bad.append('sanskrit.js is not what tools/sanskrit/make.py makes')
    T={(l['code'],s[0],s[1]):s[2] for c in make.COURSE for l in c['levels'] if 'sets' in l for s in l['sets']}; flat={x for t in T.values() for r in t for v in r for x in v.split(' / ')}; n+=sum(len(t)*3 for t in T.values())
    for w in 'वारीणि वधूः धनुषा धनूंषि हविषा चक्षुषि इमानि भवान् भवन्तौ विद्वान् विदुषः विद्वद्भिः कर्तारम् पितरम् आसीत् कुर्वन्ति'.split():
        if w not in flat: bad.append('missing '+w)
    for w in 'इदानि वारिणि_ धनुसा धनूंसि विद्वसा भवत्वम्'.split():
        if w in flat: bad.append('engine error is back: '+w)
    for t in T.values():
        for r in t:
            if any(not v for v in r): bad.append(('empty',t))
    print('PASS' if not bad else 'FAIL',n,'Sanskrit forms',bad); raise SystemExit(bool(bad))
asyncio.run(main())
