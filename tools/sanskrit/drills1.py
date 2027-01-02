from base import *
kind('gsound','Sanskrit Sounds','Sounds and letters','Vowels, families, syllables, joins')
def X(code,name,note,t,group=None,**o): L(code,name,note,group,items=rows(t) if isinstance(t,str) else t,**o)
VW='Vowels'; CN='Consonants'; WR='Writing'
SL=['short','long']
X('GA1','Short and long vowels','A short vowel (ह्रस्व) lasts one beat. A long vowel (दीर्घ) lasts two. ए, ऐ, ओ and औ are always long.',[[v,SL[0] if v in 'अइउऋऌ' else SL[1],[SL[1] if v in 'अइउऋऌ' else SL[0]],''] for v in 'अ आ इ ई उ ऊ ऋ ॠ ऌ ए ऐ ओ औ'.split()],VW)
X('GA2','Vowel marks','A vowel after a consonant is written as a mark. अ has no mark. Without a vowel, a consonant carries the sign  ् .',[[f'{c}् + {v}',c+m,[c+x for x in w],''] for c,v,m,w in [('क','आ','ा','िी'),('ग','इ','ि','ीे'),('त','ई','ी','िै'),('प','उ','ु','ूृ'),('म','ऊ','ू','ुृ'),('क','ऋ','ृ','ुे'),('न','ए','े','ैि'),('स','ऐ','ै','ेौ'),('ल','ओ','ो','ौे'),('ग','औ','ौ','ोै'),('ह','आ','ा','ोी'),('द','ए','े','ैो'),('भ','ऊ','ू','ुृ'),('व','इ','ि','ीे'),('श','ओ','ो','ौा'),('ध','ऋ','ृ','ुू')]],VW)
PL={'throat (कण्ठः)':'अ आ क ख ग घ ङ ह','palate (तालु)':'इ ई च छ ज झ ञ य श','roof (मूर्धा)':'ऋ ॠ ट ठ ड ढ ण र ष','teeth (दन्ताः)':'ऌ त थ द ध न ल स','lips (ओष्ठौ)':'उ ऊ प फ ब भ म'}
mix=lambda d:[[x,k,[y for y in d if y!=k],''] for i in range(9) for k,v in d.items() for x in v.split()[i:i+1]]
X('GA3','Where is it made?','Say the sound slowly. Where does your mouth close or narrow: throat, palate, roof, teeth or lips?',mix(PL),CN)
X('GA4','Five kinds of sound','Stops (स्पर्शाः) block the air. Nasals hum through the nose. य र ल व are between vowels and consonants. श ष स ह are breathy.',mix({'stop':'क ग च ज ट ड त द प','nasal':'ङ ञ ण न म','semivowel':'य र ल व','breathy sound':'श ष स ह'}),CN)
X('GA5','Voice','Touch your throat. Voiced sounds (घोष) buzz: ग, ज, ड. Unvoiced sounds (अघोष) do not: क, च, ट.',mix({'voiced':'ग घ ङ ज झ ड द ब म','unvoiced':'क ख च छ ट त प श स'}),CN)
X('GA6','Breath','Hold a hand before your mouth. Sounds with breath (महाप्राण) push air: ख, घ. Sounds without (अल्पप्राण) hardly do: क, ग.',mix({'little breath':'क ग च ज ट ड त द प','much breath':'ख घ छ झ ठ ढ थ ध फ'}),CN)
X('GA7','The sound of anusvara','Before a stop, the dot above a letter (anusvara) usually sounds like the nasal of that stop\'s family.','''गंगा|ङ्|ञ्;न्|Ganges
चंचल|ञ्|ङ्;म्|restless
कंठ|ण्|न्;ङ्|throat
दंत|न्|ण्;म्|tooth
चंपक|म्|न्;ङ्|a flower
शंख|ङ्|म्;ण्|conch
पंच|ञ्|न्;ण्|five
दंड|ण्|ञ्;म्|stick
चंदन|न्|ञ्;ङ्|sandalwood
लंबते|म्|ङ्;ण्|it hangs''',CN)
X('GA8','Joined letters','When consonants meet with no vowel between them, they are written together.',[[f'{a}् + {b}',f'{a}्{b}',w.split(),''] for a,b,w in [('क','ष','क्श ख्य'),('ज','ञ','ञ्ज ग्य'),('त','र','त्त द्र'),('श','र','श्व स्र'),('द','य','ध्य द्व'),('द','ध','ध्द द्द'),('ह','म','म्ह ह्न'),('ष','ट','ष्ठ स्ट'),('क','त','त्क क्र'),('स','त','त्स स्थ'),('न','त','त्न न्द'),('प','र','र्प प्ल'),('र','क','क्र र्ख'),('ङ','ग','ग्न ङ्क'),('च','छ','च्च छ्छ'),('ह','न','न्ह ह्म')]],WR)
# sounds of a word
VS='अआइईउऊऋएऐओऔ'; MK=dict(zip('ािीुूृेैोौ','आइईउऊऋएऐओऔ'))
def sounds(w):
    o=[]
    for i,ch in enumerate(w):
        if '\u0915'<=ch<='\u0939':
            o.append(ch+'्'); n=w[i+1:i+2]
            if n in MK: o.append(MK[n])
            elif n!='्': o.append('अ')
        elif ch in MK or ch=='्': pass
        elif ch in 'ंः': o.append('अ'+ch if 0 else ch)
        else: o.append(ch)
    return o
