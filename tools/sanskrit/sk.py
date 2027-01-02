import json
from vidyut.prakriya import *; from vidyut.lipi import transliterate as tr, Scheme as S
V=Vyakarana(); D=lambda s:tr(s,S.Slp1,S.Devanagari); Y=lambda s:tr(s,S.Devanagari,S.Slp1)
NN=[Vacana.Eka,Vacana.Dvi,Vacana.Bahu]; CS=[Vibhakti.Prathama,Vibhakti.Dvitiya,Vibhakti.Trtiya,Vibhakti.Caturthi,Vibhakti.Panchami,Vibhakti.Sasthi,Vibhakti.Saptami,Vibhakti.Sambodhana]
LG={'m':Linga.Pum,'f':Linga.Stri,'n':Linga.Napumsaka}; PU=[Purusha.Prathama,Purusha.Madhyama,Purusha.Uttama]
GA=[None,Gana.Bhvadi,Gana.Adadi,Gana.Juhotyadi,Gana.Divadi,Gana.Svadi,Gana.Tudadi,Gana.Rudhadi,Gana.Tanadi,Gana.Kryadi,Gana.Curadi]
def uniq(ps):
    o=[]
    for p in ps:
        if p.text not in o:o.append(p.text)
    return [D(x) for x in o]
def noun(st,g,prat=None):
    p=prat or (Pratipadika.nyap(st) if g=='f' and st[-1] in 'AIU' else Pratipadika.basic(st))
    return [[uniq(V.derive(Pada.Subanta(pratipadika=p,linga=LG[g],vibhakti=c,vacana=n))) for n in NN] for c in CS]
def root(a,g,pre=(),san=()): 
    r=Dhatu.mula(a,GA[g])
    if san: r=r.with_sanadi(list(san))
    if pre: r=r.with_prefixes(list(pre))
    return r
def verb(r,la,pada=None,pr=Prayoga.Kartari):
    kw={} if pada is None else {'dhatu_pada':pada}
    return [[uniq(V.derive(Pada.Tinanta(dhatu=r,prayoga=pr,lakara=la,purusha=p,vacana=n,**kw))) for n in NN] for p in PU]
def krt(r,k,g=None,**kw):
    p=Pratipadika.krdanta(r,k,**kw)
    if g is None: return uniq(V.derive(p))
    if g=='a': return uniq(V.derive(Pada.make_avyaya(p)))
    return [[uniq(V.derive(Pada.Subanta(pratipadika=p,linga=LG[g],vibhakti=c,vacana=n))) for n in NN] for c in CS]
