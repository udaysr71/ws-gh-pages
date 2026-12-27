#!/usr/bin/env python3
"""Makes the three small tracing fonts in vendor/fonts and puts them into src/index.html. Needed only to change the fonts.
Needs: pip install fonttools brotli, and the npm packages @fontsource/edu-sa-beginner, mandali and mukta unpacked in one folder:
python3 tools/fonts.py <folder>. All three are under the SIL Open Font License; the changed copies have names of their own."""
import base64, math, re, sys
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
R=Path(__file__).resolve().parent.parent; SRC=Path(sys.argv[1])
TELUGU=''.join(chr(c) for c in range(0x0C00,0x0C80)); HINDI=''.join(chr(c) for c in range(0x0900,0x0980))
JOBS=[('WS Print','edu-sa-beginner','latin','400','ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',"U+41-5A,U+61-7A"),
      ('WS Telugu','mandali','telugu','400',TELUGU+'\u200c\u200d',"U+0C00-0C7F,U+200C-200D"),('WS Hindi','mukta','devanagari','400',HINDI+'\u200c\u200d',"U+0900-097F,U+200C-200D")]
css=''
for name,pkg,script,wt,chars,rng in JOBS:
    f=SRC/pkg/'package'/'files'/f'{pkg}-{script}-{wt}-normal.woff2'; t=TTFont(f)
    o=subset.Options(); o.layout_features=['*']; o.hinting=False; o.name_IDs=['*']; o.notdef_outline=True; s=subset.Subsetter(o); s.populate(text=chars); s.subset(t)
    if name=='WS Print':   # stand the slanted letters upright, as in Indian first writing books
        gs=t.getGlyphSet(); g=t['glyf']; l=g[t.getBestCmap()[ord('l')]]; pts=l.getCoordinates(g)[0]; hi=[p for p in pts if p[1]>l.yMax*.9]; lo=[p for p in pts if p[1]<l.yMax*.1]
        k=(sum(p[0] for p in hi)/len(hi)-sum(p[0] for p in lo)/len(lo))/(l.yMax*.95); new={}
        for n in t.getGlyphOrder():
            pen=TTGlyphPen(None); gs[n].draw(TransformPen(pen,(1,0,-k,1,0,0))) if not g[n].isComposite() else gs[n].draw(pen); new[n]=pen.glyph()
        for n,x in new.items(): g[n]=x; x.recalcBounds(g); a=t['hmtx'][n]; t['hmtx'][n]=(a[0],getattr(x,'xMin',0) or 0)
        print('slant removed: %.1f degrees'%math.degrees(math.atan(k)))
    for r in t['name'].names:
        if r.nameID in(1,3,4,6,16): r.string=name if r.nameID!=6 else name.replace(' ','')
    t.flavor='woff2'; out=R/'vendor/fonts'/(name.lower().replace(' ','-')+'.woff2'); t.save(out); b=out.read_bytes(); print(name,len(b))
    (R/'vendor/fonts'/f'LICENSE-{pkg}-OFL.txt').write_text((SRC/pkg/'package'/'LICENSE').read_text(encoding='utf-8'),encoding='utf-8')
    css+=f"@font-face{{font-family:'{name}';font-weight:400;src:url(data:font/woff2;base64,{base64.b64encode(b).decode()}) format('woff2');unicode-range:{rng}}}\n"
p=R/'src/index.html'; h=p.read_text(encoding='utf-8'); mark='/* tracing fonts, made by tools/fonts.py */\n'; end='/* end of tracing fonts */'
if mark in h: h=h[:h.index(mark)+len(mark)]+css+h[h.index(end):]
else: i=h.rindex('<style>')+len('<style>'); h=h[:i]+'\n'+mark+css+end+h[i:]
p.write_text(h,encoding='utf-8')
