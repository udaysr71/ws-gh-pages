from base import *
CASE=['1 प्रथमा','2 द्वितीया','3 तृतीया','4 चतुर्थी','5 पञ्चमी','6 षष्ठी','7 सप्तमी','8 सम्बोधनम्']
PER=['he, she, it','you','I, we']
def NT(code,name,note,group,*ws,only=None):
    sets=[]
    for w in ws:
        st,g,en=w[:3]; t=cells(noun(st,g,w[3]() if len(w)>3 else None)); sets.append([D(st) if len(w)<5 else w[4],{'m':'masculine','f':'feminine','n':'neuter'}[g]+', '+en,t])
    L(code,name,note,group,sets=sets)
ag=lambda d,g,pre=():(lambda:Pratipadika.krdanta(root(d,g,pre),Krt.tfc))
sat=lambda d,g:(lambda:Pratipadika.krdanta(root(d,g),Krt.Satf))
mat=lambda s:(lambda:Pratipadika.taddhitanta(Pratipadika.basic(s),Taddhita.matup))
kind('gnoun','Sanskrit Noun Tables','Noun tables','Eight cases, one, two and many',table='noun')
V1='Stems ending in a vowel'; C1='Stems ending in a consonant'
NT('GC1','-अ, masculine: देवः','The commonest pattern. Learn this table first: many others borrow from it. Cases 3, 4 and 5 share one form for two.',V1,('deva','m','god'),('bAlaka','m','boy'),('nfpa','m','king'),('vfkza','m','tree'))
NT('GC2','-अ, neuter: फलम्','Cases 1 and 2 are always the same in the neuter. From case 3 on, follow देव.',V1,('Pala','n','fruit'),('vana','n','forest'),('mitra','n','friend'),('pustaka','n','book'))
NT('GC3','-आ, feminine: लता','Look for the य sound in cases 3 to 7. The calling form ends in ए.',V1,('latA','f','creeper'),('mAlA','f','garland'),('SAlA','f','hall'),('kaTA','f','story'))
NT('GC4','-इ, masculine: मुनिः','The इ becomes अय् before अः in "many", and ए in the calling form.',V1,('muni','m','sage'),('kavi','m','poet'),('agni','m','fire'))
NT('GC5','-उ, masculine: गुरुः','The same plan as मुनि, with उ, ओ and अव् in place of इ, ए and अय्.',V1,('guru','m','teacher'),('SiSu','m','baby'),('sADu','m','good person'))
NT('GC6','-इ, feminine: मतिः','Cases 4 to 7 allow two forms for "one": one like मुनि and one like नदी.',V1,('mati','f','thought'),('Bakti','f','devotion'),('SAnti','f','peace'))
NT('GC7','-उ, feminine: धेनुः','The partner of मति. Two forms are allowed for "one" in cases 4 to 7.',V1,('Denu','f','cow'),('rajju','f','cord'))
NT('GC8','-इ and -उ, neuter: वारि, मधु','An न् joins the stem before endings that start with a vowel: वारिणा, मधुनी.',V1,('vAri','n','water'),('maDu','n','honey'),('vastu','n','thing'))
NT('GC9','-ई, feminine: नदी','No visarga in case 1. The ई shortens when calling: हे नदि.',V1,('nadI','f','river'),('jananI','f','mother'),('nagarI','f','city'))
NT('GC10','-ऊ, feminine: वधूः','Like नदी, but case 1 keeps its visarga.',V1,('vaDU','f','bride'),('camU','f','army'))
NT('GC11','-ऋ, people who do: कर्ता','Case 1 ends in आ. The long आर् of कर्तारम् marks a doer.',V1,('kartf','m','doer',ag('qukf\\Y',8)),('dAtf','m','giver',ag('qudA\\Y',3)),('netf','m','leader',ag('RI\\Y',1)))
NT('GC12','-ऋ, family: पिता, माता','Family words keep a short अर्: पितरम्, मातरम्. Compare कर्तारम्.',V1,('pitf','m','father'),('BrAtf','m','brother'),('mAtf','f','mother'),('duhitf','f','daughter'))
NT('GC13','-ओ, -औ, -ऐ: गौः, नौः, राः','Only a few words end like this. Before a vowel, ओ becomes अव् and औ becomes आव्.',V1,('go','m','ox, cow'),('nO','f','boat'),('rE','m','wealth'))
NT('GC14','One stem: मरुत्, वाच्','The stem never changes; only its last sound adapts. Before भ्याम् it is voiced: मरुद्भ्याम्.',C1,('marut','m','wind'),('suhfd','m','friend'),('vAc','f','speech'),('parizad','f','assembly'))
NT('GC15','-अस्, neuter: मनः','Before भ् the अस् turns into ओ: मनोभिः. "Many" gets a long आं: मनांसि.',C1,('manas','n','mind'),('payas','n','milk'),('vacas','n','word'))
NT('GC16','-इस् and -उस्, neuter: हविः, धनुः','The स् becomes ष् before a vowel and र् before भ्: धनुषा, धनुर्भिः.',C1,('Danus','n','bow'),('havis','n','offering'),('cakzus','n','eye'))
NT('GC17','Two stems: भगवान्, गच्छन्','A strong stem with न् appears in case 1 and part of case 2. भगवान् has a long आ; गच्छन् does not.',C1,('Bagavat','m','fortunate one',mat('Baga')),('Danavat','m','rich one',mat('Dana')),('gacCat','m','one who is going',sat('ga\\mx~',1)),('paWat','m','one who is reading',sat('paWa~',1)))
NT('GC18','-इन्: हस्ती','Case 1 ends in ई. The न् drops before भ् and सु: हस्तिभिः.',C1,('hastin','m','elephant'),('yogin','m','yogi'),('guRin','m','person of merit'))
NT('GC19','Three stems: राजा, आत्मा, नाम','राजन् has राजान्, राज्ञ् and राज. आत्मन् keeps its अ because it follows two consonants: आत्मना.',C1,('rAjan','m','king'),('Atman','m','self'),('nAman','n','name'),('mUrDan','m','head'))
NT('GC20','Irregular: विद्वान्, पन्थाः','विद्वस् changes to विदुष् before vowels and विद्वद् before भ्. पथिन् has पन्थान्, पथ् and पथि.',C1,('vidvas','m','wise person'),('paTin','m','path'))

