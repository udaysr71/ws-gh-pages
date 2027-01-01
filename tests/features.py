"""Tracing, child in the top bar, last setup, next sheet, mixed packs, favourites, progress page."""
import asyncio, json, sys
from playwright.async_api import async_playwright
from common import *
ok=True; SHOTS=sys.argv[1] if len(sys.argv)>1 else ''
def check(n,c,d=''):
    global ok; ok&=bool(c); print(('PASS ' if c else 'FAIL ')+n+(f' | {d}' if d!='' else ''))
async def main():
    async with async_playwright() as p:
        b=await launch(p); ctx=await b.new_context(viewport={'width':1300,'height':900},accept_downloads=True); await ctx.add_init_script(NO_GUIDE); errs=[]
        async def page(c=ctx):
            q=await c.new_page(); q.on('pageerror',lambda e:errs.append(str(e))); await q.goto(URL); await q.wait_for_timeout(600); return q
        async def shot(q,n):
            if SHOTS: await q.screenshot(path=f'{SHOTS}/{n}.png')
        pg=await page()
        # child in the top bar, name on the sheet
        check('no children: only the Add button shows',not await pg.is_visible('#child') and await pg.is_visible('#addChild'))
        await pg.click('#addChild'); await pg.fill('#childName','Asha'); await pg.press('#childName','Enter'); await pg.wait_for_timeout(200)
        check('child added, selected, window closed',await pg.input_value('#child')=='Asha' and not await pg.is_visible('#kidDlg'))
        drawn="(()=>{const o=[],f=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(t,...a){o.push(String(t));return f.call(this,t,...a)};drawPreview();CanvasRenderingContext2D.prototype.fillText=f;return o;})()"
        check('name printed on the name line',"Asha" in await pg.evaluate(drawn))
        code=await pg.evaluate("sheets[0].code"); await pg.evaluate("$('fillName').click()"); check('name line can stay empty; the code does not change',"Asha" not in await pg.evaluate(drawn) and await pg.evaluate("sheets[0].code")==code); await pg.evaluate("$('fillName').click()")
        # last setup comes back
        await uiset(pg,'type','stacked'); await uiset(pg,'level','A4'); await uiset(pg,'mode','mixed'); await uiset(pg,'o_rows',3); await uiset(pg,'count',4); await uiset(pg,'paper','Letter')
        now="JSON.stringify([state.type,state.level,state.mode,state.count,state.opts.rows,state.paper,$('child').value,sheets.map(s=>s.code)])"; a=await pg.evaluate(now)
        await pg.reload(); await pg.wait_for_timeout(600); check('reopens exactly where you left off',await pg.evaluate(now)==a,a[:70])
        await pg.evaluate("localStorage.setItem('worksheet-last','{\"type\":\"constructor\",\"opts\":7}');localStorage.setItem('worksheet-favourites','[null,3,{\"setup\":{\"type\":\"zz\"}}]')"); await pg.reload(); await pg.wait_for_timeout(500)
        check('damaged saved data is ignored',await pg.evaluate("state.type==='numberline'&&sheets.length===1&&favs.length===0")); await uiset(pg,'paper','A4')
        # next sheet after marking
        await uiset(pg,'level','A6'); await uiset(pg,'mode','ir'); await pg.click('#markBtn2'); await pg.click('#markScreenBtn'); await pg.wait_for_timeout(200)
        first=await pg.evaluate("sheets[0].code"); await pg.click('#mkAllRight'); await pg.click('.mb.w[data-i="8"]'); wrong=await pg.evaluate("mk.entry.items[8].id"); await pg.click('#mkSave'); await pg.wait_for_timeout(200); await shot(pg,'done')
        await pg.click('#doneNext'); await pg.wait_for_timeout(200)
        check('Make the next sheet: new sheet, starts with what was wrong',await pg.evaluate("state.mode==='ir'&&sheets[0].items[0].id")==wrong and await pg.evaluate("sheets[0].code")!=first,wrong)
        check('"right once" shows in the progress list',await pg.evaluate("document.querySelectorAll('#statusChips .st-once').length")>0,await pg.evaluate("$('levelSummary').textContent"))
        # mixed pack
        await uiset(pg,'type','match'); await pg.click('#packAdd'); await uiset(pg,'type','trace'); await pg.click('#packAdd'); await uiset(pg,'type','poss'); await uiset(pg,'mode','weekly'); await pg.click('#packAdd')
        await pg.click('#packList [data-d="1"] >> nth=0'); await pg.click('#packShow'); await pg.wait_for_timeout(200); await shot(pg,'pack')
        r=await pg.evaluate("({n:sheets.length,types:sheets.map(s=>s.s.type).join(),labels:sheets.map(s=>s.label).join(),codes:new Set(sheets.map(s=>s.code)).size,pages:pages.length})")
        check('pack has every worksheet, own codes, no answer page for tracing',r['n']==8 and r['codes']==8 and r['pages']==15 and r['types'].startswith('match,match,trace,poss'),r)
        async with pg.expect_download() as d: await pg.click('#pdfBtn')
        d=await d.value; check('one PDF for the pack',d.suggested_filename=='worksheet-pack.pdf')
        r=await pg.evaluate("""sheets.map(sh=>{const D=(s,x)=>{const c=document.createElement('canvas');c.width=420;c.height=594;const k=c.getContext('2d');k.setTransform(2,0,0,2,0,0);renderPage(k,s,{sheet:x},210,297);return c.toDataURL()};
          const j=reprintJob(savedSheets[sh.code]);return savedSheets[sh.code].type===sh.s.type&&D(state,sh)===D(j.s,j.pages[0].sheet)})""")
        check('each sheet of the pack can be marked and reprinted exactly',all(r),len(r))
        await uiset(pg,'keys','none'); check('answer key setting works inside the pack',await pg.evaluate("packOn&&pages.length")==8); await uiset(pg,'keys','after')
        # favourites
        check('suggests a name',await pg.input_value('#favName')=='Asha, mixed pack'); await pg.fill('#favName','Monday'); await pg.press('#favName','Enter')
        await pg.click('#packBack'); check('back to one worksheet',await pg.evaluate("!packOn&&sheets.every(s=>!s.s)") and not await pg.is_visible('#packBar'))
        await uiset(pg,'type','name'); await uiset(pg,'level','Y2'); await pg.fill('#favName','<b>Name</b>'); await pg.press('#favName','Enter'); await uiset(pg,'type','chart')
        await pg.evaluate("$('packBox').scrollIntoView()"); await shot(pg,'favs')
        await pg.click('#favList .open >> nth=1'); check('favourite opens its worksheet',await pg.evaluate("[state.type,state.level].join()")=='name,Y2' and await pg.evaluate("$('favList').querySelectorAll('b b').length")==0)
        c0=await pg.evaluate("pack[0].seed"); await pg.click('#favList .open >> nth=0'); check('favourite pack opens with new problems',await pg.evaluate("packOn&&sheets.length")==8 and await pg.evaluate("pack[0].seed")!=c0)
        await pg.click('#favList .x >> nth=0'); await pg.click('#status button'); check('removing a favourite can be undone',await pg.evaluate("favs.map(f=>f.name).join()")=='Monday,<b>Name</b>')
        # ages and the balanced pack
        await pg.click('#currentBtn'); await pg.click('[data-age="4"]'); await pg.click('.tile[data-id="count"]'); check('age 4: the tile opens at its level',await pg.evaluate("[state.type,state.level].join()")=='count,K2')
        await pg.click('#currentBtn'); await pg.click('#agePack'); await pg.wait_for_timeout(200); r=await pg.evaluate("[packOn,sheets.length,sheets.every(s=>AGES[activeEntryOf(s.s).id][4])].join()") if await pg.evaluate("typeof activeEntryOf==='function'") else await pg.evaluate("[packOn,sheets.length>=6,new Set(sheets.map(s=>s.s.type)).size===sheets.length].join()"); check('balanced pack: one sheet from each subject',r=='true,true,true',r)
        await pg.click('#currentBtn'); await pg.click('[data-age="0"]'); await pg.click('#galleryClose')
        # tracing
        await uiset(pg,'type','name'); await uiset(pg,'level','Y1'); check('name sheet uses the selected child',await pg.evaluate("sheets[0].items.every(i=>i.tr==='Asha')")); await shot(pg,'name')
        check('every tracing letter, number and word is there once',await pg.evaluate("""(()=>{const A='abcdefghijklmnopqrstuvwxyz',g=c=>TRACE_LEVELS.filter(l=>c.includes(l.code)).flatMap(l=>l.pool.map(p=>p.tr)).sort().join('');
          return g(['W3','W4','W5','W6'])===A&&g(['W7'])===A&&g(['W8','W9'])===A.toUpperCase()&&TRACE_LEVELS[9].pool.length===TRACE_WORDS.length})()"""))
        te='అ ఆ ఇ ఈ ఉ ఊ ఋ ౠ ఎ ఏ ఐ ఒ ఓ ఔ అం అః క ఖ గ ఘ ఙ చ ఛ జ ఝ ఞ ట ఠ డ ఢ ణ త థ ద ధ న ప ఫ బ భ మ య ర ల వ శ ష స హ ళ క్ష ఱ'.split(); hi='अ आ इ ई उ ऊ ऋ ए ऐ ओ औ अं अः क ख ग घ ङ च छ ज झ ञ ट ठ ड ढ ण त थ द ध न प फ ब भ म य र ल व श ष स ह क्ष त्र ज्ञ श्र ड़ ढ़'.split()
        r=await pg.evaluate("[TELUGU_LEVELS,HINDI_LEVELS].map(L=>[L.slice(0,6),L.slice(6,8)].map(x=>x.flatMap(l=>l.pool.map(p=>p.tr))))"); check('Telugu (16+36) and Hindi (13+39) alphabets complete and in order, in parts and as a whole',r==[[te,te],[hi,hi]] and len(te)==52 and len(hi)==52)
        r=await pg.evaluate("(()=>{const f=(type,level,rows,count)=>buildSheets({...state,type,level,mode:'focused',seed:1,count,opts:{...LAYOUT_DEFAULTS[type],rows}}).flatMap(s=>s.items.map(i=>i.tr));return [f('telugu','TE8',9,4),f('trace','W7',6,5).slice(0,26).join('')]})()"); check('a pack goes through the alphabet in order',r[0]==te[16:] and r[1]=='abcdefghijklmnopqrstuvwxyz')
        check('every letter is in the built-in fonts',await pg.evaluate("""async()=>{const cv=document.createElement('canvas');cv.width=cv.height=60;const c=cv.getContext('2d',{willReadFrequently:true});
          const ink=(f,t)=>{c.clearRect(0,0,60,60);c.font='30px '+f;c.fillText(t,5,40);return c.getImageData(0,0,60,60).data.join()}; const bad=[];
          for(const [f,L] of [['WS Telugu',TELUGU_LEVELS],['WS Hindi',HINDI_LEVELS],['WS Print',TRACE_LEVELS.slice(2)]])for(const p of L.flatMap(l=>l.pool)){await document.fonts.load('30px "'+f+'"',p.tr);if(ink('"'+f+'",serif',p.tr)===ink('serif',p.tr)||[...p.tr].some(x=>!document.fonts.check('30px "'+f+'"',x)))bad.push(p.tr);} return bad.length===0}"""))
        # progress page
        await pg.evaluate("""()=>{const r=records.Asha;let t=Date.now()-9e8;for(const [type,level] of [['match','T1'],['vowel','V1'],['pronoun','G1'],['numberline','A1'],['chart','C1'],['stacked','A2'],['demo','D1'],['poss','H1'],['scramble','U1'],['neighbours','N1']]){
          const L=TYPES[type].levels.find(l=>l.code===level);for(let k=0;k<2;k++)r.results.push({code:'T'+type+k,t:t+=4e6,type,name:entryName(type,LAYOUT_DEFAULTS[type]),level,levelName:L.name,marks:L.pool.slice(0,12).map((p,i)=>[p.id,i%4===3?'w':'r'])});}r._facts=null;renderRecordUI();}""")
        await pg.evaluate("$('childBox').open=true;$('childBox').scrollIntoView()"); await shot(pg,'side')
        async with pg.expect_download() as d: await pg.click('#progPdf')
        check('progress page downloads',(await d.value).suggested_filename=='progress-Asha.pdf')
        r=await pg.evaluate("""()=>{let max=0,right=0,n=0;const c=document.createElement('canvas');c.width=840;c.height=1188;const x=c.getContext('2d'),f=x.fillText.bind(x);x.setTransform(4,0,0,4,0,0);x.fillText=(t,a,b)=>{n++;max=Math.max(max,b);const w=x.measureText(t).width;right=Math.max(right,x.textAlign==='right'?a:a+w);f(t,a,b)};renderPage(x,state,progressPage('Asha'),210,297);window.PP=c.toDataURL();return {max,right,n}}""")
        check('progress page fits on one page',r['max']<290 and r['right']<=197,r)
        if SHOTS:
            import base64; open(SHOTS+'/progress.png','wb').write(base64.b64decode((await pg.evaluate("PP")).split(',')[1]))
        # backup carries it all
        async with pg.expect_download() as d: await pg.evaluate("$('exportRec').click()")
        await (await d.value).save_as('/tmp/ws_all.json'); c2=await b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True); await c2.add_init_script(NO_GUIDE); m=await page(c2); await shot(m,'ph1')
        await m.set_input_files('#importRec','/tmp/ws_all.json'); await m.wait_for_timeout(400); check('backup brings favourites and the pack',await m.evaluate("favs.length===2&&pack.length>=6&&!!records.Asha"))
        # phone
        await uiset(m,'child','Asha'); await shot(m,'ph2'); await m.click('#currentBtn'); await m.wait_for_timeout(500); await shot(m,'ph3')
        r=await m.evaluate("[$('galleryBody').scrollHeight,document.documentElement.scrollWidth,new Set([...document.querySelectorAll('.tile')].map(t=>t.getBoundingClientRect().left|0)).size]"); check('phone: two tiles a row, far less scrolling, no sideways scroll',r[0]<11000 and r[1]<=390 and r[2]==2,r)
        await m.click('[data-age="4"]'); await m.wait_for_timeout(300); r=await m.evaluate("[$('galleryBody').scrollHeight,document.querySelectorAll('.tile').length,document.documentElement.scrollWidth]"); check('phone: choosing an age shortens the list',r[0]<6000 and 15<r[1]<35 and r[2]<=390,r); await m.click('[data-age="0"]')
        await m.click('#galleryJump button:last-child'); await m.wait_for_timeout(2500); check('phone: jump button reaches the last group',await m.evaluate("(()=>{const h=[...document.querySelectorAll('#galleryBody h3')].at(-1).getBoundingClientRect();return h.top>0&&h.bottom<innerHeight})()")); await shot(m,'ph4')
        check('no page errors',not errs,errs); print('ALL PASSED' if ok else 'SOME FAILED'); await b.close()
    raise SystemExit(0 if ok else 1)
asyncio.run(main())