def brk(w,en):
    s=sounds(w); a=' + '.join(s); b=[x for x in s]; 
    k=[i for i,x in enumerate(s) if x=='अ']; w1=' + '.join(x for i,x in enumerate(s) if i!=(k[-1] if k else 1)); sw=s[:]; sw[0],sw[1]=sw[1],sw[0]
    return [w,a,[w1,' + '.join(sw)],en]
X('GA9','Take a word apart','Every consonant without the sign  ्  holds a vowel. Find the hidden अ.',[brk(*x.split('=')) for x in 'राम=Rama|फल=fruit|जल=water|नदी=river|गुरु=teacher|लता=creeper|कवि=poet|देव=god|मति=thought|वन=forest|कृपा=kindness|चन्द्र=moon|पुत्र=son|सेना=army'.split('|')],WR)
def syl(w):
    o=[];i=0
    for m in re.finditer('(?:[क-ह]्)*(?:[क-ह][ािीुूृेैोौ]?|[अ-औ])[ंः]?(?:[क-ह]्(?![क-ह]))?',w): o.append(m[0])
    return o
def heavy(s,i):
    x=s[i]
    return bool(re.search('[ाीूेैोौंःआईऊएऐओऔ]|्$',x)) or (i+1<len(s) and bool(re.match('[क-ह]्[क-ह]',s[i+1])))
it=[]
for x in 'सीता=Sita|कमल=lotus|पुत्र=son|नगर=town|देवः=god|सत्य=truth|भारत=India|विद्या=knowledge|मनः=mind|अग्नि=fire|पुस्तक=book|संगीत=music|वसति=he lives|धर्म=duty|जननी=mother|रक्षति=he protects'.split('|'):
    w,en=x.split('='); s=syl(w); assert ''.join(s)==w,(w,s)
    for i in range(min(2,len(s))): it.append([f'{s[i]} in {w}','heavy (गुरु)' if heavy(s,i) else 'light (लघु)',['light (लघु)' if heavy(s,i) else 'heavy (गुरु)'],en])
X('GA10','Light and heavy syllables','A syllable is heavy if its vowel is long, if anusvara or visarga follows, or if two consonants follow. All others are light.',it,'Syllables')
X('GA11','Roman letters','Scholars write Sanskrit in Roman letters with marks. A line means a long vowel; a dot below means the tongue curls back.','''आ|ā|a;ī
ई|ī|i;ū
ऋ|ṛ|r;ṝ
ऐ|ai|e;āi
श|śa|ṣa;sa
ष|ṣa|śa;sa
ट|ṭa|ta;ḍa
ठ|ṭha|tha;ṭa
ड|ḍa|da;ṭa
ण|ṇa|na;ña
ञ|ña|ṇa;ṅa
ङ|ṅa|ña;na
च|ca|cha;ka
छ|cha|ca;ja
अं|aṃ|am;aḥ
अः|aḥ|ah;aṃ
कृष्णः|kṛṣṇaḥ|kriśnaḥ;kṛśnaḥ
ज्ञानम्|jñānam|gyānam;jnanam''',WR)

