#!/usr/bin/env python3
"""Make src/pictures.js, the colouring pictures, from Google's Noto Emoji artwork (Apache License 2.0).
Only needed to add or change a picture:  npm pack @iconify-json/noto ; unpack it ; pip install svgelements
Then: python3 tools/pictures.py path/to/package/icons.json
Every shape becomes white with a dark edge; dark shapes (eyes, noses) stay dark; thin shading is left out.
Shapes in 'add' and 'under', and everything in OWN, are our own drawing."""
import json, re, sys, math
from pathlib import Path
import xml.etree.ElementTree as E
from svgelements import Path as Curve
ICONS=json.load(open(sys.argv[1]))['icons']; NS='{http://www.w3.org/2000/svg}'; f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.').replace('-0','0') if abs(v)<0.05 else f'{v:.1f}'.rstrip('0').rstrip('.')
def light(c):
    c=c.strip().lower()
    if not c.startswith('#'): return 0 if c=='black' else 1
    c=c[1:]; c=''.join(x*2 for x in c) if len(c)==3 else c; r,g,b=[int(c[i:i+2],16)/255 for i in(0,2,4)]; return .3*r+.59*g+.11*b
def shade(name,fill):
    m=re.match(r'url\(#([^)]+)\)',fill)
    if not m: return fill
    b=ICONS[name]['body']; g=re.search(r'<(\w+Gradient)[^>]*id="'+re.escape(m[1])+r'".*?</\1>',b,re.S); st=re.findall(r'stop-color="([^"]+)"',g[0]) if g else []
    return st[len(st)//2] if st else '#fff'
def shapes(name):
    root=E.fromstring('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">'+ICONS[name]['body']+'</svg>'); out=[]
    def walk(e,inh):
        t=e.tag.replace(NS,'')
        if t in('defs','linearGradient','radialGradient','clipPath','mask'): return
        a={**inh,**{k:v for k,v in e.attrib.items() if k in('fill','stroke')}}
        if t in('path','circle','ellipse'):
            assert not (e.get('transform') and t=='path'),name
            out.append((t,dict(e.attrib),a))
        for c in e: walk(c,a)
    walk(root,{}); return out
def oval(cx,cy,rx,ry,rot=0):
    c,s=math.cos(rot),math.sin(rot); return f'M{f(cx-rx*c)} {f(cy-rx*s)}A{f(rx)} {f(ry)} {f(math.degrees(rot))} 1 0 {f(cx+rx*c)} {f(cy+rx*s)}A{f(rx)} {f(ry)} {f(math.degrees(rot))} 1 0 {f(cx-rx*c)} {f(cy-rx*s)}Z'
def parts(d):
    """each closed part of a path, with every curve written in full, and its thickness"""
    out=[]; q=lambda z:f'{f(z.x)} {f(z.y)}'; whole=Curve(d); whole.approximate_arcs_with_cubics()
    for s in whole.as_subpaths():
        o=''; P=[]
        for g in s:
            k=type(g).__name__
            if k=='Close': continue
            o+={'Move':lambda:'M'+q(g.end),'Line':lambda:'L'+q(g.end),'QuadraticBezier':lambda:f'Q{q(g.control)} {q(g.end)}','CubicBezier':lambda:f'C{q(g.control1)} {q(g.control2)} {q(g.end)}'}[k]()
            P+=[(g.end.x,g.end.y)] if k=='Move' else [(z.x,z.y) for z in(g.point(i/8) for i in range(1,9))]
        n=len(P)
        if n<3: continue
        area=abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(n)))/2; edge=sum(math.dist(P[i],P[i-1]) for i in range(n)) or 1
        out.append((o+'Z',2*area/edge))
    return out
