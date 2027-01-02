"""The worksheets in src/sheets.js: works out every answer again in Python and checks sentences, word lists and that each level makes sheets."""
import asyncio, re, collections
from playwright.async_api import async_playwright
from common import *
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TENS={'twenty':20,'thirty':30,'forty':40,'fifty':50,'sixty':60,'seventy':70,'eighty':80,'ninety':90}
def num(w):
    if w in ONES: return ONES.index(w)
    if w=='one hundred': return 100
    a,_,b=w.partition('-'); return TENS[a]+(ONES.index(b) if b else 0)
DAYS='Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(); MON='January February March April May June July August September October November December'.split()
calc=lambda e: eval(e.replace('−','-').replace('×','*').replace('÷','/'),{'__builtins__':{}})
def ok(k,i,q,a):
    if k=='count': return str(i['n'])==a
    if k=='compare':
        if i['t'] in('more','big'): return a==str(max(i['x'],i['y'])) and i['x']!=i['y']
        if i['t']=='sign': return calc(f"{i['x']}{'==' if a=='=' else a}{i['y']}")
        return a==', '.join(map(str,sorted(i['set']))) and len(set(i['set']))==3
    if k=='ordinal': return i['row'][i['n']-1]==a and len(set(i['row']))==len(i['row'])
    if k=='sequence':
        d=i['v'][1]-i['v'][0]; return all(y-x==d for x,y in zip(i['v'],i['v'][1:])) and min(i['v'])>=0 and max(i['v'])<=100 and not {0,1}&set(i['gaps']) and len(i['gaps'])==3
    if k=='numwords': return num(q)==int(a) if not q.isdigit() else num(a)==int(q)
    if k=='bonds': return (i['w'] if i['h']=='w' else i['x'] if i['h']=='x' else i['w']-i['x'])==int(a) and 0<=i['x']<=i['w']
    if k=='missing':
        e=' '.join(i['t']); tf=a in('true','false')
        l,r=(e if tf else e.replace('☐',a)).split('='); return (calc(l)==calc(r))==(a!='false') and (tf or int(a)>=0)
    if k=='groups': return {'table':lambda:i['g']*i['n']==int(a),'group':lambda:i['g']*i['n']==int(a),'share':lambda:a==f"{i['n']} each"}[i['t']]()
    if k=='story':
        n=list(map(int,re.findall(r'\d+',q))); l,r=i['sum'].split('='); t=i['id'].split(':')[1]
        w={'add':sum(n),'take':n[0]-n[1],'more':n[0]-n[1],'times':n[0]*n[1],'share':n[1]/n[0] if n[0] else 0}[t]
        good=re.fullmatch(r"([A-Z0-9][^.?]*\. )*[A-Z0-9][^.?]*[.?]( [A-Z][^.?]*\?)?",q) is not None and q.endswith('?')
        he=re.search(r'\b(he|He)\b',q); she=re.search(r'\b(she|She)\b',q); who=q.split()[0]
        return len(n)==2 and min(n)>=2 and w==int(a) and calc(l)==float(r) and good and not (he and who in('Priya','Asha','Diya','Meena')) and not (she and who in('Ravi','Dev','Arun','Rohan'))
    if k=='shapes': return i['t']!='side' or a.startswith({'triangle':'3','square':'4','rectangle':'4','pentagon':'5','hexagon':'6'}[i['s']])
    if k=='pattern': u=i['u']; return len(set(u))>1 and q.split()+a.split()==[ (x if isinstance(x,str) else x[0]) for x in (i['set'][u[j%len(u)]] for j in range(8))]
    if k=='clock':
        h,m=i['h'],i['m']; return a=={0:f'{h} o’clock',30:f'half past {h}',15:f'quarter past {h}',45:f'quarter to {h%12+1}'}.get(m,f'{h}:{m:02d}')
    if k=='measure':
        if i['t']=='three': return a==', '.join(str(sorted(i['set']).index(n)+1) for n in i['set'])
        if i['t']=='cube': return a==f"{i['n']} cubes"
        big=i['w'] in('longer','more water'); want=(i['x']>i['y'])==big; return i['x']!=i['y'] and a==(('the top one' if want else 'the bottom one') if i['t']=='two' else ('the left glass' if want else 'the right glass'))
    if k=='graph':
        v=dict(zip([x[1] for x in i['set']],i['v'])); w=re.findall('|'.join(v),q)
        if 'most' in q: return v[a]==max(v.values())
        if 'fewest' in q: return v[a]==min(v.values())
        return int(a)==(v[w[0]]-v[w[1]] if 'more' in q else sum(v[x] for x in w)) and int(a)>0 and len(set(v.values()))==4
    if k=='money': return '₹'+str(sum(i['set']))==a and sum(i['set'])<=50
    if k=='firstletter': w=i['w']; return a==(w[-1] if i['t']=='last' else w[0]) and (i['t']!='pick' or (i['ch'].count(a)==1 and len(set(i['ch']))==3))
    if k=='letters': return all(ord(y)-ord(x)==1 for x,y in zip(i['v'],i['v'][1:])) and 0 not in i['gaps'] if i['t']=='abc' else q.lower()==a and q!=a
    if k=='rhyme':
        S=[set(x.split()) for x in ['cat hat bat rat','fox box','bee tree key','moon spoon','goat boat coat','rain train','cake snake','nose rose','star car','sun run','duck truck','clock sock lock rock','pie tie fly','bell shell','king ring','mouse house','bear pear chair','map cap clap','bed bread']]
        g=next(x for x in S if i['w'] in x); return a in g and a!=i['w'] and len([c for c in i['ch'] if c in g])==1 and len(set(i['ch']))==3
    if k=='soundbox': return ''.join(i['v'])==i['w'] and all(x in 'sh ch ck ll ng th oo oa ee ai ea'.split() or len(x)==1 for x in i['v']) and 'x' not in i['w']
    if k=='sentence':
        if i['t']=='mix': return sorted(i['ch'])==sorted(a.split()) and ' '.join(i['ch'])!=a and re.fullmatch(r'[A-Z].*\.',a)
        if i['t']=='end': return (a=='?')==bool(re.match(r'(Where|Can|What|How|Do|Who|Is|When)\b',i['w'])) and i['w'][0].isupper()
        return a[0].isupper() and a.endswith('.') and a[:-1].lower()==i['w'] and not re.search(r'\bi\b|\b(asha|ravi|priya)\b',a)
    if k=='article': return a==('an' if i['w'][0] in 'aeiou' and not i['w'].startswith('uni') else 'a')
    if k=='plurals':
        w=i['w']; irr=dict(foot='feet',tooth='teeth',mouse='mice',leaf='leaves',wolf='wolves',sheep='sheep',fish='fish',man='men',woman='women',child='children')
        return a==(irr.get(w) or (w[:-1]+'ies' if re.search('[^aeiou]y$',w) else w+'es' if re.search('(s|x|ch|sh)$',w) else w+'s'))
    if k=='where': return a==i['p'] and i['ch'].count(a)==1 and len(set(i['ch']))==3 and not (a=='behind' and 'on' in i['ch']) and not (a=='in front of' and 'in' in i['ch'])
    if k=='calendar':
        m=re.fullmatch(r'The (day|month) (after|before) (\w+) is ___\.',q); L=DAYS if m[1]=='day' else MON; return a==L[(L.index(m[3])+(1 if m[2]=='after' else -1))%len(L)]
    if k=='oddone': return len(set(i['ch']))==4
    if k in('hipick','himatch','hiwrite','tepick','tematch','tewrite','sapick','samatch','sawrite'): return a==(q[:2] if q[:2] in('अं','అం') else q[0]) and (k[2:]!='pick' or (len(set(i['ch']))==len(i['ch'])>=3 and i['ch'].count(a)==1))
    if k=='tevarna': V='అ ఆ ఇ ఈ ఉ ఊ ఋ ౠ ఎ ఏ ఐ ఒ ఓ ఔ అం అః క ఖ గ ఘ ఙ చ ఛ జ ఝ ఞ ట ఠ డ ఢ ణ త థ ద ధ న ప ఫ బ భ మ య ర ల వ శ ష స హ ళ క్ష ఱ'.split(); return q.count('☐')==1 and ' '.join(q.replace('☐',a).split()) in ' '.join(V)
    if k=='savarna': V='अ आ इ ई उ ऊ ऋ ॠ ऌ ए ऐ ओ औ अं अः क ख ग घ ङ च छ ज झ ञ ट ठ ड ढ ण त थ द ध न प फ ब भ म य र ल व श ष स ह'.split(); return q.count('☐')==1 and ' '.join(q.replace('☐',a).split()) in ' '.join(V)
    if k=='savacana': return a==i['ch'][i['n']-1] and len(set(i['ch']))==3
    if k=='saetat': return a=={'ः':'एषः','ा':'एषा','्':'एतत्'}[i['w'][-1]]
    if k=='sakriya': return a==i['ch'][i['n']-1] and i['w'][-2:]=={1:i['w'][-2]+'ः',2:i['w'][-2]+'ौ',3:'ाः'}[i['n']]
    if k=='hivarna': V='अ आ इ ई उ ऊ ऋ ए ऐ ओ औ अं अः क ख ग घ ङ च छ ज झ ञ ट ठ ड ढ ण त थ द ध न प फ ब भ म य र ल व श ष स ह क्ष त्र ज्ञ श्र'.split(); return q.count('☐')==1 and ' '.join(q.replace('☐',a).split()) in ' '.join(V)
    if k in('gnoun','gpron','gverb','gtense'): return bool(a) and '|' not in a
    if k[0]=='g' and 'ch' in i and 'g' in i: return i['ch'].count(a)==1 and len(set(i['ch']))==len(i['ch'])>1
    if k=='colour': return re.fullmatch(r'This is (the sun|the flag of India|a plate of laddus|a (damru|dhol), a \w+ drum|a [^aeiou ]\w*|an [aeiou]\w*|[A-Z]\w+ the \w+)\.',q) is not None
    if k=='colournum': return calc(q)==i['v']==int(a.split()[0]) and i['colour'] in a and '0' not in re.findall(r'\d+',q)
    if k in('gunintalu','barakhadi'): return a==i['a'] and a.startswith(i['c'])
    return bool(q) and bool(a)
