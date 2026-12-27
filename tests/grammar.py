import asyncio, re, json
from playwright.async_api import async_playwright
from common import *
YOO=('uni','use','ukulele','euro','ewe'); SILENT_H=('hour','honest','honour','heir')
IRREG={'man':'men','woman':'women','child':'children','foot':'feet','tooth':'teeth','mouse':'mice','goose':'geese','person':'people','snowman':'snowmen','leaf':'leaves','wolf':'wolves','scarf':'scarves','knife':'knives','shelf':'shelves','half':'halves','calf':'calves','loaf':'loaves','cactus':'cacti','sheep':'sheep','fish':'fish','deer':'deer','dice':'dice','die':'dice','ox':'oxen'}
def article_ok(art,word):
    w=word.lower()
    vowel_sound=(w[0] in 'aeio' or (w[0]=='u' and not w.startswith(YOO))) or w.startswith(SILENT_H)
    return (art=='an')==vowel_sound
def plural_of(w):
    if w in IRREG: return IRREG[w]
    if re.search(r'[^aeiou]y$',w): return w[:-1]+'ies'
    if re.search(r'(s|x|z|ch|sh)$',w): return w+'es'
    if w in ('potato','tomato','mango','hero','echo','domino','volcano'): return w+'es'
    return w+'s'
async def m():
    async with async_playwright() as p:
        b=await launch(p); pg=await b.new_page()
        await pg.add_init_script("try{localStorage.setItem('worksheet-guide-seen','1')}catch(e){}")
        await pg.route(lambda u:u.startswith('https://'),lambda r:r.abort())
        await pg.goto(URL); await pg.wait_for_timeout(600)
        d=await pg.evaluate("""(()=>{const out=[];
          for(const l of DEM_LEVELS)for(const it of l.pool){
            out.push({kind:'fill',word:it.word,dm:it.dm,s:demGap(it,l)+' '+demRest(it,l)});
            out.push({kind:'answer',word:it.word,dm:it.dm,s:demSentence(it),q:demQuestion(it)});
            out.push({kind:'gaps',word:it.word,dm:it.dm,s:cap(it.dm)+' '+demVerb(it.dm)+' '+it.phrase+'.',q:`What ${demVerb(it.dm)} ${it.dm}?`});}
          for(const [k,v] of Object.entries(PRON_POOLS))for(const it of v)out.push({kind:'pron',pr:k,s:cap(it.pr)+' '+it.rest,n:it.n});
          return {items:out,mass:[...MASS],noPlural:[...NO_PLURAL]};})()""")
        await b.close()
    mass=set(d['mass']); bad=[]; n=0
    for it in d['items']:
        s=it['s']; n+=1
        if not re.match(r'^[A-Z].*\.$',s): bad.append(('capital/full stop',s))
        subj,verb=s.split()[0].lower(),s.split()[1]
        need={'this':'is','that':'is','it':'is','he':'is','she':'is','these':'are','those':'are','they':'are'}[subj]
        if verb!=need: bad.append(('verb agreement',s))
        if it.get('q'):
            q=it['q']; qs,qv=q.split()[2].rstrip('?'),q.split()[1]
            if qv!={'this':'is','that':'is','these':'are','those':'are'}[qs]: bad.append(('question agreement',q))
            if qs!=it['dm']: bad.append(('question word',q))
        for art,w in re.findall(r'\b(a|an) ([a-z]+)',s):
            if not article_ok(art,w): bad.append(('a/an',s))
            if w in mass: bad.append(('"a" with an uncountable noun',s))
        if it.get('word'):
            w=it['word']; many=it['dm'] in ('these','those')
            if many and not re.search(r'\b'+re.escape(plural_of(w))+r'\.$',s): bad.append((f'plural of {w} (want {plural_of(w)})',s))
            if not many and re.search(r'\b(a|an|my) '+re.escape(w)+r'\.$',s) is None: bad.append(('singular form',s))
            if w in mass or w in d['noPlural']: bad.append(('word should not be on this sheet',s))
        if it['kind']=='pron' and subj=='they':
            last=re.sub(r'^(are )(my |a )?','',s.split(' ',1)[1]).rstrip('.')
            if last.endswith(('mans','fs','uses','ys')) and last not in ('buses',): bad.append(('odd plural',s))
    print(f'sentences checked: {n}'); print(f'problems: {len(bad)}')
    for k,s in sorted(set(bad))[:40]: print(f'  {k}: {s}')
asyncio.run(m())
