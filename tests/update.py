import asyncio, subprocess, time, shutil, re, os
from playwright.async_api import async_playwright
from common import *
SITE=ROOT; ROOT='/tmp/ws_update_test'; shutil.rmtree(ROOT,ignore_errors=True); shutil.copytree(SITE,ROOT,ignore=shutil.ignore_patterns('.git','.idea'))
def new_version(tag,late=()):   # what a new push looks like; "late" files have not arrived yet
    def sub(f,pat,new):
        if f in late: return
        p=ROOT+'/'+f; s=open(p).read(); s,n=re.subn(pat,new,s,count=1); assert n==1,f; open(p,'w').write(s)
    sub('index.html',r"__build='[^']+'",f"__build='{tag}'"); sub('version.json',r'"build":"[^"]+"',f'"build":"{tag}"')
    if 'sw.js' not in late: sub('sw.js',r"worksheet-maker-[0-9a-f]+'",f"worksheet-maker-{abs(hash(tag))%10**12:012d}'"); sub('sw.js',r"BUILD='[^']+'",f"BUILD='{tag}'")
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
        MSG="$('updateMsg').textContent"; done=lambda: wait_for(pg,"!/Checking/.test("+MSG+")&&"+MSG+".length>0")
        await pg.click('#updateCheck'); await done(); m=await pg.inner_text('#updateMsg')
        check('check with nothing new: says latest, next to the button',m.startswith('You have the latest version.') and abs((await pg.locator('#updateMsg').bounding_box())['y']-(await pg.locator('#updateCheck').bounding_box())['y'])<60,m)
        # ---- a push where the page arrives after sw.js and version.json
        new_version('2099-01-01.v2',late=('index.html',)); await pg.click('#updateCheck'); await done(); await pg.wait_for_timeout(1500)
        check('page not there yet: says so, offers nothing',"on its way" in await pg.inner_text('#updateMsg') and not await pg.is_visible('#updateBar'),await pg.inner_text('#updateMsg'))
        check('the old page is not saved as the new version',await pg.evaluate("caches.keys().then(k=>k.length)")==1)
        new_version('2099-01-01.v2',late=('sw.js','version.json')); await pg.click('#updateCheck'); await done()
        check('check once the page is there: update bar appears',await pg.is_visible('#updateBar') and await pg.inner_text('#updateCheck')=='Reload now',await pg.inner_text('#updateMsg'))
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
        check('offline: app opens and explains it cannot check',await pg.evaluate("window.__build")=='2099-02-02.v3' and 'offline' in await pg.inner_text('#updateMsg'),await pg.inner_text('#updateMsg'))
        check('no page errors',not errs,errs)
        print('ALL PASSED' if ok else 'SOME FAILED'); await b.close()
asyncio.run(main())
