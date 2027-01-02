"""Uses every control on the built site with real clicks, and looks for ones that do nothing, break, or log an error."""
import asyncio, re, sys
from playwright.async_api import async_playwright
from common import *
ok=True; SITE=BASE+'index.html'
def check(n,c,d=''):
    global ok; ok&=bool(c); print(('PASS ' if c else 'FAIL ')+n+(f' | {d}' if d!='' else ''))
SEE="(()=>{const c=$('preview').toDataURL();let h=0;for(let i=0;i<c.length;i+=7)h=(h*31+c.charCodeAt(i))|0;return h+':'+pages.length})()"
async def main():
    async with async_playwright() as p:
        b=await launch(p); errs=[]
        async def page(**k):
            c=await b.new_context(**{'viewport':{'width':1300,'height':900},'accept_downloads':True,**k.pop('ctx',{})}); 
            if k.get('init') is not None: await c.add_init_script(k['init'])
            else: await c.add_init_script(NO_GUIDE)
            q=await c.new_page(); q.on('pageerror',lambda e:errs.append(str(e))); q.on('console',lambda m:m.type=='error' and errs.append(m.text)); await q.goto(SITE); await q.wait_for_timeout(700); return q
        pg=await page(); see=lambda: pg.evaluate(SEE)
        # 1. every tile, level and mode, by clicking
        n=0; dead=[]; empty=[]; seen={}
        for tid in await pg.evaluate("ENTRIES.map(e=>e.id)"):
            await pg.click('#currentBtn'); await pg.click(f'.tile[data-id="{tid}"]'); 
            if await pg.evaluate("activeEntry().id")!=tid: dead.append(tid+' tile')
            await pg.click("#modeSeg input[value=focused]")
            for lv in await pg.evaluate("TYPES[state.type].levels.map(l=>l.code)"):
                await pg.click(f"#levels input[value='{lv}']")
                for m in ('mixed','weekly','ir','focused'):
                    if await pg.is_disabled(f'#modeSeg input[value={m}]'): continue
                    await pg.click(f'#modeSeg input[value={m}]'); n+=1
                    r=await pg.evaluate("[state.type,state.level,state.mode,sheets.length,Math.min(...sheets.map(s=>s.items.length))]")
                    if r[1]!=lv or r[2]!=m or r[4]<1 or (m=='weekly' and r[3]!=5): empty.append(r)
        check(f'every tile opens its worksheet; {n} level and mode choices all make sheets',not dead and not empty,(dead+empty)[:5])
        # 2. every layout option changes the page
        n=0; dead=[]
        for tid in await pg.evaluate("ENTRIES.map(e=>e.id)"):
            await pg.click('#currentBtn'); await pg.click(f'.tile[data-id="{tid}"]')
            fmts=await pg.evaluate("[...document.querySelectorAll('#layoutOpts input[type=radio][data-k=format],#layoutOpts input[type=radio][data-k=style]')].map(e=>[e.dataset.k,e.value])") or [None]
            lvs=await pg.evaluate("(()=>{const l=TYPES[state.type].levels.map(x=>x.code);return [state.level,l[0],l[l.length-1]]})()")
            for f in fmts:
                if f: await pg.click(f"#layoutOpts input[data-k={f[0]}][value='{f[1]}']")
                keys=await pg.evaluate("[...document.querySelectorAll('#layoutOpts input')].filter(e=>e.type!=='text').map(e=>[e.type,e.dataset.k,e.value])")
                for ty,k,v in keys:
                    if f and k==f[0]: continue
                    n+=1; hit=False
                    for lv in dict.fromkeys(lvs):   # an option may matter only at some levels (pictures in words, for example)
                        await pg.click(f"#levels input[value='{lv}']")
                        if f and await pg.locator(f"#layoutOpts input[data-k={f[0]}][value='{f[1]}']").count(): await pg.click(f"#layoutOpts input[data-k={f[0]}][value='{f[1]}']")
                        if ty=='radio':
                            others=await pg.evaluate("k=>[...document.querySelectorAll(`#layoutOpts input[data-k='${k}']`)].map(e=>e.value)",k); o=[x for x in others if x!=v][0]
                            await pg.click(f"#layoutOpts input[data-k='{k}'][value='{o}']"); a=await see(); await pg.click(f"#layoutOpts input[data-k='{k}'][value='{v}']"); hit=a!=await see()
                        elif ty=='checkbox':
                            q=f"#layoutOpts input[data-k='{k}']"
                            if not await pg.locator(q).count(): continue
                            a=await see(); await pg.click(q); hit=a!=await see(); await pg.click(q)
                        else:
                            a=await see(); up=pg.locator(f"#layoutOpts button[data-k='{k}'][data-d='1']"); dn=pg.locator(f"#layoutOpts button[data-k='{k}'][data-d='-1']"); await dn.click(); hit=a!=await see(); await up.click(); hit=hit and await pg.evaluate("k=>state.opts[k]",k)>0
                        if hit: break
                    if not hit: dead.append([tid,f and f[1],k,v if ty=='radio' else ''])
        check(f'{n} layout options each change the sheet',not dead,dead[:12])
        # 3. titles, name lines, paper, keys
        await uiset(pg,'type','stacked'); await uiset(pg,'level','A4'); await pg.evaluate("document.querySelectorAll('aside details').forEach(d=>d.open=true);addChild('Asha').then(()=>{$('child').value='Asha';refresh()})"); await pg.wait_for_timeout(200); dead=[]
        for i in ('showStudent','showDate','fillName','showName','showStars','showFooter','showCode','showLink'):
            a=await see(); await pg.click('#'+i); b1=await see(); await pg.click('#'+i); 
            if a==b1 or a!=await see(): dead.append(i)
        for i,v in (('title','My sums'),('instr','Do your best.')):
            a=await see(); await pg.fill('#'+i,v); b1=await see(); await pg.fill('#'+i,''); 
            if a==b1 or a!=await see(): dead.append(i)
        for i,vs in (('paper',['Letter','A4']),('keys',['end','none','after'])):
            for v in vs:
                a=await see(); await pg.select_option('#'+i,v); 
                if a==await see() and v!='end': dead.append(i+v)
        a=await see(); await pg.click('#newBtn'); dead+=[] if a!=await see() else ['newBtn']; await pg.fill('#seed','7'); await pg.press('#seed','Tab'); a=await see(); await pg.fill('#seed','8'); await pg.press('#seed','Tab'); dead+=[] if a!=await see() else ['seed']
        await pg.click('[data-step="1"]'); await pg.click('[data-step="1"]'); r=await pg.evaluate("[state.count,pages.length]"); dead+=[] if r==[3,6] else ['count']
        await pg.click('[data-step="-1"]'); await pg.fill('#count','99'); await pg.press('#count','Tab'); dead+=[] if await pg.evaluate("[state.count,sheets.length].join()")=='30,30' else ['count max']; await pg.fill('#count','2'); await pg.press('#count','Tab')
        for _ in range(3): await pg.click('#next')
        dead+=[] if await pg.is_disabled('#next') and 'page 4 of 4' in await pg.inner_text('#pageLabel') else ['next']; await pg.click('#prev'); dead+=[] if 'page 3 of 4' in await pg.inner_text('#pageLabel') else ['prev']
        check('title, name lines, paper, keys, count, sheet number, page buttons',not dead,dead)
        # 4. PDF
        async with pg.expect_download() as d: await pg.click('#pdfBtn')
        f=await (await d.value).path(); t=open(f,'rb').read(); check('PDF: right pages and size',t[:5]==b'%PDF-' and len(re.findall(rb'/Type\s*/Page\b(?!s)',t))==4 and b'595.2' in t,len(t)); check('PDF buttons work again afterwards',not await pg.is_disabled('#pdfBtn'))
        # 5. every dialog: opens, closes by button, Escape and outside, and gives the focus back
        dead=[]
        for opn,dlg,cls in (('#currentBtn','#gallery','#galleryClose'),('#markBtn2','#markDlg','#mkClose'),('#guideBtn','#guide','#guideClose'),('#addChild','#kidDlg','#kidClose')):
            for how in ('button','escape','outside'):
                await pg.click(opn); await pg.wait_for_timeout(150)
                if not await pg.evaluate("d=>document.querySelector(d).open",dlg): dead.append([dlg,'did not open'])
                if how=='button': await pg.click(cls)
                elif how=='escape': await pg.keyboard.press('Escape')
                else: await pg.mouse.click(4,890)
                await pg.wait_for_timeout(100)
                if await pg.evaluate("d=>document.querySelector(d).open",dlg): dead.append([dlg,how,'still open']); await pg.keyboard.press('Escape')
                elif how=='escape' and '#'+await pg.evaluate("document.activeElement.id")!=opn: dead.append([dlg,'focus lost'])
        check('windows open, and close by button, Escape and a click outside',not dead,dead)
        await pg.click('#markBtn2'); await pg.click('#markScreenBtn'); await pg.wait_for_timeout(150); await pg.click('.mb.r[data-i="0"]'); await pg.click('.mb.w[data-i="2"]'); await pg.keyboard.press('Escape'); await pg.click('#markBtn2'); await pg.click('#markScreenBtn'); await pg.wait_for_timeout(150)
        r=await pg.evaluate("[mk.marks[0],mk.marks[1],mk.marks[2]].join()"); await pg.click('#mkSave'); await pg.wait_for_timeout(150); check('unfinished marks are kept when the window closes, and can still be saved',r=='r,,w' and await pg.is_visible('#mkDone'),r); await pg.click('#doneClose')
        # 6. guide
        await pg.click('#guideBtn'); t=[]
        for i in range(await pg.evaluate("GUIDE.length")):
            t.append(await pg.inner_text('#gdCap h3')); 
            if await pg.is_visible('#gdNext'): await pg.click('#gdNext')
        await pg.click('#gdPrev'); await pg.click('#gdTab0'); await pg.keyboard.press('ArrowRight'); a=await pg.inner_text('#gdCap h3'); await pg.click('#gdTab7'); await pg.click('#gdDone'); check('guide: 8 steps, Next, Back, tabs, arrow keys, Done',len(set(t))==8 and a==t[1] and not await pg.is_visible('#guide'),t)
        # 7. links and no dead buttons
        r=await pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>[a.href,a.target,a.rel])"); check('links go to the GitHub issues page',all('github.com/udaysr71/ws-gh-pages' in x[0] and 'noopener' in x[2] for x in r),len(r))
        r=await pg.evaluate("(()=>{const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);return {dup:ids.filter((x,i)=>ids.indexOf(x)!==i),lab:[...document.querySelectorAll('label[for]')].filter(l=>!document.getElementById(l.htmlFor)).map(l=>l.htmlFor),aria:[...document.querySelectorAll('[aria-labelledby],[aria-controls]')].flatMap(e=>((e.getAttribute('aria-labelledby')||'')+' '+(e.getAttribute('aria-controls')||'')).trim().split(' ')).filter(i=>i&&!document.getElementById(i)),name:[...document.querySelectorAll('button,select,input:not([type=file])')].filter(e=>!e.closest('[aria-hidden=true]')&&!(e.textContent.trim()||e.getAttribute('aria-label')||e.getAttribute('aria-labelledby')||(e.labels&&e.labels.length))).map(e=>e.id||e.outerHTML.slice(0,60))}})()")
        check('every control has a name, no broken references',not any(r.values()),r)
        # 8. keyboard only
        await pg.reload(); await pg.wait_for_timeout(600); await pg.focus("#levels input:checked"); a=await see(); await pg.keyboard.press('ArrowDown'); c1=a!=await see() and await pg.evaluate("document.activeElement.name")=='level'; await pg.focus('#modeSeg input:checked'); await pg.keyboard.press('ArrowRight'); check('keyboard: arrows move through levels and modes and keep their place',c1 and await pg.evaluate("document.activeElement.name")=='mode' and await pg.evaluate("document.activeElement.checked"))
        await pg.focus("#layoutOpts input[type=radio]:checked"); await pg.keyboard.press('ArrowDown'); check('keyboard: arrows keep their place in layout options',await pg.evaluate("document.activeElement.type")=='radio',await pg.evaluate("document.activeElement.tagName"))
        await pg.focus("#layoutOpts input[type=checkbox]") if await pg.locator("#layoutOpts input[type=checkbox]").count() else await pg.evaluate("__ui.set('type','vowel')")
        await pg.focus("#layoutOpts input[type=checkbox]"); await pg.keyboard.press('Space'); check('keyboard: Space on a tick box keeps its place',await pg.evaluate("document.activeElement.type")=='checkbox',await pg.evaluate("document.activeElement.tagName"))
        # 9. first visit, offline, blocked storage, iPhone
        q=await page(init=''); check('first visit shows the guide once',await q.is_visible('#guide')); await q.click('#guideClose'); await q.reload(); await q.wait_for_timeout(900); check('second visit does not',not await q.is_visible('#guide'))
        await q.context.set_offline(True); await q.reload(); await q.wait_for_timeout(900)
        async with q.expect_download() as d: await q.click('#pdfBtn')
        check('offline: opens and makes a PDF',(await d.value).suggested_filename.endswith('.pdf')); errs[:]=[e for e in errs if 'ERR_INTERNET_DISCONNECTED' not in e and 'fetch' not in e.lower()]
        q=await page(init=NO_GUIDE+";Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})"); 
        if await q.is_visible('#guide'): await q.click('#guideClose')
        async with q.expect_download() as d: await q.click('#pdfBtn')
        await d.value; check('storage blocked: sheets and PDFs still work',True)
        q=await page(ctx=dict(user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1',viewport={'width':375,'height':667},is_mobile=True,has_touch=True)); await q.tap('#installBtn'); check('iPhone: Install app explains the steps',await q.is_visible('#installDlg')); await q.tap('#installClose'); check('iPhone SE: nothing wider than the screen',await q.evaluate("document.documentElement.scrollWidth")<=375)
        q=await page(ctx=dict(viewport={'width':320,'height':568},is_mobile=True,has_touch=True)); check('smallest phones (320): nothing wider than the screen',await q.evaluate("document.documentElement.scrollWidth")<=320,await q.evaluate("document.documentElement.scrollWidth"))
        q=await page(ctx=dict(viewport={'width':820,'height':1180},is_mobile=True,has_touch=True)); check('tablet: nothing wider than the screen',await q.evaluate("document.documentElement.scrollWidth")<=820)
        check('no errors anywhere',not errs,errs[:6]); print('ALL PASSED' if ok else 'SOME FAILED'); await b.close()
    raise SystemExit(0 if ok else 1)
asyncio.run(main())