kind('gsandhi','Sandhi','Sandhi','How sounds change where words meet')
S1='Vowels'; S2='Visarga'; S3='Consonants'; S4='Inside a word'
X('GB1','Same vowels: दीर्घ','Two like vowels, short or long, become one long vowel.','''विद्या + आलयः|विद्यालयः|विद्यालायः;विद्येलयः|school
हिम + आलयः|हिमालयः|हिमलयः;हिमेलयः|home of snow
देव + आलयः|देवालयः|देवलयः;देवैलयः|temple
रवि + इन्द्रः|रवीन्द्रः|रविन्द्रः;रव्यिन्द्रः|lord of the sun
गिरि + ईशः|गिरीशः|गिरिशः;गिर्येशः|lord of the mountain
गुरु + उपदेशः|गुरूपदेशः|गुरुपदेशः;गुर्वुपदेशः|teacher's advice
नदी + ईशः|नदीशः|नदिशः;नद्येशः|lord of rivers
सूर्य + अस्तः|सूर्यास्तः|सूर्यस्तः;सूर्येस्तः|sunset
तत्र + अपि|तत्रापि|तत्रपि;तत्रेपि|even there
भानु + उदयः|भानूदयः|भानुदयः;भान्वुदयः|sunrise''',S1)
X('GB2','गुण: ए, ओ, अर्','अ or आ meets a different vowel: with इ or ई it makes ए, with उ or ऊ it makes ओ, with ऋ it makes अर्.','''गण + ईशः|गणेशः|गणीशः;गणैशः|Ganesha
सूर्य + उदयः|सूर्योदयः|सूर्यूदयः;सूर्यौदयः|sunrise
महा + ऋषिः|महर्षिः|महाऋषिः;महार्षिः|great sage
देव + इन्द्रः|देवेन्द्रः|देवीन्द्रः;देवैन्द्रः|king of gods
पर + उपकारः|परोपकारः|परूपकारः;परौपकारः|helping others
महा + ईशः|महेशः|महीशः;महैशः|great lord
न + इति|नेति|नैति;नीति|not so
महा + उत्सवः|महोत्सवः|महूत्सवः;महौत्सवः|great festival
राजा + इव|राजेव|राजैव;राजीव|like a king
सप्त + ऋषयः|सप्तर्षयः|सप्तार्षयः;सप्तोषयः|seven sages''',S1)
X('GB3','वृद्धि: ऐ, औ','अ or आ with ए or ऐ makes ऐ. With ओ or औ it makes औ.','''एक + एकम्|एकैकम्|एकेकम्;एकायेकम्|one by one
सदा + एव|सदैव|सदेव;सदाव|always
तथा + एव|तथैव|तथेव;तथाव|just so
महा + ऐश्वर्यम्|महैश्वर्यम्|महेश्वर्यम्;महाश्वर्यम्|great power
जल + ओघः|जलौघः|जलोघः;जलाघः|flood of water
महा + औषधम्|महौषधम्|महोषधम्;महाषधम्|great medicine
च + एव|चैव|चेव;चाव|and indeed
न + एतत्|नैतत्|नेतत्;नातत्|not this
वन + ओषधिः|वनौषधिः|वनोषधिः;वनाषधिः|forest herb''',S1)
X('GB4','यण्: य्, व्, र्','इ, उ or ऋ before a different vowel turns into य्, व् or र्.','''यदि + अपि|यद्यपि|यदीपि;यदेपि|even if
इति + आदि|इत्यादि|इतीदि;इतेदि|and so on
प्रति + एकम्|प्रत्येकम्|प्रतीकम्;प्रतैकम्|each one
सु + आगतम्|स्वागतम्|सूगतम्;सोगतम्|welcome
अनु + एषणम्|अन्वेषणम्|अनूषणम्;अनोषणम्|searching
नदी + अत्र|नद्यत्र|नदीत्र;नदेत्र|the river here
मधु + अरिः|मध्वरिः|मधूरिः;मधोरिः|Madhu's foe
पितृ + आज्ञा|पित्राज्ञा|पितराज्ञा;पितॄज्ञा|father's order
अति + उत्तमम्|अत्युत्तमम्|अतीत्तमम्;अतोत्तमम्|very good''',S1)
X('GB5','ए, ओ, ऐ, औ before a vowel','Inside a word: ए, ओ, ऐ, औ become अय्, अव्, आय्, आव्. After a word-final ए or ओ, an अ is swallowed and ऽ is written.','''ने + अनम्|नयनम्|नेनम्;नैनम्|eye
भो + अनम्|भवनम्|भोनम्;भौनम्|house
नै + अकः|नायकः|नैकः;नयकः|leader
पौ + अकः|पावकः|पौकः;पवकः|fire
पो + इत्रम्|पवित्रम्|पोत्रम्;पावित्रम्|pure thing
वने + अत्र|वनेऽत्र|वनयत्र;वनात्र|here in the forest
हरे + अव|हरेऽव|हरयव;हराव|Hari, protect!
सर्वे + अपि|सर्वेऽपि|सर्वयपि;सर्वापि|all of them too
गुरो + अत्र|गुरोऽत्र|गुरवत्र;गुरात्र|teacher, here''',S1)
X('GB6','अः becomes ओ','Before a voiced consonant, अः becomes ओ. Before अ it also becomes ओ, and ऽ stands for the lost अ.','''रामः + गच्छति|रामो गच्छति|रामर्गच्छति;राम गच्छति|Rama goes
बालकः + वदति|बालको वदति|बालकर्वदति;बालकश्वदति|the boy speaks
कः + अयम्|कोऽयम्|करयम्;क अयम्|who is this?
मनः + रथः|मनोरथः|मनस्रथः;मन रथः|a wish
सिंहः + धावति|सिंहो धावति|सिंहस्धावति;सिंह धावति|the lion runs
नमः + नमः|नमो नमः|नमस् नमः;नम नमः|salutations
शिवः + अहम्|शिवोऽहम्|शिव अहम्;शिवरहम्|I am Shiva
यशः + दा|यशोदा|यशर्दा;यशस्दा|giver of fame
देवः + जयति|देवो जयति|देवश्जयति;देव जयति|the god wins''',S2)
X('GB7','ः becomes र्','After any vowel except अ or आ, visarga (ः) becomes र् before a vowel or a voiced consonant. Before र it drops, and the vowel before it grows long.','''मुनिः + अयम्|मुनिरयम्|मुनियम्;मुनिश्यम्|this is a sage
गुरुः + वदति|गुरुर्वदति|गुरोवदति;गुरु वदति|the teacher speaks
हरिः + गच्छति|हरिर्गच्छति|हरो गच्छति;हरि गच्छति|Hari goes
धेनुः + इयम्|धेनुरियम्|धेन्वियम्;धेनु इयम्|this is a cow
दुः + गतिः|दुर्गतिः|दुस्गतिः;दोगतिः|bad state
निः + धनः|निर्धनः|निष्धनः;नोधनः|without wealth
कविः + आगच्छति|कविरागच्छति|कव्यागच्छति;कवि आगच्छति|the poet comes
निः + रोगः|नीरोगः|निर्रोगः;निरोगः|free of illness
रवेः + उदयः|रवेरुदयः|रव उदयः;रवेशुदयः|the sun's rising''',S2)
X('GB8','ः becomes श्, ष् or स्','Before च or छ it is श्, before ट or ठ it is ष्, and before त or थ it is स्.','''रामः + च|रामश्च|रामो च;रामस्च|and Rama
नमः + ते|नमस्ते|नमो ते;नमश्ते|a bow to you
कः + चित्|कश्चित्|कस्चित्;को चित्|someone
धनुः + टङ्कारः|धनुष्टङ्कारः|धनुस्टङ्कारः;धनुश्टङ्कारः|twang of a bow
इतः + ततः|इतस्ततः|इतो ततः;इतश्ततः|here and there
निः + चयः|निश्चयः|निस्चयः;निर्चयः|certainty
बालः + चलति|बालश्चलति|बालो चलति;बालस्चलति|the boy moves
मनः + तापः|मनस्तापः|मनश्तापः;मनोतापः|heartache
निः + छलः|निश्छलः|निस्छलः;निर्छलः|without deceit''',S2)
X('GB9','When ः disappears','आः drops ः before any voiced sound. अः drops it before vowels other than अ. सः and एषः drop it before every consonant.','''बालाः + गच्छन्ति|बाला गच्छन्ति|बालो गच्छन्ति;बालार्गच्छन्ति|the boys go
देवाः + अत्र|देवा अत्र|देवोऽत्र;देवारत्र|the gods are here
रामः + आगच्छति|राम आगच्छति|रामो आगच्छति;रामरागच्छति|Rama comes
सः + पठति|स पठति|सो पठति;सस्पठति|he reads
एषः + बालकः|एष बालकः|एषो बालकः;एषर्बालकः|this boy
सूर्यः + उदेति|सूर्य उदेति|सूर्यो उदेति;सूर्यरुदेति|the sun rises
सः + गच्छति|स गच्छति|सो गच्छति;सर्गच्छति|he goes
अश्वाः + धावन्ति|अश्वा धावन्ति|अश्वो धावन्ति;अश्वास्धावन्ति|the horses run''',S2)
X('GB10','Stops take on voice','क्, ट्, त् and प् at the end of a word become ग्, ड्, द् and ब् before a vowel or a voiced consonant.','''वाक् + ईशः|वागीशः|वाकीशः;वाङीशः|lord of speech
जगत् + ईशः|जगदीशः|जगतीशः;जगनीशः|lord of the world
दिक् + गजः|दिग्गजः|दिक्गजः;दिङ्गजः|elephant of the quarter
सत् + आचारः|सदाचारः|सताचारः;सनाचारः|good conduct
षट् + आननः|षडाननः|षटाननः;षणाननः|six-faced
तत् + गच्छति|तद्गच्छति|तत्गच्छति;तन्गच्छति|that goes
अप् + जः|अब्जः|अप्जः;अम्जः|born in water
तत् + एव|तदेव|ततेव;तनेव|just that
सत् + गतिः|सद्गतिः|सत्गतिः;सन्गतिः|good path''',S3)
X('GB11','त् before च, ज, ट, ड, ल, श, ह','त् copies the next sound: च्, ज्, ट्, ड् or ल्. With श it gives च्छ. With ह it gives द्ध.','''सत् + चित्|सच्चित्|सत्चित्;सद्चित्|being and mind
सत् + जनः|सज्जनः|सद्जनः;सच्जनः|good person
उत् + लासः|उल्लासः|उद्लासः;उन्लासः|joy
तत् + श्रुत्वा|तच्छ्रुत्वा|तत्श्रुत्वा;तद्श्रुत्वा|having heard that
उत् + हारः|उद्धारः|उत्हारः;उथारः|lifting up
तत् + टीका|तट्टीका|तत्टीका;तड्टीका|its commentary
उत् + डयनम्|उड्डयनम्|उद्डयनम्;उट्डयनम्|flying
जगत् + जननी|जगज्जननी|जगद्जननी;जगच्जननी|mother of the world
तत् + लीनः|तल्लीनः|तद्लीनः;तन्लीनः|absorbed in that
उत् + चारणम्|उच्चारणम्|उद्चारणम्;उत्चारणम्|pronunciation''',S3)
X('GB12','Nasals: न् and म्','A stop before न or म usually becomes its own nasal. म् becomes anusvara, the dot, before a consonant. न् before च or त adds श् or स्.','''जगत् + नाथः|जगन्नाथः|जगत्नाथः;जगम्नाथः|lord of the world
वाक् + मयम्|वाङ्मयम्|वाक्मयम्;वान्मयम्|made of speech
षट् + मासाः|षण्मासाः|षट्मासाः;षन्मासाः|six months
सत् + मार्गः|सन्मार्गः|सत्मार्गः;सम्मार्गः|good path
चित् + मयः|चिन्मयः|चित्मयः;चिम्मयः|made of mind
वनम् + गच्छति|वनं गच्छति|वनङ गच्छति;वनो गच्छति|goes to the forest
सत्यम् + वद|सत्यं वद|सत्य वद;सत्यो वद|speak the truth
तान् + तान्|तांस्तान्|तान्तान्;ताश्तान्|them, each one
कस्मिन् + चित्|कस्मिंश्चित्|कस्मिन्चित्;कस्मिञ्चित्|in some
तान् + लोकान्|ताँल्लोकान्|तान्लोकान्;ताल्लोकान्|those worlds''',S3)
X('GB13','Inside a word: न becomes ण','After ऋ, र or ष in the same word, न becomes ण. Vowels, क or प sounds, य, व and ह do not block it. Others, such as त and स, do. A न at the very end stays: रामान्.','''रामे + न|रामेण|रामेन;रामेम|by Rama
बालके + न|बालकेन|बालकेण;बालकेम|by the boy
नरे + न|नरेण|नरेन;नरेम|by the man
पुष्पा + नि|पुष्पाणि|पुष्पानि;पुष्पाषि|flowers
फला + नि|फलानि|फलाणि;फलाषि|fruits
वृक्षे + न|वृक्षेण|वृक्षेन;वृक्षेम|by the tree
गुरु + ना|गुरुणा|गुरुना;गुरुसा|by the teacher
पुत्रे + न|पुत्रेण|पुत्रेन;पुत्रेम|by the son
अर्जुने + न|अर्जुनेन|अर्जुनेण;अर्जुणेण|by Arjuna
कृष्णे + न|कृष्णेन|कृष्णेण;कृश्णेन|by Krishna''',S4)
X('GB14','Inside a word: स becomes ष','After any vowel but अ or आ, and after क् or र्, the स of an ending becomes ष.','''देवे + सु|देवेषु|देवेसु;देवेशु|among gods
लता + सु|लतासु|लताषु;लताशु|among creepers
मुनि + सु|मुनिषु|मुनिसु;मुनिशु|among sages
वाक् + सु|वाक्षु|वाक्सु;वाग्षु|in words
नदी + सु|नदीषु|नदीसु;नदीशु|in rivers
गुरु + सु|गुरुषु|गुरुसु;गुरुशु|among teachers
करो + सि|करोषि|करोसि;करोशि|you do
पठ + सि|पठसि|पठषि;पठशि|you read
भ्रातृ + सु|भ्रातृषु|भ्रातृसु;भ्रातृशु|among brothers''',S4)
X('GB15','Undo the sandhi','Read the joined form and find the two words inside it.','''विद्यालयः|विद्या + आलयः|विद्य + लयः;विद्या + लयः|school
सूर्योदयः|सूर्य + उदयः|सूर्यो + दयः;सूर्य + ओदयः|sunrise
सदैव|सदा + एव|सद + ऐव;सदै + व|always
इत्यादि|इति + आदि|इत्य + आदि;इती + दि|and so on
कोऽपि|कः + अपि|क + उपि;का + अपि|someone
रामश्च|रामः + च|रामा + च;राम + श्च|and Rama
सज्जनः|सत् + जनः|सज् + अजनः;स + जनः|good person
जगन्नाथः|जगत् + नाथः|जग + नाथः;जगन् + अथः|lord of the world
महर्षिः|महा + ऋषिः|महर् + षिः;मह + अर्षिः|great sage
मुनिरयम्|मुनिः + अयम्|मुनि + रयम्;मुने + अयम्|this is a sage
नमस्ते|नमः + ते|नम + स्ते;नमो + ते|a bow to you
स्वागतम्|सु + आगतम्|स्व + आगतम्;स्वा + गतम्|welcome''','Review')
if __name__=='__main__':
    for c in COURSE:
        for l in c['levels']:
            q=[(i[0]) for i in l['items']]; assert len(q)==len(set(q)),(l['code'],q)
            for i in l['items']: assert i[1] not in i[2] and i[2],(l['code'],i)
            print(l['code'],len(q))
    print([l['items'] for l in COURSE[0]['levels'] if l['code']=='GA10'])
    print([i[:2] for l in COURSE[0]['levels'] if l['code']=='GA9' for i in l['items']][:4])
