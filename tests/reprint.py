"""A printed sheet can be printed again exactly, even after an update changes the word lists."""
import asyncio, json
from playwright.async_api import async_playwright
from common import *
ok=True
def check(n,c,d=''):
    global ok; ok&=bool(c); print(('PASS ' if c else 'FAIL ')+n+(f' | {d}' if d!='' else ''))
# draw a sheet (and its answer key) the normal way, and from the saved copy
DRAW="""window.__draw=(s,sh)=>[false,true].map(key=>{const [W,H]=PAPER.A4,cv=document.createElement('canvas');cv.width=630;cv.height=891;
  const c=cv.getContext('2d');c.setTransform(3,0,0,3,0,0);renderPage(c,s,{sheet:sh,key},W,H);return cv.toDataURL();}).join();0"""
async def main():
    async with async_playwright() as p:
        b=await launch(p); ctx=await b.new_context(viewport={'width':1300,'height':900},accept_downloads=True); await ctx.add_init_script(NO_GUIDE)
        errs=[]
        async def page():
            pg=await ctx.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); await pg.goto(URL); await pg.wait_for_timeout(600); await pg.evaluate(DRAW); return pg
        pg=await page()
        r=await pg.evaluate("""async()=>{const out=[];let n=0,big=0;
          for(const e of ENTRIES)for(const l of TYPES[e.type].levels)for(const mode of ONE_MODE_ONLY(e.type)?['focused']:['focused','mixed','weekly']){
            const s={...state,type:e.type,level:l.code,mode,count:1,seed:7,title:'',instr:'',opts:{...LAYOUT_DEFAULTS[e.type],...(e.opts||{})}};
            const sh=buildSheets(s)[0], snap=JSON.parse(JSON.stringify(snapOf(s,sh))); n++; big=Math.max(big,JSON.stringify(snap).length);
            const j=reprintJob({code:sh.code,snap}); if(__draw(s,sh)!==__draw(j.s,j.pages[0].sheet))out.push([e.id,l.code,mode]);}
          return {n,big,out};}""")
        check(f"{r['n']} sheets of every type, level and mode redraw exactly from the saved copy",not r['out'],r['out'][:5] or f"largest {r['big']} characters")
        # print through the real button, then "update" the app and reprint by code
        await pg.evaluate("__ui.set('type','match');__ui.set('level','T3')")
        code=await pg.evaluate("sheets[0].code"); before=await pg.evaluate("__draw(state,sheets[0])")
        async with pg.expect_download() as d: await pg.click('#pdfBtn')
        await d.value; await pg.close(); pg=await page()
        await pg.evaluate("TYPES.match.levels.forEach(l=>{l.pool=l.pool.slice(0,8).reverse()});__ui.set('type','match');__ui.set('level','T3')")   # the update
        check('same sheet number now gives another sheet',await pg.evaluate("__draw(state,sheets[0])")!=before)
        await pg.evaluate("document.querySelectorAll('aside details').forEach(d=>d.open=true)"); await pg.click('#reprintLink')
        await pg.fill('#codeInput',code); await pg.press('#codeInput','Enter'); await pg.wait_for_timeout(200)
        check('reprint buttons are offered',await pg.is_visible('#mkPrint') and await pg.is_visible('#mkPdf'))
        check('the reprint is identical to the first print',await pg.evaluate("(()=>{const j=reprintJob(mk.entry);return __draw(j.s,j.pages[0].sheet)})()")==before)
        async with pg.expect_download() as d: await pg.click('#mkPdf')
        d=await d.value; check('reprint PDF downloads',code[:3] in d.suggested_filename,d.suggested_filename)
        await pg.evaluate("window.print=()=>{window.__printed=document.querySelectorAll('#printArea img').length}"); await pg.click('#mkPrint'); await pg.wait_for_function("window.__printed>0")
        check('Print sends the sheet and its answer key',await pg.evaluate("__printed")==2)
        await pg.emulate_media(media='print'); check('only the sheet prints, not the window',not await pg.is_visible('#markDlg') and not await pg.is_visible('#phoneBar') and await pg.is_visible('#printArea')); await pg.emulate_media(media='screen')
        # a sheet saved by an older version
        await pg.evaluate("delete savedSheets[mk.entry.code].snap;openSheet(savedSheets[mk.entry.code])")
        check('older sheets can be marked, and say why they cannot be reprinted',not await pg.is_visible('#mkPrint') and 'not print it again' in await pg.inner_text('#mkPrintMsg'))
        # storage: 600 sheets, then a full browser
        r=await pg.evaluate("""async()=>{const w=savedSheets, sh=sheets[0]; savedSheets={};
          for(let i=0;i<600;i++){const c='X'+String(i).padStart(6,'0');savedSheets[c]={...sheetEntry(state,sh),code:c,t:i,snap:snapOf(state,sh)};}
          const all=storeSheets(), kept=Object.values(savedSheets).filter(e=>e.snap).length, kb=localStorage.getItem(LS_SHEETS).length/1024|0;
          let fill='';for(let k=1<<22;k>64;k>>=1){try{localStorage.setItem('fill',fill+'x'.repeat(k));fill+='x'.repeat(k);}catch(e){}}
          records.T={facts:{},results:[{code:'X000001',t:1,type:'match',marks:Array.from({length:3000},(_,i)=>['w:'+i,'r'])}]};
          const saved=await persist(), left=Object.values(savedSheets).filter(e=>e.snap).length; localStorage.removeItem('fill');
          return {all,kept,kb,saved,left,n:Object.keys(savedSheets).length};}""")
        check('600 sheets fit, newest 200 can be reprinted',r['all'] and r['kept']==200,r)
        check('storage full: results are still saved, old drawings go first',r['saved'] and r['left']<200 and r['n']==600)
        # names travel with the backup; renamed words keep their results
        await pg.evaluate("lsSet(LS_NAMES,{boys:'Kabir',girls:'Zoya',men:'Mr Rao',women:'Mrs Shah'})")
        async with pg.expect_download() as d: await pg.evaluate("$('exportRec').click()")
        await (await d.value).save_as('/tmp/ws_names.json'); c2=await b.new_context(); await c2.add_init_script(NO_GUIDE); q=await c2.new_page(); await q.goto(URL); await q.wait_for_timeout(500)
        await q.set_input_files('#importRec','/tmp/ws_names.json'); await q.wait_for_timeout(400); await q.evaluate("__ui.set('type','poss')")
        check('names come back from a backup',await q.evaluate("state.opts.boys")=='Kabir' and json.load(open('/tmp/ws_names.json'))['names']['girls']=='Zoya')
        check('results for "candy" now count for "sweet"',await q.evaluate("getFacts({facts:{},results:[{t:1,marks:[['w:candy','r'],['dm:this-donut','w']]}]})['w:sweet'].c===1&&!!getFacts({results:[{t:1,marks:[['dm:this-donut','w']]}]})['dm:this-doughnut']"))
        # child's record moves on after marking
        await q.evaluate("addChild('Kit').then(()=>{$('child').value='Kit';__ui.set('type','numberline');__ui.set('level','A6');__ui.set('mode','ir')})"); await q.wait_for_timeout(200)
        known=[]
        for _ in range(5):
            await q.evaluate("openMark()"); await q.click('#markScreenBtn'); await q.wait_for_timeout(200); await q.click('#mkAllRight'); await q.click('#mkSave'); await q.wait_for_timeout(200); await q.evaluate("$('markDlg').close()")
            known.append(await q.evaluate("Object.values(getFacts(records.Kit)).filter(f=>f.streak>=2).length"))
        check("Child's record: every marked sheet counts, and each one after the first makes more facts known",await q.evaluate("records.Kit.results.length")==5 and all(y>x for x,y in zip(known,known[1:])),known)
        # phone
        c3=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True); await c3.add_init_script(NO_GUIDE); m=await c3.new_page(); await m.goto(URL); await m.wait_for_timeout(500)
        box=await m.locator('#pbPdf').bounding_box(); check('phone: Download PDF is on the first screen',box and box['y']+box['height']<=844,box)
        check('phone: nothing wider than the screen',await m.evaluate("document.documentElement.scrollWidth")<=390)
        await m.screenshot(path='/tmp/phone1.png'); await m.click('#pbJump'); await m.wait_for_timeout(1200); check('phone: See sheet shows the sheet, then offers Settings',await m.inner_text('#pbJump')=='Settings'); await m.screenshot(path='/tmp/phone2.png')
        await m.click('#pbJump'); await m.wait_for_timeout(1200); check('phone: Settings goes back',await m.evaluate("scrollY")<5 and await m.inner_text('#pbJump')=='See sheet')
        check('desktop: no phone bar',not await pg.is_visible('#phoneBar')); check('no page errors',not errs,errs)
        print('ALL PASSED' if ok else 'SOME FAILED'); await b.close()
    raise SystemExit(0 if ok else 1)
asyncio.run(main())
