import asyncio, json, sys
from playwright.async_api import async_playwright
from common import *
AUDIT=r"""(()=>{
const VAR={
  numberline:[{scaffold:'none',rows:9},{scaffold:'hops',rows:14},{scaffold:'start',rows:4}],
  stacked:[{style:'plain',rows:5,cols:4},{style:'boxed',rows:6,cols:5},{style:'drill',rows:6,cols:5},{style:'plain',rows:10,cols:7},{style:'boxed',rows:2,cols:2}],
  vowel:[{rows:5,blank:'auto',case:'lower',hint:true},{rows:10,blank:'all-vowels',case:'upper',hint:true},{rows:3,blank:'first-letter',case:'lower',hint:false},{rows:10,blank:'last-letter',case:'upper',hint:true}],
  match:[{rows:6,case:'lower'},{rows:10,case:'upper'},{rows:3,case:'lower'}],
  pronoun:[{rows:9,bank:true,example:true,simple:true},{rows:9,bank:true,example:true},{rows:12,bank:true,example:false},{rows:4,bank:false,example:true}],
  poss:[{format:'circle',rows:10,legend:true,example:true},{format:'circle',rows:12,legend:true,example:false},{format:'write',rows:12,legend:false,example:true,simple:true},{format:'write',rows:4,legend:true,example:true}],
  demo:[{format:'fill',rows:9,legend:true,example:true},{format:'fill',rows:10,legend:false,example:false},{format:'fill',rows:4,legend:true,example:true},{format:'answer',rows:8,legend:true,example:true},{format:'answer',rows:12,legend:false,example:false},{format:'answer',rows:4,legend:true,example:true},{format:'gaps',rows:8,legend:true,example:true},{format:'gaps',rows:12,legend:false,example:false},{format:'gaps',rows:4,legend:true,example:true},{format:'answer',rows:8,pairs:true,ruled:true,legend:true,example:true},{format:'answer',rows:12,pairs:true,ruled:true,simple:true,legend:false,example:true},{format:'fill',rows:9,pairs:true,simple:true,legend:true,example:true},{format:'gaps',rows:8,simple:true,pairs:true,legend:true,example:false}],
  scramble:[{rows:10,case:'upper',pics:true,slots:'lines',first:false},{rows:14,case:'lower',pics:true,slots:'boxes',first:true},{rows:4,case:'upper',pics:false,slots:'boxes',first:false}],
  pictures:[{style:'rows',rows:10},{style:'rows',rows:12},{style:'cards',rows:3},{style:'cards',rows:4},{style:'cards',rows:2}],
  neighbours:[{style:'before',rows:10},{style:'after',rows:12},{style:'beforeafter',rows:12},{style:'strips',rows:12},{style:'strips',rows:5}],
  placevalue:[{format:'blocks',rows:5,answer:'number'},{format:'blocks',rows:7,answer:'parts'},{format:'compose',rows:12,example:true},{format:'decompose',rows:12,example:true},{format:'match',rows:12},{format:'compose',rows:3}],
  ...Object.fromEntries(['trace','telugu','hindi','sanskrit'].map(t=>[t,[{rows:6},{rows:12,size:'small',help:'all'},{rows:7,size:'large'},{rows:1},{rows:12,dir:'down',help:'all'},{rows:6,help:'count',reps:7,ink:'dots'},{rows:12,dir:'down',size:'large'},{rows:5,dir:'down',size:'small'}]])),
  name:['Asha','Venkateshwaran','Jo','Mr Venkateshwaran','వెంకటేశ్వరరావు','लक्ष्मीनारायण'].flatMap(name=>[{name},{name,help:'all',size:'large'},{name,dir:'down'},{name,dir:'down',size:'small',help:'all'}]),
  placement:[{rows:8},{rows:12},{rows:4}],
};
for(const k in KINDS){const l0=TYPES[k].levels[0],[d,lo,hi]=kindRows(k,l0),b={rows:d};VAR[k]=[b,{rows:lo},{rows:60}];const o=KINDS[k].opts||{};if(o.format)VAR[k].push(...({numwords:['word'],clock:['draw'],letters:['capital'],article:['write'],savacana:['write'],saetat:['write'],sakriya:['write']}[k]||['write']).map(format=>({...b,format})));if(o.missing)VAR[k].push({...b,missing:'most'});if(o.currency)VAR[k].push({...b,currency:'usd'});}
const [W,H]=PAPER.A4, cv=document.createElement('canvas'); cv.width=W; cv.height=H;
const ctx=cv.getContext('2d'); const of=ctx.fillText.bind(ctx); let rec=[];
ctx.fillText=function(t,x,y){
  t=String(t); if(!t.trim())return of(t,x,y);
  const m=ctx.measureText(t), size=parseFloat((ctx.font.match(/([\d.]+)px/)||[0,0])[1]), al=ctx.textAlign, bl=ctx.textBaseline;
  const x0=al==='center'?x-m.width/2:al==='right'||al==='end'?x-m.width:x;
  const asc=m.actualBoundingBoxAscent||size*0.72, desc=m.actualBoundingBoxDescent||size*0.2;
  const y0=bl==='middle'?y-asc+(asc-desc)/2:y-asc, y1=bl==='middle'?y+desc+(asc-desc)/2:y+desc;
  rec.push({t,x0,x1:x0+m.width,y0,y1,size}); return of(t,x,y);
};
const issues={}; let pages=0;
const add=(kind,key,detail)=>{const k=kind+' | '+key;(issues[k]=issues[k]||{n:0,ex:detail}).n++;};
for(const type of Object.keys(VAR)){
  for(const level of TYPES[type].levels){
    for(const v of VAR[type]){
      const st={...state,type,level:level.code,mode:'focused',count:2,seed:3,keys:'after',showFooter:true,showCode:true,
        opts:{...LAYOUT_DEFAULTS[type],...v}};
      let sh; try{sh=buildSheets(st);}catch(e){add('CRASH',`${type} ${level.code} ${JSON.stringify(v)}`,String(e));continue;}
      const key=`${type} ${JSON.stringify(v)}`;
      for(const s of sh){
        if(!s.items.length)add('EMPTY SHEET',key,level.code);
        if(s.items.length!==itemsPerSheet(st)&&type!=='match'&&!(KINDS[type]&&KINDS[type].build))add('WRONG COUNT',key,`${level.code}: ${s.items.length} vs ${itemsPerSheet(st)}`);
        for(let i=1;i<s.items.length&&type!=='name';i++)if(s.items[i].id===s.items[i-1].id)add('SAME PROBLEM TWICE IN A ROW',key,`${level.code}: ${itemText(s.items[i])}`);
        if(type==='pictures')s.items.forEach(it=>{if(it.a===0||it.b===0)add('ZERO IN PICTURE SUM',key,`${level.code}: ${itemText(it)}`);});
        if(type==='vowel')s.items.forEach(it=>{if(!it.blanks||!it.blanks.length)add('NOTHING TO FILL IN',key,it.word);});
        for(const isKey of [false,true]){
          rec=[]; ctx.setTransform(1,0,0,1,0,0); renderPage(ctx,st,{sheet:s,key:isKey},W,H); pages++;
          const ex=r=>`${level.code}${isKey?' key':''}: "${r.t.slice(0,24)}"`;
          for(const r of rec){
            if(r.x0<2||r.x1>W-2||r.y0<2||r.y1>H-1.5)add('OFF THE PAGE',key,ex(r)+` x ${r.x0.toFixed(1)}..${r.x1.toFixed(1)}`);
            if(r.size<3.4&&r.y0<H-12)add('TEXT TOO SMALL',key,ex(r)+` ${r.size.toFixed(2)}mm`);
          }
          for(let i=0;i<rec.length;i++)for(let j=i+1;j<rec.length;j++){
            const a=rec[i],b=rec[j], w=Math.min(a.x1,b.x1)-Math.max(a.x0,b.x0), h=Math.min(a.y1,b.y1)-Math.max(a.y0,b.y0);
            if(w<=0.3||h<=0.3)continue;
            const ov=w*h/Math.min((a.x1-a.x0)*(a.y1-a.y0),(b.x1-b.x0)*(b.y1-b.y0)||1);
            if(ov>0.2)add('OVERLAP',key,`${level.code}${isKey?' key':''}: "${a.t.slice(0,16)}" / "${b.t.slice(0,16)}" ${(ov*100|0)}%`);
          }
        }
      }
    }
  }
}
return {pages,issues};})()"""
async def main():
    async with async_playwright() as p:
        b=await launch(p); pg=await b.new_page()
        await pg.route(lambda u:u.startswith('https://'),lambda r:r.abort())
        await pg.goto(URL); await pg.wait_for_timeout(600)
        r=await pg.evaluate(AUDIT)
        print('pages rendered:', r['pages'])
        for k,v in sorted(r['issues'].items()): print(f"{v['n']:5}  {k}\n       e.g. {v['ex']}")
        if not r['issues']: print('no issues')
        await b.close()
asyncio.run(main())