kind('gpron','Sanskrit Pronoun Tables','Pronoun tables','I, you, he, who and all',table='noun')
NT('GE1','अहम् and त्वम्','These two have no gender. Short forms such as मे and ते are also used, but never first in a sentence.','Persons',('asmad','m','I, we'),('yuzmad','m','you'))
NT('GE2','सः, सा, तत्: that, he, she, it','The basis of most pronouns. Note स्म in the masculine and स्य in the feminine: तस्मै, तस्यै.','Pointing words',('tad','m','that, he'),('tad','f','that, she'),('tad','n','that, it'))
NT('GE3','एषः, एषा, एतत्: this here','Add ए to the forms of तद्. The स् of सः becomes ष् after ए.','Pointing words',('etad','m','this'),('etad','f','this'),('etad','n','this'))
NT('GE4','अयम्, इयम्, इदम्: this','Three stems mix here: इम, अन and अ. Learn it by rows.','Pointing words',('idam','m','this'),('idam','f','this'),('idam','n','this'))
NT('GE5','असौ, अदः: that far away','Most forms start with अमु or अमी.','Pointing words',('adas','m','that yonder'),('adas','f','that yonder'),('adas','n','that yonder'))
NT('GE6','कः, का, किम्: who, what','Follow तद् with क in place of त. Only किम् is different.','Asking and linking',('kim','m','who'),('kim','f','who'),('kim','n','what'))
NT('GE7','यः, या, यत्: the one who','यद् starts a linked clause; तद् answers it.','Asking and linking',('yad','m','who'),('yad','f','who'),('yad','n','which'))
NT('GE8','सर्वः, अन्यः: all, other','Adjectives that borrow pronoun endings: सर्वे, सर्वस्मै, सर्वेषाम्.','Words that act like pronouns',('sarva','m','all'),('sarva','f','all'),('sarva','n','all'),('anya','m','other'))
NT('GE9','भवान्, भवती: you, politely','Takes a third-person verb: भवान् गच्छति.','Words that act like pronouns',('Bavat','m','you, sir',mat('BU') if 0 else (lambda:Pratipadika.basic('Bavatu~'))),('BavatI','f','you, madam'))
for l in COURSE[-1]['levels']:
    for s in l['sets']:
        s[2]=s[2][:7]                       # no calling forms
