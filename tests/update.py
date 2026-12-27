import asyncio, subprocess, time, shutil, re, os
from playwright.async_api import async_playwright
from common import *
SITE=ROOT; ROOT='/tmp/ws_update_test'; shutil.rmtree(ROOT,ignore_errors=True); shutil.copytree(SITE,ROOT,ignore=shutil.ignore_patterns('.git','.idea'))
def new_version(tag):   # what a new push to GitHub looks like: a new page and a new sw.js
    p=ROOT+'/index.html'; s=open(p).read(); s=re.sub(r"__build='[^']+'",f"__build='{tag}'",s,count=1); open(p,'w').write(s)
    w=ROOT+'/sw.js'; t=open(w).read(); t=re.sub(r"worksheet-maker-[0-9a-f]+'",f"worksheet-maker-{abs(hash(tag))%10**12:012d}'",t); open(w,'w').write(t)
URL=serve(ROOT); ok=True
def check(n,c,d=''):
    global ok; ok&=bool(c); print(('PASS ' if c else 'FAIL ')+n+(f' | {d}' if d!='' else ''))
async def wait_for(pg,expr,secs=20):
    for _ in range(secs*5):
        if await pg.evaluate(expr): return True
        await pg.wait_for_timeout(200)
    return False
async def main():
    async with async_playwright() as p:
        b=await launch(p); ctx=await b.new_context(); pg=await ctx.new_page()
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script("try{localStorage.setItem('worksheet-guide-seen','1')}catch(e){}")
        await pg.goto(URL); await wait_for(pg,"window.__offlineReady===true")
        v1=await pg.evaluate("window.__build")
        check('first visit: version shown, no update bar',await pg.is_visible('#versionLine') and not await pg.is_visible('#updateBar'),await pg.inner_text('#versionText'))
        await pg.reload(); await wait_for(pg,"window.__offlineReady===true")
        check('reload: still no update bar',not await pg.is_visible('#updateBar'))
        await pg.click('#updateCheck'); await wait_for(pg,"!/Checking/.test($('status').textContent)&&$('status').textContent.length>0")
        check('check with nothing new: says latest',await pg.inner_text('#status')=='You have the latest version.',await pg.inner_text('#status'))
        # ---- a new version is pushed while the app is open
        new_version('2099-01-01.v2')
        await pg.click('#updateCheck'); await wait_for(pg,"/ready/.test($('status').textContent)||/latest/.test($('status').textContent)",30)
        check('check after a push: update bar appears',await pg.is_visible('#updateBar'),await pg.inner_text('#status'))
        check('the open page has not reloaded by itself',await pg.evaluate("window.__build")==v1)
        await pg.click('#updateReload'); await pg.wait_for_load_state(); await wait_for(pg,"window.__offlineReady===true")
        check('Reload opens the new version, bar gone',await pg.evaluate("window.__build")=='2099-01-01.v2' and not await pg.is_visible('#updateBar'),await pg.evaluate("window.__build"))
        # ---- automatic check when coming back to the app
        new_version('2099-02-02.v3')
        await pg.evaluate("document.dispatchEvent(new Event('visibilitychange'))")
        check('coming back to the app finds the update by itself',await wait_for(pg,"!$('updateBar').hidden",30))
        await pg.reload(); await wait_for(pg,"window.__offlineReady===true")
        check('after reload: new version, no false update bar',await pg.evaluate("window.__build")=='2099-02-02.v3' and not await pg.is_visible('#updateBar'))
        # ---- offline: the app opens and says it cannot check
        await ctx.set_offline(True); await pg.reload(); await pg.wait_for_timeout(1500)
        await pg.click('#updateCheck'); await pg.wait_for_timeout(300)
        check('offline: app opens and explains it cannot check',await pg.evaluate("window.__build")=='2099-02-02.v3' and 'offline' in await pg.inner_text('#status'),await pg.inner_text('#status'))
        check('no page errors',not errs,errs)
        print('ALL PASSED' if ok else 'SOME FAILED'); await b.close()
asyncio.run(main())
