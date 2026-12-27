import asyncio, base64, json, re
from playwright.async_api import async_playwright
from common import *
async def m():
    async with async_playwright() as p:
        b=await launch(p); pg=await b.new_page(viewport={'width':1300,'height':900})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script("try{localStorage.setItem('worksheet-guide-seen','1')}catch(e){}")
        await pg.route(lambda u:u.startswith('https://'),lambda r:r.abort())
        await pg.goto(URL); await pg.wait_for_timeout(700)
        r=await pg.evaluate("""(()=>({missing:POSS_THINGS.filter(w=>!WORDS.some(x=>x.word===w)),sizes:TYPES.poss.levels.map(l=>l.code+':'+l.parts.map(p=>p.length).join('/')),
          s:[...new Set(POSS_LEVELS.flatMap(l=>l.pool).map(it=>JSON.stringify([it.ps,it.face,it.n,possSentence(it)])))],
          simple:buildSheets({...state,type:'poss',level:'H4',mode:'mixed',count:5,seed:1,opts:{...LAYOUT_DEFAULTS.poss,simple:true}}).flatMap(x=>x.items).filter(i=>!SIMPLE_WORDS.has(i.word)).map(i=>i.word),
          split:buildSheets({...state,type:'poss',level:'H4',mode:'focused',count:3,seed:1,opts:{...LAYOUT_DEFAULTS.poss,rows:9}}).map(x=>['his','her','their'].map(w=>x.items.filter(i=>i.ps===w).length).join('/'))}))()""")
        S=[json.loads(x) for x in r.pop('s')]; print(r)
        own={'his':'👦👨👴','her':'👧👩👵','their':'👫👭👬👪'}; bad=[]
        for ps,face,n,t in S:
            m_=re.fullmatch(r"(This is (?:my )?[A-Z]?[A-Za-z ]+\.|They are (?:a )?[a-z]+\.) (It’s|These are) (his|her|their) ([a-z ]+)\.",t)
            if not m_ or face not in own[ps] or (n>1)!=(m_[2]=='These are') or m_[3]!=ps or (ps=='their')!=t.startswith('They'): bad.append(t)
        print('PASS' if not bad and not r['missing'] and not r['simple'] else 'FAIL','sentences',len(S),'bad',bad); print('plurals:',' '.join(sorted({t.split()[-1] for ps,f,n,t in S if n>1})))
        await pg.click('#currentBtn'); await pg.wait_for_timeout(500); await pg.click(".tile:has-text('His or her')"); await pg.wait_for_timeout(400)
        await pg.evaluate("document.querySelectorAll('aside details').forEach(d=>d.open=true)"); await pg.click("text=Write the word")
        print(await pg.evaluate("[state.type,state.level,state.opts.format,activeEntry().name]"));
        code=await pg.evaluate("sheets[0].code"); await pg.evaluate("openMark()"); await pg.fill('#codeInput',code); await pg.press('#codeInput','Enter'); await pg.wait_for_timeout(300)
        print('marking:',await pg.evaluate("[...document.querySelectorAll('.mrow .mq')].slice(0,2).map(e=>e.innerText)"),'errors',errs); await b.close()
asyncio.run(m())