P=DhatuPada.Parasmaipada; A=DhatuPada.Atmanepada; LA=Lakara
def VT(code,name,note,group,*vs):
    sets=[]
    for v in vs:
        lab,en,t=v; sets.append([lab,en,cells(t)])
    L(code,name,note,group,sets=sets)
R={'BU':('BU',1),'gam':('ga\\mx~',1),'paW':('paWa~',1),'vad':('vada~',1),'nI':('RI\\Y',1),'pA':('pA\\',1),'dfS':('df\\Si~r',1),'sTA':('zWA\\',1),'laB':('qula\\Ba~\\z',1),'sev':('zevf~\\',1),'mud':('muda~\\',1),'vft':('vftu~\\',1),'div':('divu~',4),'naS':('RaSa~',4),'nft':('nftI~',4),'viS':('vi\\Sa~',6),'liK':('liKa~',6),'tud':('tu\\da~^',6),'cur':('cura~',10),'kaT':('kaTa',10),'cint':('citi~',10),'kf':('qukf\\Y',8),'tan':('tanu~^',8),'Sru':('Sru\\',1),'su':('zu\\Y',5),'Ap':('A\\px~',5),'krI':('qukrI\\Y',9),'jYA':('jYA\\',9),'grah':('graha~^',9),'as':('asa~',2),'i':('i\\R',2),'han':('ha\\na~',2),'yA':('yA\\',2),'brU':('brU\\Y',2),'ruD':('ru\\Di~^r',7),'Buj':('Bu\\ja~',7),'hu':('hu\\',3),'dA':('qudA\\Y',3),'DA':('quDA\\Y',3),'As':('Asa~\\',2),'jan':('janI~\\',4),'man':('ma\\na~\\',4),'vac':('va\\ca~',2),'yuj':('yu\\ji~^r',7),'smf':('smf\\',1),'pac':('qupa\\ca~^z',1),'tyaj':('tya\\ja~',1),'hf':('hf\\Y',1)}
r=lambda k,san=(),pre=():root(*R[k],pre=pre,san=san)
N={'BU':'भू','gam':'गम्','paW':'पठ्','vad':'वद्','nI':'नी','pA':'पा','laB':'लभ्','sev':'सेव्','mud':'मुद्','vft':'वृत्','div':'दिव्','naS':'नश्','nft':'नृत्','viS':'विश्','liK':'लिख्','tud':'तुद्','cur':'चुर्','kaT':'कथ्','cint':'चिन्त्','kf':'कृ','tan':'तन्','Sru':'श्रु','su':'सु','Ap':'आप्','krI':'क्री','jYA':'ज्ञा','grah':'ग्रह्','as':'अस्','i':'इ','han':'हन्','yA':'या','brU':'ब्रू','ruD':'रुध्','Buj':'भुज्','hu':'हु','dA':'दा','DA':'धा','As':'आस्','jan':'जन्','man':'मन्','dfS':'दृश्','sTA':'स्था','vac':'वच्','yuj':'युज्','smf':'स्मृ','pac':'पच्','tyaj':'त्यज्','hf':'हृ'}
M={'BU':'be, become','gam':'go','paW':'read','vad':'speak','nI':'lead','pA':'drink','laB':'get','sev':'serve','mud':'be glad','vft':'exist','div':'shine, play','naS':'perish','nft':'dance','viS':'enter','liK':'write','tud':'strike','cur':'steal','kaT':'tell','cint':'think','kf':'do, make','tan':'stretch','Sru':'hear','su':'press out','Ap':'reach','krI':'buy','jYA':'know','grah':'take','as':'be','i':'go','han':'strike','yA':'go','brU':'say','ruD':'block','Buj':'eat, protect','hu':'offer','dA':'give','DA':'put, hold','As':'sit','jan':'be born','man':'think','dfS':'see','sTA':'stand','vac':'say','yuj':'join','smf':'remember','pac':'cook','tyaj':'give up','hf':'carry'}
T=lambda k,la,pd=P,san=(),pr=Prayoga.Kartari:(N[k],M[k],verb(r(k,san),la,pd,pr))
kind('gverb','Sanskrit Verb Tables','Verb tables','Present, past, command and wish',table='verb')
S4='The four present-stem tenses'; G10='The ten verb classes'; AT='Middle endings (आत्मनेपदम्)'
VT('GG1','लट्: the present','-ति, -सि, -मि for one. The अ grows long before म and व: भवामि.',S4,*[T(k,LA.Lat) for k in('BU','gam','paW','vad','nI','pA')])
VT('GG2','लोट्: commands','गच्छ! go! गच्छतु, let him go. गच्छानि, let me go.',S4,*[T(k,LA.Lot) for k in('BU','gam','paW','vad','nI','pA')])
VT('GG3','लङ्: the ordinary past','Put अ in front and use short endings: अभवत्.',S4,*[T(k,LA.Lan) for k in('BU','gam','paW','vad','nI','pA')])
VT('GG4','विधिलिङ्: should, might','Look for ए after the stem: भवेत्, one should be.',S4,*[T(k,LA.VidhiLin) for k in('BU','gam','paW','vad','nI','pA')])
VT('GG5','लट्: the present','Middle endings: -ते, -से, -ए for one.',AT,*[T(k,LA.Lat,A) for k in('laB','sev','mud','vft')])
VT('GG6','लोट्: commands','लभताम्, let him get. लभस्व, get!',AT,*[T(k,LA.Lot,A) for k in('laB','sev','mud','vft')])
VT('GG7','लङ्: the ordinary past','अलभत, he got. The अ in front is the same as before.',AT,*[T(k,LA.Lan,A) for k in('laB','sev','mud','vft')])
VT('GG8','विधिलिङ्: should, might','लभेत, one should get.',AT,*[T(k,LA.VidhiLin,A) for k in('laB','sev','mud','vft')])
VT('GG9','Classes 1, 4, 6, 10','भू adds अ and strengthens. दिव् adds य. तुद् adds अ only. चुर् adds अय.',G10,*[T(k,LA.Lat) for k in('BU','nft','liK','cur','naS','viS','kaT')])
VT('GG10','Class 2: अस्, इ, हन्, या','Endings join the root directly. The root is strong for "one" and weak elsewhere: अस्ति, सन्ति.',G10,*[T(k,LA.Lat) for k in('as','i','han','yA')])
VT('GG11','Class 2, past: अस्, इ, हन्','आसीत्, he was, is used everywhere. Learn it well.',G10,*[T(k,LA.Lan) for k in('as','i','han','yA')])
VT('GG12','Class 3, doubling: दा, धा, हु','The first sound is doubled: ददाति. "They" ends in -अति, without न्.',G10,*[T(k,LA.Lat) for k in('dA','hu','DA')])
VT('GG13','Classes 5 and 8: श्रु, आप्, कृ','नो is strong and नु is weak: शृणोति, शृणुतः. कृ gives करोति and कुर्वन्ति. श्रु is listed in class 1 but follows class 5.',G10,*[T(k,LA.Lat) for k in('Sru','kf','Ap','tan')])
VT('GG14','Class 7: रुध्, युज्','A न slips inside the root: रु-ण-ध्.',G10,*[T(k,LA.Lat) for k in('yuj','ruD')])
VT('GG15','Class 9: क्री, ज्ञा, ग्रह्','ना is strong, नी is weak, and न् stands before vowels.',G10,*[T(k,LA.Lat) for k in('krI','jYA','grah')])
VT('GG16','कर्मणि: the passive','Add य to the root and use middle endings: गम्यते, it is gone to.','Passive',*[T(k,LA.Lat,None,(),Prayoga.Karmani) for k in('kf','gam','paW','dfS','nI','dA')])
kind('gtense','More Sanskrit Tenses','More tenses','Future, perfect, aorist and more',table='verb')
FU='Future and condition'; PA='Two more past tenses'; WI='Blessing'; DE='Derived verbs'
VT('GH1','लृट्: the simple future','Add स्य or इष्य: दास्यति, गमिष्यति.',FU,*[T(k,LA.Lrt) for k in('gam','BU','dA','paW','kf','pA')])
VT('GH2','लृट् with middle endings','लप्स्यते, will get. सेविष्यते, will serve.',FU,*[T(k,LA.Lrt,A) for k in('laB','sev','mud','jan')])
VT('GH3','लुट्: the distant future','A doer word plus "am": कर्तास्मि, I shall do (not today).',FU,*[T(k,LA.Lut) for k in('kf','dA','gam','BU')])
VT('GH4','लृङ्: if it had been','The future stem with अ in front: अभविष्यत्, would have been.',FU,*[T(k,LA.Lrn) for k in('BU','gam','kf','dA')])
VT('GH5','लिट्: the distant past','The root is doubled: चकार, he did. Used for events the speaker did not see.',PA,*[T(k,LA.Lit) for k in('kf','gam','BU','dA','paW','dfS')])
VT('GH6','लिट् with middle endings','लेभे, he got. The same endings make the passive.',PA,*[T(k,LA.Lit,A) for k in('laB','sev','mud')])
VT('GH7','लुङ्: the recent past','अ in front and its own stems: अभूत्, अगमत्, अदात्.',PA,*[T(k,LA.Lun) for k in('BU','gam','dA','pA','kf')])
VT('GH8','आशीर्लिङ्: blessings','भूयात्, may it be! Used in good wishes.',WI,*[T(k,LA.AshirLin) for k in('BU','dA','gam','kf')])
VT('GH9','Causing: कारयति','Add अय to a strengthened root. करोति, does; कारयति, makes someone do.',DE,*[T(k,LA.Lat,P,[Sanadi.Ric]) for k in('kf','paW','gam','Sru','BU')])
VT('GH10','Wanting: चिकीर्षति','Double the root and add स: wants to do.',DE,*[T(k,LA.Lat,P,[Sanadi.san]) for k in('kf','gam','pA','paW','BU')])
VT('GH11','Again and again: बोभूयते','Double strongly and add य, with middle endings.',DE,*[T(k,LA.Lat,None,[Sanadi.yaN]) for k in('BU','nft','dfS','kf')])
# ---- corrections by hand: places where the engine is wrong, checked against the standard paradigms
def fix(code,i,f):
    l=[l for c in COURSE for l in c['levels'] if l['code']==code][0]; t=l['sets'][i][2]; l['sets'][i][2]=[[f(x,a,b) for b,x in enumerate(r)] for a,r in enumerate(t)]
