"""Works out every answer again in Python and compares it with the answers the app gives, over many sheets of every kind."""
import asyncio, re, collections
from playwright.async_api import async_playwright
from common import *
async def main():
    async with async_playwright() as p:
        b=await launch(p); pg=await b.new_page(); await pg.add_init_script(NO_GUIDE); await pg.goto(URL); await pg.wait_for_timeout(600)
        rows=await pg.evaluate("""()=>{const out=[];const F={placevalue:['blocks','compose','decompose','match'].map(format=>({format})),neighbours:['before','after','beforeafter','strips'].map(style=>({style})),demo:['fill','gaps','answer'].map(format=>({format}))};
          for(const type of ['numberline','stacked','pictures','neighbours','placevalue','chart','placement','vowel','match','scramble'])for(const l of TYPES[type].levels)for(const o of F[type]||[{}])for(const seed of [1,2,3,4,5,6]){
            const s={...state,type,level:l.code,mode:'focused',count:2,seed,opts:{...LAYOUT_DEFAULTS[type],...o}};
            for(const sh of buildSheets(s))for(const it of sheetEntry(s,sh).items)out.push([type,l.code,o.format||o.style||'',it.q,it.a,l.lo||0,l.copies||1,sh.items.find(x=>x.id===it.id).emoji||'']);}
          return {out,words:Object.fromEntries(WORDS.map(w=>[w.word,w.emoji]))};}""")
        await b.close()
    W=rows['words']; bad=[]; n=collections.Counter()
    for t,l,f,q,a,lo,copies,emo in rows['out']:
        n[t]+=1; ok=True
        if t in('numberline','stacked','pictures'): x,op,y=q.split(); ok=(int(x)+int(y) if op=='+' else int(x)-int(y))==int(a) and int(a)>=0
        elif t=='neighbours':
            c=q.split(' '); known=[(i,int(v)) for i,v in enumerate(c) if v!='☐']; i0,v0=known[0]; ok=[str(v0+i-i0) for i,v in enumerate(c) if v=='☐']==a.split(' and ') and all(v-i==v0-i0 for i,v in known)
        elif t=='placevalue':
            v=lambda s: sum(int(k)*{'h':100,'t':10,'o':1}[u] for k,u in re.findall(r'(\d+) (h|t|o)',s)); ok=(v(q) if re.search('ten|one',q) else int(q))==(v(a) if re.search('ten|one',a) else int(a))
        elif t=='chart': r,c=map(int,re.search(r'row (\d+), box (\d+)',q).groups()); ok=int(a)==lo+(r-1)*10+c-1
        elif t=='placement': ok=q.split()[0]==a.split()[-1] and int(a.split()[-1])<int(re.search(r'to (\d+) line',q)[1])
        elif t=='vowel': ok=len(q)==len(a) and '_' in q and all(x in('_',y) for x,y in zip(q,a)) and a in W
        elif t=='match': ok=W.get(a)==emo and emo in q
        elif t=='scramble': ok=sorted(q.lower())==sorted(a) and q.lower()!=a and a in W
        if not ok: bad.append((t,l,f,q,a))
    print('PASS' if not bad else 'FAIL',sum(n.values()),'answers checked',dict(n)); print(sorted(set(bad))[:15]); raise SystemExit(1 if bad else 0)
asyncio.run(main())
