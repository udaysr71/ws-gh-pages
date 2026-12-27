import asyncio, json, sys
from playwright.async_api import async_playwright
from common import *
JSPDF=''
import os
results=[]
def check(name, ok, detail=''):
    results.append(ok); print(('PASS ' if ok else 'FAIL ')+name+(f'  [{detail}]' if detail else ''))

async def route(r):
    if 'jspdf' in r.request.url: await r.fulfill(body=JSPDF, content_type='application/javascript')
    else: await r.abort()

async def newpage(ctx):
    pg=await ctx.new_page(); errs=[]; await pg.add_init_script("try{localStorage.setItem('worksheet-guide-seen','1')}catch(e){}")
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.route(lambda u:u.startswith('https://'),route)
    await pg.goto(URL); await pg.wait_for_timeout(400)
    return pg, errs

async def main():
    async with async_playwright() as p:
        b=await launch(p)
        ctx=await b.new_context(viewport={'width':1300,'height':1000},accept_downloads=True)
        pg,errs=await newpage(ctx)

        # 1. add a child from the sidebar
        await pg.click('#childBox summary'); await pg.click('#addChild')
        await pg.fill('#childName','Asha'); await pg.press('#childName','Enter'); await pg.wait_for_timeout(150)
        check('Child added and selected', await pg.input_value('#child')=='Asha')

        # 2. make a 3-sheet pack and download it
        await uiset(pg,'type','stacked'); await uiset(pg,'level','A4'); await uiset(pg,'mode','focused')
        await pg.fill('#count','3'); await pg.dispatch_event('#count','change'); await pg.wait_for_timeout(100)
        printed=await pg.evaluate("sheets.map(s=>({code:s.code,items:s.items.map(i=>[i.id,i.ans])}))")
        codes=[x['code'] for x in printed]
        check('Each sheet has a 7-character code', all(len(c)==7 for c in codes) and len(set(codes))==3, codes)
        async with pg.expect_download() as dl: await pg.click('#pdfBtn')
        await dl.value
        saved=await pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('worksheet-sheets')||'{}'))")
        check('Download saves all 3 sheets for marking', set(codes)<=set(saved), saved)

        # 3. new visit: close the page, open again
        await pg.close(); pg,errs=await newpage(ctx)
        await pg.click('#markBtn2'); await pg.wait_for_timeout(150)
        recent=await pg.evaluate("[...document.querySelectorAll('#recentList .recent b')].map(b=>b.textContent.replace('-',''))")
        check('After reopening, recently printed list shows the pack', set(codes)<=set(recent), recent)

        # 4. type the code messily (lowercase, spaces) for sheet 2
        messy=' '+codes[1][:3].lower()+' '+codes[1][3:].lower()+' '
        await pg.fill('#codeInput',messy); await pg.press('#codeInput','Enter'); await pg.wait_for_timeout(150)
        shown=await pg.is_visible('#mkSheet')
        rows=await pg.evaluate("[...document.querySelectorAll('#mkList .mrow')].map(li=>[li.querySelector('.mq b').textContent,li.querySelector('.mq .muted').textContent])")
        expect=[str(a) for _,a in printed[1]['items']]
        check('Messy code finds the sheet', shown)
        check('Marking list matches the printed sheet, in order, with answers', len(rows)==len(expect) and all(r[1]=='Answer: '+a for r,a in zip(rows,expect)), f'{len(rows)} rows')
        check('Child defaults to the one the sheet was printed for', await pg.input_value('#mkChild')=='Asha')

        # 5. mark: all right, then two wrong
        await pg.click('#mkAllRight'); await pg.click('.mb.w[data-i="0"]'); await pg.click('.mb.w[data-i="3"]')
        counts=await pg.inner_text('#mkCounts')
        check('Counts update as you mark', counts==f'{len(rows)-2} right, 2 wrong', counts)
        await pg.click('#mkSave'); await pg.wait_for_timeout(200)
        done=await pg.inner_text('#doneTitle'); text=await pg.inner_text('#doneText')
        check('Save confirms for the child', done=='Saved for Asha', done)
        check('Confirmation names what to practise', 'To practise' in text, text[:120])
        rec=await pg.evaluate("JSON.parse(localStorage.getItem('worksheet-records')).children.Asha")
        check('One result stored for that sheet', len(rec['results'])==1 and rec['results'][0]['code']==codes[1])
        w_ids={printed[1]['items'][0][0],printed[1]['items'][3][0]}
        facts=await pg.evaluate("getFacts(records.Asha)")
        check('Wrong problems are recorded as wrong', all(facts[i]['w']>=1 and facts[i]['streak']==0 for i in w_ids), {i:facts[i] for i in w_ids})

        # 6. mark the same sheet again: previous marks shown, saving replaces (no double counting)
        await pg.click('#doneAnother'); await pg.fill('#codeInput',codes[1]); await pg.press('#codeInput','Enter'); await pg.wait_for_timeout(150)
        pre=await pg.evaluate("mk.marks")
        check('Re-opening shows the saved marks', pre[0]=='w' and pre[3]=='w' and pre[1]=='r', pre[:5])
        check('Warns that saving again replaces', await pg.is_visible('#mkReplace'))
        await pg.click('.mb.r[data-i="0"]'); await pg.click('#mkSave'); await pg.wait_for_timeout(200)
        rec=await pg.evaluate("JSON.parse(localStorage.getItem('worksheet-records')).children.Asha")
        facts=await pg.evaluate("getFacts(records.Asha)")
        first=printed[1]['items'][0][0]
        check('Re-marking replaces the result (still 1 result)', len(rec['results'])==1)
        # item 0 may appear more than once on the sheet; it is now right everywhere -> c>=1, w==0
        check('Facts recalculated from the new marks (no double count)', facts[first]['w']==0 and facts[first]['c']==1, facts[first])

        # 7. mark sheet 1 too, then check streaks across two sheets
        await pg.click('#doneAnother'); await pg.fill('#codeInput',codes[0]); await pg.press('#codeInput','Enter'); await pg.wait_for_timeout(150)
        await pg.click('#mkAllRight'); await pg.click('#mkSave'); await pg.wait_for_timeout(200)
        facts=await pg.evaluate("getFacts(records.Asha)")
        both=set(i for i,_ in printed[0]['items'])&set(i for i,_ in printed[1]['items'])-w_ids
        check('Facts right on both sheets become known', all(facts[i]['streak']>=2 for i in both), f'{len(both)} facts')

        # 8. bad codes give clear messages
        await pg.click('#doneAnother'); await pg.fill('#codeInput','hello'); await pg.press('#codeInput','Enter'); await pg.wait_for_timeout(100)
        e1=await pg.inner_text('#codeErr')
        await pg.fill('#codeInput','ABC-DEFG'); await pg.press('#codeInput','Enter'); await pg.wait_for_timeout(100)
        e2=await pg.inner_text('#codeErr')
        await pg.fill('#codeInput',''); await pg.press('#codeInput','Enter'); await pg.wait_for_timeout(100)
        e3=await pg.inner_text('#codeErr')
        check('Malformed code explains the format', "isn't a sheet code" in e1, e1)
        check('Unknown code explains where sheets are saved', "isn't saved in this browser" in e2, e2)
        check('Empty code asks for it', 'Type the sheet code' in e3, e3)
        await pg.click('#mkClose')

        # 9. Child's record mode uses the results; the on-screen sheet can be marked directly
        await uiset(pg,'child','Asha'); await uiset(pg,'mode','ir'); await pg.wait_for_timeout(100)
        ir_first=await pg.evaluate("sheets[0].items[0].id")
        check("Child's record sheet starts with a problem the child got wrong or hasn't learned", ir_first not in both, ir_first)
        await pg.click('#markBtn2'); await pg.click('#markScreenBtn'); await pg.wait_for_timeout(150)
        sc=await pg.evaluate("mk.entry.code"); onscreen=await pg.evaluate("sheets[0].code")
        check('"Mark the sheet on screen" opens that exact sheet', sc==onscreen)
        await pg.click('#mkClose')

        # 10. the sheet code is drawn on the page (bottom right) and on the answer key
        drawn=await pg.evaluate("""(()=>{const out=[];const orig=CanvasRenderingContext2D.prototype.fillText;
          CanvasRenderingContext2D.prototype.fillText=function(t,...a){out.push(String(t));return orig.call(this,t,...a)};
          drawPreview(); pageIdx=1; drawPreview(); pageIdx=0; drawPreview();
          CanvasRenderingContext2D.prototype.fillText=orig; return out;})()""")
        code0=await pg.evaluate("showCode(sheets[0].code)")
        check('Code printed on the worksheet and its answer key', drawn.count(code0)>=2, code0)

        # 11. backup and restore into a fresh browser
        await pg.evaluate("document.querySelector('#childBox').open=true")
        async with pg.expect_download() as dl: await pg.click('#exportRec')
        d=await dl.value; await d.save_as('/tmp/ws_backup.json'); bk=json.load(open('/tmp/ws_backup.json'))
        check('Backup includes children and saved sheets', 'Asha' in bk['children'] and set(codes)<=set(bk['sheets']))
        ctx2=await b.new_context(accept_downloads=True); pg2,errs2=await newpage(ctx2)
        await pg2.click('#childBox summary'); await pg2.set_input_files('#importRec','/tmp/ws_backup.json'); await pg2.wait_for_timeout(200)
        st=await pg2.inner_text('#status')
        await pg2.click('#markBtn2'); await pg2.fill('#codeInput',codes[2]); await pg2.press('#codeInput','Enter'); await pg2.wait_for_timeout(150)
        check('After restore on another device, a printed sheet can be marked', await pg2.is_visible('#mkSheet'), st)
        f2=await pg2.evaluate("getFacts(records.Asha)"); f1=await pg.evaluate("getFacts(records.Asha)")
        check('Restored progress equals the original', f1==f2)

        # 12. a browser that blocks storage: page still works and says so
        ctx3=await b.new_context(); await ctx3.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
        pg3,errs3=await newpage(ctx3)
        note=await pg3.inner_text('#storeNote') if await pg3.is_visible('#storeNote') else await pg3.evaluate("document.getElementById('storeNote').textContent")
        check('Blocked storage: page loads and explains', 'not letting the page save' in note, note)
        check('No page errors anywhere', not errs and not errs2 and not errs3, errs+errs2+errs3)
        await b.close()
    print(f"\n{sum(results)}/{len(results)} passed")
asyncio.run(main())