def picture(src,drop=(),black=(),white=(),thin=1.8,cut=(),under=(),add=(),lines=(),tint={}):
    """list of [path, look, own number]; look 0 = space to colour, 1 = solid dark, 2 = line only"""
    out=[[u[0],u[1],u[2] if len(u)>2 else '#fff'] for u in under]
    for i,(t,g,a) in enumerate(shapes(src) if src else []):
        if i in drop: continue
        fill=a.get('fill','#000'); dark=(light(fill)<.24 and i not in white and i not in tint) or i in black
        if t!='path': d=oval(float(g['cx']),float(g['cy']),float(g.get('rx',g.get('r',0))),float(g.get('ry',g.get('r',0))),math.radians(float(re.match(r'rotate\(([-\d.]+)',g['transform'])[1])) if 'rotate' in g.get('transform','') else 0)
        else:
            sp=[(x,w) for j,(x,w) in enumerate(parts(g['d'])) if (i,j) not in cut and (dark or fill=='none' or w>=thin)]
            if not sp: continue
            d=''.join(x for x,_ in sp)
            if fill=='none': d=d.rstrip('Z')
        out.append([d,1 if dark else 2 if fill=='none' or i in lines else 0,tint.get(i,shade(src,fill))])
    return out+[list(a) if len(a)>2 else [a[0],a[1],'#fff'] for a in add]
flower=lambda x,y,r:[(oval(x+r*math.cos(a),y+r*math.sin(a),r*.62,r*.62),0) for a in[i*2*math.pi/5-math.pi/2 for i in range(5)]]+[(oval(x,y,r*.55,r*.55),0)]
def rangoli():
    o=[]; ray=lambda n,r0,r1,w,off=0:[(lambda a:(f'M{f(64+r0*math.cos(a))} {f(64+r0*math.sin(a))}Q{f(64+(r0+r1)/2*math.cos(a-w))} {f(64+(r0+r1)/2*math.sin(a-w))} {f(64+r1*math.cos(a))} {f(64+r1*math.sin(a))}Q{f(64+(r0+r1)/2*math.cos(a+w))} {f(64+(r0+r1)/2*math.sin(a+w))} {f(64+r0*math.cos(a))} {f(64+r0*math.sin(a))}Z',0))((i+off)*2*math.pi/n-math.pi/2) for i in range(n)]
    return ray(8,30,62,.52,.5)+ray(8,20,58,.5)+[(oval(64,64,25,25),0)]+ray(8,8,24,.62)+[(oval(64,64,8,8),0)]
