#!/usr/bin/env python3
"""Make src/pictures.js, the colouring pictures, from Google's Noto Emoji artwork (Apache License 2.0).
Only needed to add or change a picture:  npm pack @iconify-json/noto ; unpack it ; pip install svgelements
Then: python3 tools/pictures.py path/to/package/icons.json
Every shape becomes white with a dark edge; dark shapes (eyes, noses) stay dark; thin shading is left out.
Shapes in 'add' and 'under' are our own drawing."""
import json, re, sys, math
from pathlib import Path
import xml.etree.ElementTree as E
from svgelements import Path as Curve
ICONS=json.load(open(sys.argv[1]))['icons']; NS='{http://www.w3.org/2000/svg}'; f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.').replace('-0','0') if abs(v)<0.05 else f'{v:.1f}'.rstrip('0').rstrip('.')
def light(c):
    c=c.strip().lower()
    if not c.startswith('#'): return 0 if c=='black' else 1
    c=c[1:]; c=''.join(x*2 for x in c) if len(c)==3 else c; r,g,b=[int(c[i:i+2],16)/255 for i in(0,2,4)]; return .3*r+.59*g+.11*b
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
def picture(src,drop=(),black=(),white=(),thin=1.8,cut=(),under=(),add=(),lines=()):
    """list of [path, look, own number]; look 0 = space to colour, 1 = solid dark, 2 = line only"""
    out=[[d,k,-1] for d,k in under]
    for i,(t,g,a) in enumerate(shapes(src) if src else []):
        if i in drop: continue
        fill=a.get('fill','#000'); dark=(light(fill)<.24 and i not in white) or i in black
        if t!='path': d=oval(float(g['cx']),float(g['cy']),float(g.get('rx',g.get('r',0))),float(g.get('ry',g.get('r',0))),math.radians(float(re.match(r'rotate\(([-\d.]+)',g['transform'])[1])) if 'rotate' in g.get('transform','') else 0)
        else:
            sp=[(x,w) for j,(x,w) in enumerate(parts(g['d'])) if (i,j) not in cut and (dark or fill=='none' or w>=thin)]
            if not sp: continue
            d=''.join(x for x,_ in sp)
            if fill=='none': d=d.rstrip('Z')
        out.append([d,1 if dark else 2 if fill=='none' or i in lines else 0,i])
    return out+[[d,k,-2-j] for j,(d,k) in enumerate(add)]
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
if __name__=='__main__':
    data={}
    for k,(name,src,o) in PICS.items():
        o=dict(o); txt=[a for a in o.get('add',[]) if a[0][0]=='#']; o['add']=[a for a in o.get('add',[]) if a[0][0]!='#']
        data[k]={'n':name,'p':picture(src,**o)}
        if txt: data[k]['t']=[[t[1:],x,y] for t,x,y in txt]
    Path(__file__).resolve().parent.parent.joinpath('src/pictures.js').write_text('/* Colouring pictures, made by tools/pictures.py. Artwork: Noto Emoji, (c) Google, Apache License 2.0, changed into outlines; some details are our own.\n   n = name, p = shapes [path in a 128 x 128 box, 0 space to colour / 1 solid / 2 line, number in the original], t = letters to print. */\nconst PICTURES='+json.dumps(data,separators=(',',':'),ensure_ascii=False)+';\n',encoding='utf-8')