fix('GC8',0,lambda x,r,c:'वारीणि' if c==2 and r in(0,1,7) else x)
for i in(0,1): fix('GC10',i,lambda x,r,c:x+'ः' if r==0 and c==0 else x)
for i in(0,1,2): fix('GC16',i,lambda x,r,c:re.sub('([ुि])स(?=[ाेिोी]|ः|$)',r'\1ष',x).replace('ूंसि','ूंषि').replace('ींसि','ींषि').replace('सी','षी').split(' / ')[-1])
fix('GE4',2,lambda x,r,c:'इमानि' if c==2 and r<2 else x)
bh=noun('x','m',mat('Baga')()) ; bh=[[x.replace('भगव','भव') for x in r] for r in cells(bh)][:7]
fix('GE9',0,lambda x,r,c:bh[r][c])
vd='विद्वान् विद्वांसौ विद्वांसः|विद्वांसम् विद्वांसौ विदुषः|विदुषा विद्वद्भ्याम् विद्वद्भिः|विदुषे विद्वद्भ्याम् विद्वद्भ्यः|विदुषः विद्वद्भ्याम् विद्वद्भ्यः|विदुषः विदुषोः विदुषाम्|विदुषि विदुषोः विद्वत्सु|विद्वन् विद्वांसौ विद्वांसः'.split('|')
fix('GC20',0,lambda x,r,c:vd[r].split()[c])
for c in COURSE:
    for l in c['levels']:
        if l['code'] in('GC13','GC20','GG10','GG11','GG12','GG13','GG14','GG9') or l['code'][:2]=='GE': l['mix']=1
if __name__=='__main__':
    for c in COURSE:
        for l in c['levels']:
            print('##',l['code'],l['name'])
            for s in l['sets']: print('  ',s[0],s[1][:22],' | '.join(' · '.join(x for x in rr) for rr in s[2]))