PICS={
 'tara':('Tara','glowing-star',dict(drop=(2,3),add=[(oval(52,64,4.6,5.4),1),(oval(76,64,4.6,5.4),1),('M52 77Q64 91 76 77',2)])),
 'turtle':('turtle','turtle',{}),
 'chick':('chick','hatching-chick',dict(drop=(5,))),
 'snowman':('snowman','snowman-without-snow',{}),
 'sun':('sun','sun-with-face',dict(drop=(0,3,5,7,11),black=(4,6,10))),
 'teddy':('teddy','teddy-bear',dict(drop=(2,))),
 'rabbit':('rabbit','rabbit-face',{}),
 'cat':('cat','cat',dict(drop=(0,6),add=[('M8 43L18 44M8 49L18 48M34 48L46 49M33 53L44 56',2)])),
 'gaja':('Gaja','elephant',dict(drop=(0,),under=[('M74 80L77 106Q84 113 92 106L94 80Z',0)])),
 'mithu':('Mithu','parrot',dict(thin=2.2,drop=(5,))),
 'chintu':('Chintu','chipmunk',dict(drop=(5,7),black=(16,),cut=((9,1),(9,2),(9,3),(9,4)))),
 'meenu':('Meenu','tropical-fish',dict(drop=(1,3,5,9,10,11,15),black=(14,))),
 'lion':('lion','lion',{}), 'owl':('owl','owl',dict(drop=(2,))), 'dog':('dog','dog',{}),
 'butterfly':('butterfly','butterfly',{}), 'peacock':('peacock','peacock',dict(drop=(4,5,6,7,8),black=(10,11))),
 'zuzu':('Zuzu','dragon',dict(drop=(9,),thin=2.4,add=[(oval(8,31,5.5,5.5),0),(oval(11,14,8,8),0),(oval(25,1,4.5,4.5),0)])),
 'raju':('Raju','robot',dict(drop=(3,4,5,6,7,8,9,11,13),add=[(oval(42.6,67,5,5),1),(oval(84.6,67,5,5),1),('M48 84Q64 95 80 84',2)]+[(oval(x,107,9,9),0) for x in(39,64,89)]+[('#1',39,107),('#2',64,107),('#3',89,107)])),
 'jhilmil':('Jhilmil','unicorn',dict(drop=(12,14,15,16),add=flower(83,46,5)+flower(97,70,5.6)+flower(103,98,5))),
 'dholu':('Dholu','sauropod',dict(drop=(4,5,6,7,9,10,11),add=[('M44 80Q61 72 78 80L78 100Q61 108 44 100Z',0),(oval(44,90,4.5,10),0),(oval(78,90,4.5,10),0),('M49 80L55 104L61 76L67 104L73 79',2)])),
 'diya':('diya','diya-lamp',dict(drop=(2,4,5,6,8,10,11,12),white=(0,))),
 'rangoli':('rangoli',None,dict(add=rangoli())),
 'kite':('kite','kite',dict(drop=(6,))),
 'cake':('cake','birthday-cake',dict(drop=(1,3,4,6,7,8))),
 'rocket':('rocket','rocket',dict(drop=(0,1,5,7,9,10,12,14,15,17,19,20,22,23,24,25,26))),
 'bus':('bus','bus',dict(drop=(5,12,14,17),white=(4,7,9,11))),
}
# ---- our own pictures of things from India: (path, look, colour, line width if thin)
c=lambda x,y,r,col,look=0:(oval(x,y,r,r),look,col); e=lambda x,y,a,b,col,look=0:(oval(x,y,a,b),look,col); L=lambda d,w=None:(d,2,'none')+((w,) if w else ())
RED,ORG,YEL,GRN,BLU,BRN,TAN,STL,CRM,PNK='#e2574c #f59a3c #ffd34d #5bab5f #5aa7e0 #9a6540 #d9a066 #cfd8e3 #fff3dc #ef86ac'.split()
def spokes(x,y,r,n,w=None,r0=0): return L(''.join(f'M{f(x+r0*math.cos(i*2*math.pi/n))} {f(y+r0*math.sin(i*2*math.pi/n))}L{f(x+r*math.cos(i*2*math.pi/n))} {f(y+r*math.sin(i*2*math.pi/n))}' for i in range(n)),w)
petals=lambda x,y,r,n,z,col:[e(x+r*math.cos(i*2*math.pi/n),y+r*math.sin(i*2*math.pi/n),z,z,col) for i in range(n)]
band=lambda y,col:(f'M27 {y}C50 {y-9} 76 {y+9} 117 {y-3}V{y+17}C76 {y+29} 50 {y+11} 27 {y+20}Z',0,col)
wheel=lambda x,y,r:[c(x,y,r,BRN),c(x,y,r-4,CRM),spokes(x,y,r-4,8),c(x,y,3.5,BRN)]
OWN={
 'flag':('flag',[('M20 8H27V122H20Z',0,BRN),band(16,'#ff9933'),band(36,'#ffffff'),band(56,'#138808'),(oval(72,48.5,8,8),2,'none',0.8),spokes(72,48.5,8,24,0.3),c(72,48.5,1.2,'#1a3a8f',1)]),
 'damru':('damru',[L('M64 50C66 26 80 14 98 16'),c(103,17,6,RED),L('M64 78C62 102 48 114 30 112'),c(25,111,6,RED),('M34 38Q64 60 94 38V90Q64 68 34 90A9 26 0 0 1 34 38Z',0,ORG),L('M36 40L60 75M36 88L60 53M92 40L68 75M92 88L68 53M44 44L60 64L44 84'),('M58 50H70V78H58Z',0,RED),e(94,64,9,26,CRM)]),
 'dhol':('dhol',[L('M30 44C36 2 92 2 98 44'),('M30 42Q64 26 98 42V92Q64 108 30 92A10 25 0 0 1 30 42Z',0,ORG),L('M33 41L46 98L58 34L71 99L83 37L93 93'),e(98,67,11,25,CRM),e(98,67,5,11,'#222',1)]),
 'lid':('lid',[c(64,34,9,BRN),('M58 42H70V52H58Z',0,BRN),('M16 84Q20 52 64 50Q108 52 112 84Z',0,STL),('M10 82H118V90Q64 102 10 90Z',0,STL),L('M30 76Q34 62 52 59')]),
 'thali':('thali',[c(64,64,60,STL),c(64,64,51,'#eef2f7'),c(38,41,15,STL),c(38,41,10.5,YEL),c(70,30,15,STL),c(70,30,10.5,GRN),c(97,51,13.5,STL),c(97,51,9.5,'#ffffff'),c(44,82,22,TAN),L('M34 76H36M48 72H50M40 90H42M54 86H56'),e(87,86,17,14,'#ffffff'),L('M79 84H82M88 80H91M86 90H89M95 87H97')]),
 'tap':('tap',[('M46 34H58V54H46Z',0,STL),('M26 20Q52 14 78 20V33Q52 28 26 33Z',0,BLU),('M22 52H66Q92 52 92 80V90H72V82Q72 74 64 74H22Z',0,STL),('M8 46H22V80H8Z',0,STL),('M67 88H97V97H67Z',0,STL),('M82 101Q91 114 82 121Q73 114 82 101Z',0,BLU)]),
 'yajna':('sacred fire',[('M64 6C72 22 94 34 87 56 84 66 76 70 64 70 48 70 38 59 42 43 45 34 53 36 56 26 58 18 60 12 64 6Z',0,ORG),('M64 34C70 44 78 50 73 61 70 68 58 68 55 61 51 51 62 46 64 34Z',0,YEL),('M38 68H90V84H38Z',0,RED),('M26 84H102V100H26Z',0,RED),('M14 100H114V118H14Z',0,RED),L('M55 68V84M73 68V84M46 84V100M64 84V100M82 84V100M34 100V118M54 100V118M74 100V118M94 100V118')]),
 'rakhi':('rakhi',[('M2 60Q24 52 46 60V68Q24 60 2 68Z',0,RED),('M126 60Q104 68 82 60V68Q104 76 126 68Z',0,RED)]+petals(64,64,25,10,8.6,PNK)+petals(64,64,14.5,8,6.4,YEL)+[c(64,64,10.5,RED),c(64,64,5,YEL)]),
 'laddu':('laddu',[c(64,40,23,ORG),c(40,74,23,ORG),c(88,74,23,ORG),L('M56 30H58M68 34H70M60 46H62M74 44H76M52 40H54M32 64H34M44 70H46M34 80H36M50 80H52M26 74H28M80 64H82M92 68H94M84 80H86M98 78H100M76 74H78'),('M8 88H120Q112 110 64 110Q16 110 8 88Z',0,STL)]),
 'van':('van',[('M8 90V50Q8 36 22 36H80Q90 36 96 46L105 60Q120 62 120 76V90Z',0,BLU),('M17 45H41V61H17Z',0,CRM),('M47 45H71V61H47Z',0,CRM),('M77 45H85Q89 47 96 61H77Z',0,CRM),L('M8 72H120M74 36V90'),c(34,90,14,'#55606e'),c(34,90,6.5,CRM),c(95,90,14,'#55606e'),c(95,90,6.5,CRM)]),
 'jug':('jug',[('M84 42C122 36 126 92 90 98L89 88C110 82 106 50 86 53Z',0,STL),('M42 34Q34 54 30 74Q28 110 44 118H80Q96 110 94 74Q90 54 82 34Z',0,STL),('M28 18Q60 28 86 20L84 36H42Q40 26 28 18Z',0,STL),L('M44 62Q40 74 40 88')]),
 'ghada':('pot',[('M64 42C108 42 120 66 112 90 104 112 84 120 64 120 44 120 24 112 16 90 8 66 20 42 64 42Z',0,'#cf7a4a'),('M46 28H82L79 45Q64 51 49 45Z',0,'#cf7a4a'),e(64,26,25,8,'#b5623a'),L('M13 70Q64 88 115 70M15 88Q64 106 113 88M19 75L28 88L38 79L48 94L58 82L69 94L80 82L90 90L99 78L108 86')]),
 'gamla':('flowerpot',[L('M64 56V32M64 56Q50 44 36 30M64 56Q78 44 92 30'),('M62 54Q40 58 28 46Q48 38 62 54Z',0,GRN),('M66 54Q88 58 100 46Q80 38 66 54Z',0,GRN)]+[q for x,y in((34,22),(64,18),(94,22)) for q in petals(x,y,8,6,5.2,ORG)+[c(x,y,4.6,YEL)]]+[('M36 68H92L84 120H44Z',0,'#cf7a4a'),('M28 54H100V69H28Z',0,'#cf7a4a')]),
 'thela':('cart',[L('M20 62V24M98 62V24'),('M8 26Q59 -6 110 26Q104 34 97 26Q90 34 84 26Q77 34 70 26Q64 34 58 26Q51 34 45 26Q38 34 32 26Q25 34 19 26Q13 34 8 26Z',0,RED)]+[c(x,54,8.5,k) for x,k in((33,RED),(50,ORG),(67,GRN),(84,YEL))]+[('M10 60H108V72H10Z',0,TAN),('M108 61L126 52V58L108 71Z',0,BRN)]+wheel(34,96,22)+wheel(84,96,22)),
 'anar':('pomegranate',[('M64 36C98 28 118 52 112 80 106 108 84 118 64 118 44 118 22 108 16 80 10 52 30 28 64 36Z',0,RED),('M53 38L45 14L57 23L64 9L71 23L83 14L75 38Q64 43 53 38Z',0,RED),('M62 66Q84 50 102 68Q108 92 86 104Q62 100 62 66Z',0,CRM)]+[e(x,y,5.4,5.4,'#c02f4b') for x,y in((72,68),(84,65),(95,73),(76,80),(88,78),(98,85),(83,92))]),
 'imli':('tamarind',[L('M24 34Q20 20 30 8'),('M30 18Q46 6 54 16Q42 28 30 18Z',0,GRN),('M26 16Q10 8 6 18Q16 28 26 16Z',0,GRN),('M18 42C26 26 44 32 50 46 54 56 64 50 76 58 88 66 86 76 98 80 116 86 118 108 102 112 84 116 78 104 68 96 58 88 48 92 36 80 24 68 8 58 18 42Z',0,BRN),L('M34 74Q42 64 50 47M66 94Q70 78 76 58M84 109Q92 98 98 81')]),
 'brick':('brick',[('M8 58L76 34 120 52 52 78Z',0,'#dd7a55'),('M8 58L52 78V108L8 86Z',0,'#b9512f'),('M52 78L120 52V80L52 108Z',0,'#cb6340')]),
 'one':('one',[('M30 12H98Q112 12 112 26V102Q112 116 98 116H30Q16 116 16 102V26Q16 12 30 12Z',0,YEL),('#1',64,69)]),
 'woman':('woman',[('M64 6C98 6 108 34 105 62L116 122H12L23 62C20 34 30 6 64 6Z',0,RED),('M54 76H74V96H54Z',0,'#d79a6b'),('M28 122Q34 96 54 90Q64 102 74 90Q94 96 100 122Z',0,YEL),e(64,54,25,29,'#d79a6b'),('M38 54Q36 22 64 22Q92 22 90 54Q82 36 64 30Q46 36 38 54Z',1,'#222'),c(54,55,2.8,'#222',1),c(74,55,2.8,'#222',1),c(64,43,2.6,RED),L('M55 67Q64 75 73 67'),c(39,64,3.6,YEL),c(89,64,3.6,YEL),L('M34 122Q32 84 31 62C29 38 38 15 64 15C90 15 99 38 97 62Q96 84 94 122',0.9)]),
 'house':('house',[('M18 50H110V112H18Z',0,'#ffe2a8'),('M26 18H102L124 54H4Z',0,'#d9683f'),L('M7 48H121M12 39H116M17 31H111M21 24H107M36 18L28 54M50 18L46 54M64 18V54M78 18L82 54M92 18L100 54',0.9),('M52 66H76V112H52Z',0,BRN),L('M64 66V112'),('M26 70H44V90H26Z',0,BLU),L('M32 70V90M38 70V90'),('M84 70H102V90H84Z',0,BLU),L('M90 70V90M96 70V90')]+[(f'M{x} 58H{x+6}L{x+3} 67Z',0,GRN) for x in(49,55,61,67,73)]+[('M12 112H116V121H12Z',0,'#d9a066')]),
 'boat':('boat',[L('M100 20L62 108',3),('M104 8Q112 12 106 24L98 30Q94 18 104 8Z',0,TAN),('M36 62Q38 32 62 32Q86 32 88 62Z',0,TAN),L('M49 60Q49 42 56 33M62 62V32M75 60Q75 42 68 33',0.9),('M2 50Q12 66 34 66H92Q114 66 126 46Q122 98 88 100H42Q10 98 2 50Z',0,BRN),L('M9 74Q30 82 64 82Q100 82 119 72'),L('M4 112Q14 104 24 112T44 112T64 112T84 112T104 112T124 112')]),
 'tree':('banyan tree',[('M50 120Q56 96 48 66H80Q72 96 78 120Z',0,BRN),L('M58 72Q62 96 58 118M69 72Q66 96 70 118',0.9),L('M26 66V112M36 70V106M92 70V106M102 66V112',2.4),('M64 6C80 2 94 8 97 20C114 20 126 34 120 48C122 64 106 74 92 70C82 80 46 80 36 70C22 74 6 64 8 48C2 34 14 20 31 20C34 8 48 2 64 6Z',0,GRN),L('M34 44Q42 36 50 44M60 30Q68 22 76 30M78 50Q86 42 94 50M50 60Q58 52 66 60')]),
 'bangles':('bangles',[q for i,k in enumerate([RED,YEL,GRN,YEL,RED,YEL]) for y in[96-i*12] for q in[e(64,y,52,20,k)]+[c(64+48*math.cos(t),y+4+17*math.sin(t),1.7,CRM) for t in[j*math.pi/8 for j in range(1,8)]]]+[e(64,34,41,13.5,'#ffffff')]),
 'swing':('swing',[('M8 8H120V18H8Z',0,BRN),('M14 18H22V122H14Z',0,BRN),('M106 18H114V122H106Z',0,BRN),L('M42 18V84M86 18V84',2.6),('M32 84H96V94H32Z',0,RED),('M38 74Q64 68 90 74V84H38Z',0,YEL)]+petals(42,50,4,5,3.2,ORG)+petals(86,50,4,5,3.2,ORG)),
 'ball':('ball',[c(64,64,54,'#c8352e'),L('M46 13Q66 64 46 115M58 11Q78 64 58 117'),L(''.join(f'M{f(50+8*math.sin(math.pi*(y-13)/102))} {y}H{f(58+10*math.sin(math.pi*(y-13)/102))}' for y in range(24,110,9)),0.9)]),
 'five':('five',[('M30 12H98Q112 12 112 26V102Q112 116 98 116H30Q16 116 16 102V26Q16 12 30 12Z',0,YEL),('#5',64,69)]),
 'okhli':('mortar',[('M24 56H104Q102 90 80 98H48Q26 90 24 56Z',0,'#b9bfc9'),('M46 98H82L92 118H36Z',0,'#b9bfc9'),e(64,55,40,11,'#8d95a3'),('M60 58L82 8Q92 2 98 12L76 62Q66 66 60 58Z',0,BRN)]),
}
# things whose names start Hindi words, from Noto Emoji
THINGS={'lotus':('lotus',{}),'pigeon':('dove',dict(drop=(0,1,2))),'carrot':('carrot',{}),'clock':('alarm-clock',{}),'spoon':('spoon',{}),'moon':('crescent-moon',{}),'umbrella':('umbrella',{}),'ship':('ship',{}),'tomato':('tomato',{}),'watermelon':('watermelon',{}),'bow':('bow-and-arrow',{}),'flower':('hibiscus',{}),'duck':('duck',{}),'bear':('bear',{}),'auto':('auto-rickshaw',{}),'apple':('red-apple',{}),'snake':('snake',{}),'deer':('deer',dict(add=[(oval(x,y,2.1,2.1),0,'#ffffff') for x,y in((58,62),(66,58),(74,61),(82,65),(62,69),(70,67),(78,71),(86,74),(56,72))])),'mango':('mango',{}),'wool':('yarn',{}),'glasses':('glasses',{}),'grapes':('grapes',{}),
 'camel':('camel',{}),'monkey':('monkey',{}),'horse':('horse',{}),'banana':('banana',{}),'book':('open-book',{}),'mouse':('mouse',{}),'rooster':('rooster',{}),'fox':('fox',{}),'goat':('goat',{}),'tiger':('tiger',{}),'train':('train',{}),'swan':('swan',{}),'brinjal':('eggplant',{}),'bell':('bell',{}),'fly':('fly',{}),'conch':('spiral-shell',{}),'coconut':('coconut',{}),'onion':('onion',dict(tint={i:'#d9719a' for i in range(12) if i<len(shapes('onion')) and light(shade('onion',shapes('onion')[i][2].get('fill','#000')))>.55})),
 # an Indian cow: white, with a hump, a dewlap, a bell and a red mark
 'cow':('cow',dict(tint={4:'#fbf4e8',5:'#c4875a',7:'#c4875a',13:'#c4875a',1:'#e4d8c6'},under=[('M50 46C44 22 62 10 74 20C84 28 80 40 92 48Z',0,'#c4875a'),('M24 58Q22 86 46 92L50 60Z',0,'#f3e6d2')],add=[('M31 62Q42 74 54 60',2,'none'),(oval(41,74,5,5.5),0,'#ffd34d')]))}
PICS.update({k:(k,src,o) for k,(src,o) in THINGS.items()})
for k,(n,parts_) in OWN.items(): PICS[k]=(n,None,dict(add=parts_))
if __name__=='__main__':
    data={}
    for k,(name,src,o) in PICS.items():
        o=dict(o); txt=[a for a in o.get('add',[]) if a[0][0]=='#']; o['add']=[a for a in o.get('add',[]) if a[0][0]!='#']
        data[k]={'n':name,'p':picture(src,**o)}
        if txt: data[k]['t']=[[t[1:],x,y] for t,x,y in txt]
    Path(__file__).resolve().parent.parent.joinpath('src/pictures.js').write_text('/* Colouring pictures, made by tools/pictures.py. Artwork: Noto Emoji, (c) Google, Apache License 2.0, changed into outlines; some details are our own.\n   n = name, p = shapes [path in a 128 x 128 box, 0 space to colour / 1 solid / 2 line, colour, line width if thin], t = letters to print. */\nconst PICTURES='+json.dumps(data,separators=(',',':'),ensure_ascii=False)+';\n',encoding='utf-8')
