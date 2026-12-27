import asyncio
from playwright.async_api import async_playwright
from common import *
ok=True
def check(n,c,d=''):
    global ok; ok&=bool(c); print('PASS' if c else 'FAIL',n,'|',d)
async def m():
    async with async_playwright() as p:
        b=await launch(p); ctx=await b.new_context(viewport={'width':1300,'height':900}); 
        async def op():
            pg=await ctx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); await pg.goto(URL); await pg.wait_for_timeout(700)
            await pg.evaluate("__ui.set('type','poss');document.querySelectorAll('aside details').forEach(d=>d.open=true)"); return pg
        errs=[]; await ctx.add_init_script("try{localStorage.setItem('worksheet-guide-seen','1')}catch(e){}"); await ctx.route(lambda u:u.startswith('https://'),lambda r:r.abort())
        pg=await op(); intros="sheets.flatMap(s=>s.items).filter(i=>i.slot).map(i=>i.slot+':'+i.intro)"
        c0=await pg.evaluate("sheets[0].code"); check('boxes show current names',await pg.input_value('#o_boys')=='Ravi, Dev, Arun, Rohan' and not await pg.is_visible('#namesReset'))
        await pg.fill('#o_boys','kabir,  <b>zed</b>;Neel2,,kabir'); await pg.keyboard.press('Tab')
        check('tidied and Tab moves on',await pg.input_value('#o_boys')=='Kabir, Bzedb, Neel' and await pg.evaluate("document.activeElement.id")=='o_girls',await pg.input_value('#o_boys'))
        await pg.fill('#o_boys','Kabir, Venkateshwaran, Neel'); await pg.fill('#o_girls','आशा, Zoë, D’Arcy'); await pg.fill('#o_men','Mr Venkateshwaran'); await pg.fill('#o_women','Dr Bose'); await pg.keyboard.press('Tab')
        await pg.evaluate("__ui.set('count',5)"); r=await pg.evaluate(intros)
        okset={'boys':{'Kabir','Venkateshwaran','Neel'},'girls':{'आशा','Zoë','D’Arcy'},'women':{'Dr Bose'}}
        check('only typed names, right group',all(x.split(':')[1][8:-1] in okset.get(x.split(':')[0],{'Mr Venkateshwara','Mr Venkateshwaran'}) for x in r),sorted(set(r)))
        check('new code',await pg.evaluate("sheets[0].code")!=c0); code=await pg.evaluate("sheets[0].code"); before=await pg.evaluate(intros)
        await pg.evaluate("rememberSheets(sheets)"); await pg.locator('#l_names').scroll_into_view_if_needed(); await pg.evaluate("document.querySelector('#namesReset').scrollIntoView({block:'end'})"); await pg.wait_for_timeout(200)
        await pg.close(); pg=await op(); await pg.evaluate("__ui.set('count',5)")
        check('kept after reopening, same sheet and code',await pg.evaluate(intros)==before and await pg.evaluate("sheets[0].code")==code)
        check('marking shows names',await pg.evaluate(f"findSheet('{code}').then(e=>/Kabir|Neel|Zoë|आशा|Arcy|Venkat|Bose/.test(JSON.stringify(e.items)))"))
        await pg.click('#namesReset'); check('reset',await pg.input_value('#o_boys')=='Ravi, Dev, Arun, Rohan' and await pg.evaluate("sheets[0].code")==c0 and not await pg.is_visible('#namesReset'))
        await pg.fill('#o_girls','  '); await pg.keyboard.press('Tab'); check('empty box goes back to originals',await pg.input_value('#o_girls')=='Priya, Asha, Diya, Meena')
        d=await pg.evaluate("sheets.map(s=>{const c={};s.items.filter(i=>i.slot==='boys'||i.slot==='girls').forEach(i=>c[i.intro]=(c[i.intro]||0)+1);return Math.max(...Object.values(c));})"); check('names spread within a sheet',max(d)<=2,d)
        check('no errors',not errs,errs); print('ALL PASSED' if ok else 'SOME FAILED'); await b.close()
asyncio.run(m())