async def main():
    async with async_playwright() as p:
        b=await launch(p); pg=await b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); await pg.add_init_script(NO_GUIDE); await pg.goto(URL); await pg.wait_for_timeout(900)
        r=await pg.evaluate("""async()=>{const out=[],thin=[];for(const k in KINDS)for(const l of KINDS[k].levels){for(const mode of KINDS[k].one?['focused']:['focused','mixed','weekly'])for(const seed of [1,2,3]){const s={...state,type:k,level:l.code,mode,count:2,seed,opts:{...LAYOUT_DEFAULTS[k]}};
            for(const sh of buildSheets(s)){if(!sh.items.length)thin.push(k+l.code+mode);sh.items.forEach(it=>{const x=KINDS[k].qa(it,s.opts);out.push([k,l.code,it,x.q,x.a])});}}
          for(const it of (l.pool||[])){const x=KINDS[k].qa(it,LAYOUT_DEFAULTS[k]);out.push([k,l.code,it,x.q,x.a]);}}
          const ages=[];for(const e of ENTRIES){if(!AGES[e.id])ages.push(e.id+' has no age');for(const a in AGES[e.id]||{})if(!TYPES[e.type].levels.some(l=>l.code===AGES[e.id][a]))ages.push(e.id+' '+a+' '+AGES[e.id][a]);}for(const k in AGES)if(!ENTRIES.some(e=>e.id===k))ages.push(k+' is not a tile');
          const packs=[3,4,5,6].map(a=>{age=a;const p=agePack();age=0;return p.length+':'+new Set(p.map(x=>x.type)).size});const codes=Object.keys(TYPES).flatMap(k=>{const c=TYPES[k].levels.map(l=>l.code);return c.length===new Set(c).size?[]:[k]});
          // every number sits in a space of its own colour, and no picture is missing
          for(const id in NUM_ART){const P=PICTURES[id],paths=P.p.map(p=>new Path2D(p[0])),m={};for(const [x,y,n] of NUM_ART[id].spaces){const i=spaceAt(P,paths,x,y);if(i<0||(m[i]&&m[i]!==n))ages.push(id+' space '+x+','+y);m[i]=n;}}
          for(const [w,p] of [...HI_FIRST_V,...HI_FIRST_C,...TE_FIRST_V,...TE_FIRST_C,...SA_FIRST_V,...SA_FIRST_C,...HI_WORDS.map(x=>[x[0],x[2]]),...TE_WORDS.map(x=>[x[0],x[2]])])if(!PICTURES[p])ages.push(w+' has no picture '+p);
          const wf=[...HI_FIRST_V,...HI_FIRST_C,...SA_FIRST_V,...SA_FIRST_C,...SA_FIRST_V.map(x=>[x[5]+x[6]]),...SA_FIRST_C.map(x=>[x[5]+x[6]]),['ॠऌ']].map(x=>x[0]).join('')+HI_ROWS.flat().join('');await document.fonts.load('30px "WS Hindi"',wf);for(const ch of new Set(wf))if(!document.fonts.check('30px "WS Hindi"',ch))ages.push('font '+ch);const tf=[...TE_FIRST_V,...TE_FIRST_C].map(x=>x[0]).join('')+TE_ROWS.flat().join('');await document.fonts.load('30px "WS Telugu"',tf);for(const ch of new Set(tf))if(!document.fonts.check('30px "WS Telugu"',ch))ages.push('font '+ch);
          const same=[];for(const k in KINDS)for(const l of KINDS[k].levels){const m=new Map();for(const it of l.pool||[]){if(m.has(it.id))same.push(k+' '+it.id);m.set(it.id,1);}}
          return {out,thin,ages,packs,codes,same};}""")
        await b.close()
    n=collections.Counter(); bad=[]
    for k,l,i,q,a in r['out']:
        n[k]+=1
        try: good=ok(k,i,q,a)
        except Exception as e: good=False; q=f'{q} !{type(e).__name__} {e}'
        if not good: bad.append((k,l,q,a))
    good=not(bad or r['thin'] or r['ages'] or r['codes'] or r['same'] or errs)
    print('PASS' if not bad else 'FAIL',sum(n.values()),'answers in',len(n),'kinds'); print(sorted(set(bad))[:20])
    print('empty',r['thin'][:5],'ages',r['ages'],'packs',r['packs'],'level codes twice',r['codes'],'ids twice',r['same'][:8],'errors',errs); print('ALL PASSED' if good else 'SOME FAILED'); raise SystemExit(0 if good else 1)
asyncio.run(main())
