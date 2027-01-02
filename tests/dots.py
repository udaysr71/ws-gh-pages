"""Dotted letters: the dots cover every stroke of every letter in all three scripts, and none falls outside. Also the number of grey copies."""
import asyncio
from playwright.async_api import async_playwright
from common import *
JS="""()=>{const L=[...TELUGU_LEVELS[6].pool,...TELUGU_LEVELS[7].pool,...HINDI_LEVELS[6].pool,...HINDI_LEVELS[7].pool,...TRACE_LEVELS[6].pool,...TRACE_LEVELS[7].pool,...TRACE_LEVELS[8].pool,...TRACE_LEVELS[1].pool].map(p=>p.tr);
 const E=150,bad=[];
 const g=document.createElement('canvas');g.width=460;g.height=255;const y=g.getContext('2d',{willReadFrequently:true});
 L.forEach((t,i)=>{const fam=/^\\d+$/.test(t)?BODY:zoneOf(t).fam, d=dotLetters(t,fam); y.clearRect(0,0,460,255);y.font=`400 ${E}px ${fam}`;y.fillText(t,24,172);const px=y.getImageData(0,0,460,255).data;let miss=0,tot=0;
   for(let v=0;v<255;v+=2)for(let u=0;u<460;u+=2)if(px[(v*460+u)*4+3]>127){tot++;let m=1e9;for(const [a,b] of d)m=Math.min(m,Math.hypot(a*E+24-u,b*E+172-v));if(m>E*0.105)miss++;}
   const out=d.filter(([a,b])=>!px[(Math.round(b*E+172-.5)*460+Math.round(a*E+24-.5))*4+3]).length;
   if(miss>4||out)bad.push([t,miss,out]);
  });
 return {n:L.length,bad}}"""
COUNT="""()=>{const bad=[];for(const type of ['trace','telugu','hindi','sanskrit','name'])for(const l of TYPES[type].levels)for(const dir of ['across','down'])for(const ink of ['solid','dots'])for(const reps of [1,3,5]){
  if(l.code==='W1'||l.code==='W2')continue; const s={...state,type,level:l.code,mode:'focused',count:1,seed:1,opts:{...LAYOUT_DEFAULTS[type],dir,ink,reps,help:'count',name:'Asha',rows:4}}, sh=buildSheets(s)[0];
  const cv=document.createElement('canvas'),c=cv.getContext('2d'),n={};const T=c.fillText.bind(c);let grey=0;c.fillText=(t,...a)=>{if(c.fillStyle==='#b3bac7')grey++;return T(t,...a)};let arcs=0;const A=c.arc.bind(c);c.arc=(...a)=>{if(c.fillStyle==='#7f899c')arcs++;return A(...a)};
  layoutTrace(c,s,sh,210,297,false); const per=sh.items.reduce((q,i)=>q+(ink==='dots'?dotLetters(i.tr,zoneOf(i.tr).fam).length:1),0), got=(ink==='dots'?arcs:grey)/per;
  if(got!==Math.min(reps,sh.room))bad.push([type,l.code,dir,ink,reps,got,sh.room]);}return bad}"""
async def main():
    async with async_playwright() as p:
        b=await launch(p); pg=await b.new_page(); await pg.add_init_script(NO_GUIDE); await pg.goto(URL); await pg.wait_for_timeout(900)
        r=await pg.evaluate(JS); print('FAIL' if r['bad'] else 'PASS',r['n'],'letters covered by dots',r['bad'])
        c=await pg.evaluate(COUNT); print('FAIL' if c else 'PASS','the chosen number of grey copies is printed',c[:6]); await b.close()
        print('ALL PASSED' if not r['bad'] and not c else 'SOME FAILED'); raise SystemExit(1 if r['bad'] or c else 0)
asyncio.run(main())
