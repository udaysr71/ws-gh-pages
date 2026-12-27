"""Text contrast in every window, control borders, and printed pages. Also run on a device in dark mode: the page stays light."""
import asyncio, re, sys
from playwright.async_api import async_playwright
from common import *
ok=True; SHOTS=sys.argv[1] if len(sys.argv)>1 else ''
def check(n,c,d=''):
    global ok; ok&=bool(c); print(('PASS ' if c else 'FAIL ')+n+(f' | {d}' if d!='' else ''))
SCAN="""(root)=>{const cv=document.createElement('canvas');cv.width=cv.height=1;const cx=cv.getContext('2d',{willReadFrequently:true});
 const px=(cols)=>{cx.fillStyle='#fff';cx.fillRect(0,0,1,1);cols.forEach(c=>{cx.fillStyle=c;cx.fillRect(0,0,1,1)});return [...cx.getImageData(0,0,1,1).data].slice(0,3)};
 const L=p=>{const v=p.map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});return .2126*v[0]+.7152*v[1]+.0722*v[2]};
 const back=e=>{const s=[];for(;e;e=e.parentElement)s.unshift(getComputedStyle(e).backgroundColor);return s};
 const ratio=(a,b)=>{const [x,y]=[L(a),L(b)].sort((m,n)=>n-m);return (x+.05)/(y+.05)};const bad=[];let n=0;
 for(const e of document.querySelector(root).querySelectorAll('*')){const st=getComputedStyle(e);if(!e.getClientRects().length||st.visibility==='hidden'||e.closest('.scene:not(.on),[aria-hidden=true],:disabled,label:has(:disabled)'))continue;
  const own=[...e.childNodes].some(x=>x.nodeType===3&&x.textContent.trim()), form=e.matches('select,input[type=text],input[type=number]');
  if(own||form){n++;const b=px(back(e)),f=px([...back(e),st.color]),q=ratio(f,b);if(q<4.5)bad.push('text '+q.toFixed(2)+' '+(e.id||e.className||e.tagName)+' "'+(e.textContent||'').trim().slice(0,20)+'"');}
  if(e.matches('.btn:not(.primary),select,input[type=text],.stepper,.seg')){const q=ratio(px([...back(e.parentElement),st.borderTopColor]),px(back(e.parentElement)));if(q<3)bad.push('border '+q.toFixed(2)+' '+(e.id||e.className));}}
 return {n,bad:[...new Set(bad)]}}"""
async def main():
    async with async_playwright() as p:
        b=await launch(p); errs=[]
        for t in ('light','dark'):
            c=await b.new_context(viewport={'width':1300,'height':900},color_scheme=t); await c.add_init_script(NO_GUIDE); pg=await c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); await pg.goto(URL); await pg.wait_for_timeout(600)
            check(t+' device: the page is light',await pg.evaluate("getComputedStyle(document.querySelector('aside')).backgroundColor")=='rgb(255, 255, 255)')
            async def scan(name,root,shot=True):
                r=await pg.evaluate(SCAN,root); check(f'{t}: {name} is readable',r['n']>0 and not r['bad'],r['bad'][:8] or f"{r['n']} texts")
                if SHOTS and shot: await pg.screenshot(path=f'{SHOTS}/{t}-{name}.png')
            await pg.evaluate("addChild('Asha').then(()=>{$('child').value='Asha';__ui.set('type','numberline');__ui.set('level','A2')})"); await pg.wait_for_timeout(200)
            await pg.evaluate("rememberSheets(sheets)"); await pg.evaluate("openMark(sheets[0].code)"); await pg.wait_for_timeout(200)
            await pg.click('#mkAllRight'); await pg.click('.mb.w[data-i="1"]'); await scan('marking','#markDlg'); await pg.click('#mkSave'); await pg.wait_for_timeout(200); await scan('saved','#markDlg',False)
            await pg.evaluate("$('doneAnother').click()"); await pg.fill('#codeInput','zz'); await pg.press('#codeInput','Enter'); await scan('code-error','#markDlg',False); await pg.click('#mkClose')
            await pg.evaluate("$('packStart').click();$('packBox').open=true"); await pg.fill('#favName','Monday'); await pg.evaluate("$('favForm').requestSubmit();document.querySelectorAll('aside details').forEach(d=>d.open=true)"); await pg.wait_for_timeout(200)
            await pg.evaluate("document.querySelector('aside').scrollTop=0"); await scan('main','.app'); await pg.evaluate("$('childBox').scrollIntoView()"); await scan('progress','aside')
            await pg.click('#currentBtn'); await pg.wait_for_timeout(500); await scan('gallery','#gallery'); await pg.click('#galleryClose')
            await pg.click('#guideBtn'); await pg.wait_for_timeout(300)
            for i in range(await pg.evaluate("GUIDE.length")):
                await pg.evaluate(f"gdShow({i})"); await pg.wait_for_timeout(700); await scan(f'guide-{i+1}','#guide',i in(2,6))
            await pg.click('#guideClose'); await pg.click('#addChild'); await scan('add-child','#kidDlg',False); await pg.click('#kidClose')
            check(t+': the sheet stays white',await pg.evaluate("[...$('preview').getContext('2d').getImageData(3,3,1,1).data].join()")=='255,255,255,255')
            m=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,color_scheme=t); await m.add_init_script(NO_GUIDE); q=await m.new_page(); await q.goto(URL); await q.wait_for_timeout(500)
            check(t+': phone top bar is one row',await q.evaluate("document.querySelector('.topbar').offsetHeight")<80 and await q.evaluate("document.documentElement.scrollWidth")<=390)
            if SHOTS: await q.screenshot(path=f'{SHOTS}/{t}-phone.png')
        for paper in ('A4','Letter'):   # printed pages: one per sheet and key, no blank page at the end
            c=await b.new_context(color_scheme='dark'); await c.add_init_script(NO_GUIDE); pg=await c.new_page(); await pg.goto(BASE+'index.html'); await pg.wait_for_timeout(600)
            await pg.evaluate("window.print=()=>{window.P=1}"); await uiset(pg,'paper',paper); await uiset(pg,'count',2); await pg.click('#printBtn'); await pg.wait_for_function("window.P===1")
            pdf=await pg.pdf(prefer_css_page_size=True,print_background=True); n=len(re.findall(rb'/Type\s*/Page\b(?!s)',pdf)); check(f'{paper}: 2 sheets with keys print on exactly 4 pages',n==4,n)
        check('no page errors',not errs,errs); print('ALL PASSED' if ok else 'SOME FAILED'); await b.close()
    raise SystemExit(0 if ok else 1)
asyncio.run(main())
