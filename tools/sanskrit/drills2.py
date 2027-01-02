from drills1 import X,rows,sounds
from base import *
from tables import r as RT, N as RN, M as RM, P, A, LA
def auto(t,n=2):           # [q,a,gloss]: wrong answers come from the other answers of the lesson
    R=[[x.strip() for x in l.split('|')] for l in t.strip().split('\n')]; A_=list(dict.fromkeys(x[1] for x in R)); o=[]
    for i,x in enumerate(R):
        k=A_.index(x[1]); w=[A_[(k+d)%len(A_)] for d in(1,2,3)]; w=[y for y in dict.fromkeys(w) if y!=x[1]][:n]; o.append([x[0],x[1],w,x[2] if len(x)>2 else ''])
    return o
# ---------------- cases
kind('gcase','Sanskrit Cases in Use','Using the cases','Which ending fits the sentence?')
NS={}
def nn(st,g,n=0):
    k=(st,g)
    if k not in NS: NS[k]=cells(noun(Y(st),g))
    return [NS[k][c][n] for c in range(8)]
def C(code,name,note,t,grp):   # sentence | stem g num | case | wrong cases | English
    o=[]
    for l in t.strip().split('\n'):
        q,sg,c,w,en=[x.strip() for x in l.split('|')]; p=sg.split(); f=nn(p[0],p[1],int(p[2])-1 if len(p)>2 else 0)
        a=f[int(c)-1]; W=list(dict.fromkeys(f[int(x)-1] for x in w.split())); assert a not in W and len(W)==2,(q,a,W); o.append([q+' ।',a,W,f'{en} ({p[0]})'])
    X(code,name,note,o,grp)
G1='One case at a time'; G2='Mixed'
C('GD1','Case 1: the doer','प्रथमा names who or what the verb is about.','''____ पठति|बालक m|1|2 3|The boy reads.
____ धावति|अश्व m|1|3 4|The horse runs.
____ पतति|फल n|1|3 4|The fruit falls.
____ गायति|कन्या f|1|2 3|The girl sings.
____ वहति|नदी f|1|2 3|The river flows.
____ पठन्ति|बालक m 3|1|2 3|The boys read.
____ पतन्ति|फल n 3|1|3 4|The fruits fall.
____ गर्जति|सिंह m|1|2 6|The lion roars.
____ वदति|गुरु m|1|2 3|The teacher speaks.
____ हसति|मुनि m|1|2 4|The sage laughs.''',G1)
C('GD2','Case 2: the goal','द्वितीया marks what the action reaches: what is eaten, seen, read, or gone to.','''बालकः ____ खादति|फल n|2|3 5|The boy eats a fruit.
रामः ____ गच्छति|वन n|2|3 6|Rama goes to the forest.
छात्रः ____ पठति|पुस्तक n|2|4 6|The student reads a book.
भक्तः ____ नमति|देव m|2|3 5|The devotee bows to the god.
सीता ____ पश्यति|चन्द्र m|2|3 4|Sita sees the moon.
अहम् ____ पिबामि|जल n|2|4 7|I drink water.
शिष्याः ____ सेवन्ते|गुरु m|2|3 5|The pupils serve the teacher.
माता ____ वदति|कथा f|2|4 7|Mother tells a story.
कविः ____ लिखति|पत्र n|2|4 6|The poet writes a letter.
वानरः ____ आरोहति|वृक्ष m|2|4 6|The monkey climbs the tree.''',G1)
C('GD3','Case 3: with, by','तृतीया marks the tool, and with सह it marks company.','''सः ____ लिखति|लेखनी f|3|1 2|He writes with a pen.
रामः ____ सह गच्छति|सीता f|3|1 2|Rama goes with Sita.
वयम् ____ पश्यामः|नेत्र n 2|3|1 6|We see with two eyes.
बालः ____ क्रीडति|कन्दुक m|3|1 2|The boy plays with a ball.
माता ____ पचति|अग्नि m|3|1 2|Mother cooks with fire.
सः ____ वनम् अगच्छत्|मार्ग m|3|1 4|He went to the forest by the road.
____ विना न जीवामः|जल n|3|4 6|Without water we do not live.
पुत्रः ____ सह वसति|पितृ m|3|1 4|The son lives with his father.
छात्रः ____ सह आगच्छति|मित्र n|3|4 6|The student comes with a friend.''',G1)
C('GD4','Case 4: for','चतुर्थी marks the one who receives or benefits. It is used with दा and with नमः.','''राजा ____ धनम् ददाति|ब्राह्मण m|4|1 2|The king gives wealth to the priest.
____ नमः|शिव m|4|2 3|A bow to Shiva.
माता ____ दुग्धम् यच्छति|शिशु m|4|1 2|Mother gives milk to the baby.
____ नमः|गुरु m|4|1 2|A bow to the teacher.
बालकः ____ पुष्पम् यच्छति|जननी f|4|1 2|The boy gives a flower to his mother.
सः ____ यतते|ज्ञान n|4|1 6|He strives for knowledge.
____ मोदकम् रोचते|बालक m|4|1 2|The boy likes the sweet.
____ नमः|सरस्वती f|4|1 2|A bow to Sarasvati.
नृपः ____ अन्नम् ददाति|मुनि m|4|1 2|The king gives food to the sage.''',G1)
C('GD5','Case 5: from','पञ्चमी marks the starting point, the source, and what one fears.','''फलम् ____ पतति|वृक्ष m|5|2 3|The fruit falls from the tree.
सः ____ आगच्छति|ग्राम m|5|3 6|He comes from the village.
गङ्गा ____ प्रभवति|हिमालय m|5|2 3|The Ganga rises from the Himalaya.
मृगः ____ बिभेति|सिंह m|5|2 3|The deer fears the lion.
छात्रः ____ पठति|गुरु m|5|3 4|The student learns from the teacher.
जलम् ____ आनयामि|कूप m|5|3 6|I bring water from the well.
पत्राणि ____ पतन्ति|लता f|5|1 3|Leaves fall from the creeper.
अश्वः ____ धावति|नगर n|5|3 6|The horse runs from the town.
ज्ञानम् ____ श्रेष्ठम्|धन n|5|3 4|Knowledge is better than wealth.''',G1)
C('GD6','Case 6: of','षष्ठी links one noun to another: whose, or of what.','''दशरथः ____ पिता|राम m|6|2 3|Dasharatha is the father of Rama.
इदम् ____ गृहम्|मुनि m|6|2 3|This is the sage's house.
____ जलम् शीतलम्|नदी f|6|2 3|The water of the river is cool.
____ पुत्रः आगच्छति|राजन् m|6|2 3|The king's son comes.
____ पत्राणि पतन्ति|वृक्ष m|6|2 3|The leaves of the tree fall.
____ भाषा मधुरा|संस्कृत n|6|3 5|The language of Sanskrit is sweet.
एतत् ____ पुस्तकम्|बालिका f|6|2 3|This is the girl's book.
____ राजा सिंहः|वन n|6|3 4|The lion is king of the forest.
____ वचनम् सत्यम्|गुरु m|6|2 3|The teacher's word is true.
____ स्नेहः महान्|मातृ f|6|1 2|A mother's love is great.''',G1)
C('GD7','Case 7: in, on, at','सप्तमी marks the place or the time.','''मत्स्याः ____ वसन्ति|जल n|7|3 4|Fish live in water.
खगाः ____ सन्ति|वृक्ष m|7|2 4|The birds are in the tree.
सिंहः ____ वसति|वन n|7|3 4|The lion lives in the forest.
बालकाः ____ पठन्ति|विद्यालय m|7|2 3|The boys read at school.
नौका ____ चलति|नदी f|7|1 2|The boat moves on the river.
____ पुष्पाणि सन्ति|लता f|7|1 2|There are flowers on the creeper.
सूर्यः ____ उदेति|प्रभात n|7|3 5|The sun rises at dawn.
____ भक्तिः अस्तु|गुरु m|7|1 3|Let there be devotion to the teacher.
____ जलम् अस्ति|घट m|7|2 3|There is water in the pot.''',G1)
C('GD8','Case 8: calling','सम्बोधनम् is used to call someone. हे may come first.','''हे ____ , अत्र आगच्छ|बालक m|8|1 2|Boy, come here!
हे ____ , फलम् खाद|सीता f|8|1 2|Sita, eat the fruit!
हे ____ , नमः ते|मुनि m|8|1 3|Sage, a bow to you!
हे ____ , पाठम् वद|गुरु m|8|1 3|Teacher, tell the lesson!
हे ____ , कुत्र गच्छसि|मित्र n|8|1 3|Friend, where are you going?
हे ____ , माम् पश्य|जननी f|8|1 2|Mother, look at me!
हे ____ , रक्ष माम्|राजन् m|8|1 2|King, protect me!
हे ____ , जलम् देहि|पितृ m|8|1 2|Father, give water!
हे ____ , मधुरम् गाय|कन्या f|8|1 2|Girl, sing sweetly!''',G1)
C('GD9','All the cases','Ask: who, whom, with what, for whom, from where, whose, where?','''बालकः ____ जलम् पिबति|चषक m|5|1 4|The boy drinks water from a cup.
रामः ____ रावणम् हन्ति|बाण m|3|1 2|Rama kills Ravana with an arrow.
____ नमः|गणेश m|4|1 2|A bow to Ganesha.
वानराः ____ वसन्ति|वृक्ष m 3|7|1 2|Monkeys live in trees.
इदम् ____ पुस्तकम्|छात्र m|6|2 3|This is the student's book.
छात्राः ____ पठन्ति|श्लोक m 3|2|3 4|The students read verses.
माता ____ मोदकम् यच्छति|पुत्र m|4|2 1|Mother gives a sweet to her son.
सैनिकः ____ पतति|अश्व m|5|2 3|The soldier falls from the horse.
अहम् ____ सह क्रीडामि|मित्र n 3|3|1 6|I play with friends.
हंसाः ____ तरन्ति|जल n|7|4 6|Swans swim in the water.
____ जलम् मधुरम्|नारिकेल n|6|3 4|The water of a coconut is sweet.''',G2)
C('GD10','Words that ask for a case','Some small words always take one case: अलम् and सह take 3, नमः takes 4, उभयतः and प्रति take 2, उपरि and अधः take 6.','''अलम् ____|विवाद m|3|1 2|Enough of quarrelling!
____ उभयतः वृक्षाः सन्ति|मार्ग m|2|1 3|Trees are on both sides of the road.
____ उपरि खगः अस्ति|गृह n|6|3 4|A bird is on top of the house.
____ अधः बालकः तिष्ठति|वृक्ष m|6|2 3|The boy stands below the tree.
सः ____ प्रति गच्छति|नगर n|2|3 4|He goes towards the town.
____ सह न वद|दुर्जन m|3|1 2|Do not talk with a bad person.
____ बहिः उद्यानम् अस्ति|ग्राम m|5|2 3|Outside the village there is a garden.
____ पुरतः आम्रः अस्ति|गृह n|6|2 3|In front of the house is a mango tree.
____ स्वस्ति|प्रजा f 3|4|1 3|May all be well for the people.
____ परितः जलम् अस्ति|द्वीप m|2|1 3|There is water all around the island.''',G2)
# ---------------- pronouns in use
kind('guse','Sanskrit Pronouns in Use','Using pronouns','Short forms, questions, linked clauses')
X('GF1','Short forms','मा, त्वा, मे, ते, नः and वः are short and light. They never start a sentence.','''मे (= ?)|मम / मह्यम्|माम्;मया|of me, for me
ते (= ?)|तव / तुभ्यम्|त्वाम्;त्वया|of you, for you
मा (= ?)|माम्|मम;मया|me
त्वा (= ?)|त्वाम्|तव;त्वया|you
नः (= ?)|अस्माकम्|वयम्;अस्माभिः|of us (also: us, for us)
वः (= ?)|युष्माकम्|यूयम्;युष्माभिः|of you all (also: you all, for you all)
नौ (= ?)|आवयोः|अस्माकम्;मम|of us two (also: us two, for us two)
वाम् (= ?)|युवयोः|युष्माकम्;तव|of you two (also: you two, for you two)''')
X('GF2','Asking questions','Most question words begin with क्. The answer usually takes the same case as the question word.',auto('''____ गच्छति ? रामः गच्छति ।|कः|Who goes?
____ पठति ? सीता पठति ।|का|Who reads? (a girl)
सः ____ खादति ? फलम् ।|किम्|What does he eat?
सः ____ वसति ? वने ।|कुत्र|Where does he live?
त्वम् ____ आगच्छसि ? श्वः ।|कदा|When do you come?
सः ____ आगच्छति ? ग्रामात् ।|कुतः|Where does he come from?
त्वम् ____ असि ? कुशली अस्मि ।|कथम्|How are you?
अत्र ____ बालकाः सन्ति ? दश ।|कति|How many boys are here?
त्वम् ____ पठसि ? ज्ञानाय ।|किमर्थम्|What do you study for?
एतत् ____ पुस्तकम् ? रामस्य ।|कस्य|Whose book is this?'''))
X('GF3','Linked pairs','A word with य opens the clause and a word with त answers it: यत्र ... तत्र, where ... there.',auto('''यत्र धूमः ____ अग्निः ।|तत्र|Where there is smoke, there is fire.
यदा सूर्यः उदेति ____ पद्मम् विकसति ।|तदा|When the sun rises, the lotus opens.
यथा राजा ____ प्रजा ।|तथा|As the king, so the people.
यः पठति ____ जानाति ।|सः|He who reads, knows.
या गायति ____ मम भगिनी ।|सा|She who sings is my sister.
यत् रोचते ____ खाद ।|तत्|Eat what you like.
यदि वृष्टिः भवति ____ न गच्छामि ।|तर्हि|If it rains, I do not go.
यावत् जीवामि ____ पठामि ।|तावत्|As long as I live, I study.
ये परिश्रमम् कुर्वन्ति ____ सफलाः भवन्ति ।|ते|Those who work hard succeed.'''))
X('GF4','How near is it?','इदम् is near, एतद् is very near, अदस् is far, and तद् is out of sight.',auto('''अयम्|near|this
एषः|very near|this, right here
असौ|far off|that, over there
सः|out of sight|that, he
इयम्|near|this (feminine)
एषा|very near|this, right here (feminine)
अमी|far off|those, over there
ते|out of sight|those, they
इमे|near|these
एते|very near|these, right here
अदः|far off|that, over there (neuter)
तत्|out of sight|that (neuter)''',3))
X('GF5','Match the pronoun','Pronoun and noun share gender, number and case.',auto('''____ बालकः|सः|that boy
____ बालिका|सा|that girl
____ फलम्|तत्|that fruit
____ बालकाः|ते|those boys
____ बालिकाः|ताः|those girls
____ फलानि|तानि|those fruits
____ बालकस्य|तस्य|of that boy
____ बालिकायाः|तस्याः|of that girl
____ बालकेभ्यः|तेभ्यः|for those boys
____ वने|तस्मिन्|in that forest
____ नद्याम्|तस्याम्|in that river
____ गजेन|तेन|by that elephant'''))
# ---------------- roots
v1=lambda k,la=LA.Lat,pd=P,san=(),pr=Prayoga.Kartari:tidy(verb(RT(k,san),la,pd,pr)[0][0])[0]
kind('groot','Sanskrit Roots and Verbs','Roots and verbs','Name the tense, make new verbs')
X('GI1','From root to verb','Class 1 strengthens the root: भू, भो, भव. Class 4 adds य, class 6 adds only अ, and class 10 adds अय. Some roots use a special stem.',[[f'{RN[k]} + ति',v1(k),w.split(';'),RM[k]] for k,w in [('BU','भूति;भुवति'),('nI','नीति;नियति'),('gam','गमति;गमिति'),('pA','पाति;पायति'),('dfS','दृशति;दर्शति'),('sTA','स्थाति;स्थायति'),('smf','स्मृति;स्मृयति'),('hf','हृति;ह्रियति'),('liK','लेखति;लिख्यति'),('nft','नर्तति;नृतति'),('cur','चुरति;चुर्यति'),('pac','पाचति;पच्यति')]],'Making the present')
X('GI2','Which class?','Look at what joins the root and the ending: अ (class 1 or 6), य (4), नु (5), ना (9), अय (10), or a doubled root (3).',auto('''भवति (भू)|class 1|is
नृत्यति (नृत्)|class 4|dances
तुदति (तुद्)|class 6|strikes
चोरयति (चुर्)|class 10|steals
ददाति (दा)|class 3|gives
आप्नोति (आप्)|class 5|reaches
क्रीणाति (क्री)|class 9|buys
अस्ति (अस्)|class 2|is
करोति (कृ)|class 8|does
रुणद्धि (रुध्)|class 7|blocks
नयति (नी)|class 1|leads
जुहोति (हु)|class 3|offers
विशति (विश्)|class 6|enters
जानाति (ज्ञा)|class 9|knows
हन्ति (हन्)|class 2|strikes
नश्यति (नश्)|class 4|perishes''',3),'Making the present')
TN={'present (लट्)':LA.Lat,'command (लोट्)':LA.Lot,'past (लङ्)':LA.Lan,'should (विधिलिङ्)':LA.VidhiLin,'future (लृट्)':LA.Lrt,'would have (लृङ्)':LA.Lrn,'distant past (लिट्)':LA.Lit,'recent past (लुङ्)':LA.Lun}
def tn(ks,names):
    o=[]; nm=list(names)
    for i,k in enumerate(ks):
        for j,t in enumerate(nm): o.append([v1(k,TN[t]),t,[nm[(j+d)%len(nm)] for d in(1,2)],f'{RN[k]}, {RM[k]}'])
    return o
X('GI3','Name the tense: four forms','-ति: present. -तु: command. अ- ... -त्: past. -एत्: should.',tn(['gam','vad','pA','paW'],list(TN)[:4]),'Name the tense')
X('GI4','Name the tense: more forms','स्य: future. अ- with स्य: would have. Doubled root: distant past. अ- with no class sign: recent past.',tn(['gam','kf','dA','BU'],list(TN)[4:]),'Name the tense')
X('GI5','Change the sentence: yesterday','ह्यः means yesterday. Put the verb into the past (लङ्).',[[f'अद्य सः {v1(k)} । ह्यः सः ____ ।',v1(k,LA.Lan),[v1(k,LA.Lrt),v1(k,LA.Lot)],RM[k]] for k in('gam','paW','vad','pA','nI','liK','nft','dfS','smf','pac')],'Change the sentence')
X('GI6','Change the sentence: tomorrow','श्वः means tomorrow. Put the verb into the future (लृट्).',[[f'अद्य सः {v1(k)} । श्वः सः ____ ।',v1(k,LA.Lrt),[v1(k,LA.Lan),v1(k,LA.VidhiLin)],RM[k]] for k in('gam','paW','vad','pA','nI','liK','nft','dfS','smf','pac')],'Change the sentence')
X('GI7','Active to passive','In the passive the doer takes case 3 and the object case 1. The verb agrees with the object.','''रामः फलम् खादति । रामेण ____ खाद्यते ।|फलम्|फलेन;फलाय|Rama eats a fruit.
बालकः ग्रन्थम् पठति । बालकेन ग्रन्थः ____ ।|पठ्यते|पठति;पठ्यन्ते|The boy reads a book.
सीता वनम् गच्छति । ____ वनम् गम्यते ।|सीतया|सीता;सीताम्|Sita goes to the forest.
अहम् कार्यम् करोमि । ____ कार्यम् क्रियते ।|मया|अहम्;माम्|I do the work.
सः चन्द्रम् पश्यति । तेन ____ दृश्यते ।|चन्द्रः|चन्द्रम्;चन्द्रेण|He sees the moon.
त्वम् जलम् पिबसि । ____ जलम् पीयते ।|त्वया|त्वम्;त्वाम्|You drink water.
गुरुः शिष्यम् वदति । ____ शिष्यः उद्यते ।|गुरुणा|गुरुः;गुरुम्|The teacher speaks to the pupil.
बालाः फलानि खादन्ति । बालैः फलानि ____ ।|खाद्यन्ते|खाद्यते;खादन्ति|The boys eat fruits.
राजा धनम् ददाति । राज्ञा धनम् ____ ।|दीयते|ददाति;दीयन्ते|The king gives wealth.''','Change the sentence')
X('GI8','Roots that shrink: सम्प्रसारणम्','In weak forms some roots swap य, व or र for इ, उ or ऋ: वच् gives उक्त.',[[f'{a} + त',b,w.split(';'),en] for a,b,w,en in [('वच्','उक्त','वक्त;वचित','said'),('स्वप्','सुप्त','स्वप्त;स्वपित','asleep'),('यज्','इष्ट','यष्ट;यक्त','worshipped'),('वद्','उदित','वदित;वत्त','spoken'),('वस्','उषित','वस्त;वसित','lived'),('ग्रह्','गृहीत','ग्रहीत;ग्राढ','taken'),('प्रच्छ्','पृष्ट','प्रष्ट;प्रच्छित','asked'),('व्यध्','विद्ध','व्यद्ध;व्यधित','pierced'),('वह्','ऊढ','वोढ;वहित','carried'),('ह्वे','हूत','ह्वात;ह्वेत','called')]],'Inside the root')
X('GI9','Doubling','Doubling copies the first consonant and vowel. Breath is lost (भ gives ब), क gives च, and a long vowel turns short.',[[a,b,w.split(';'),en] for a,b,w,en in [('कृ, distant past','चकार','ककार;कृकार','he did'),('गम्, distant past','जगाम','गगाम;गमगाम','he went'),('भू, distant past','बभूव','भभूव;भूभूव','he was'),('दा, present','ददाति','दादाति;दाति','gives'),('धा, present','दधाति','धधाति;धाति','puts'),('हु, present','जुहोति','हुहोति;होति','offers'),('दृश्, distant past','ददर्श','दृदर्श;दर्दर्श','he saw'),('स्था, distant past','तस्थौ','सस्थौ;थस्थौ','he stood'),('पा, distant past','पपौ','पापौ;पौ','he drank'),('श्रु, distant past','शुश्राव','श्रुश्राव;श्राव','he heard')]],'Inside the root')
X('GI10','Cause, wish, repeat','अय after a strengthened root: causes. Doubling with स: wants to. Doubling with य: does again and again.',auto('\n'.join([f'{v1(k,LA.Lat,P,[Sanadi.Ric])} ({RN[k]})|causes|{e}' for k,e in [('kf','do'),('paW','read'),('gam','go'),('Sru','hear')]]+[f'{v1(k,LA.Lat,P,[Sanadi.san])} ({RN[k]})|wants to|{e}' for k,e in [('kf','do'),('pA','drink'),('gam','go'),('paW','read')]]+[f'{v1(k,LA.Lat,None,[Sanadi.yaN])} ({RN[k]})|does again and again|{e}' for k,e in [('BU','become'),('nft','dance'),('dfS','see'),('kf','do')]])),'New verbs')
X('GI11','Verbs made from nouns','Add य to a noun to say "wants it", "acts like it" or "does it".','''पुत्र → पुत्रीयति|wants a son|acts like a son;has a son
तपस् → तपस्यति|does penance|wants heat;gives heat
नमस् → नमस्यति|bows to|wants a bow;is bent
चिर → चिरायते|takes long|is old;wants time
शब्द → शब्दायते|makes a sound|hears words;wants a word
सुख → सुखायते|feels happy|gives joy;wants joy
कृष्ण → कृष्णायते|acts like Krishna|wants Krishna;worships Krishna
कण्डू → कण्डूयति|scratches|wants an itch;is rough''','New verbs')
X('GI12','Who is doing it?','The ending of the verb already tells you who: -मि, I. -सि, you. -ति, he or she.',auto('''गच्छामि|अहम्|I go
गच्छसि|त्वम्|you go
गच्छति|सः|he goes
गच्छावः|आवाम्|we two go
गच्छथः|युवाम्|you two go
गच्छतः|तौ|they two go
गच्छामः|वयम्|we go
गच्छथ|यूयम्|you all go
गच्छन्ति|ते|they go
अस्मि|अहम्|I am
असि|त्वम्|you are
सन्ति|ते|they are
कुर्मः|वयम्|we do
कुरुथ|यूयम्|you all do''',3),'Making the present')
# ---------------- suffixes
kr=lambda k,x,pre=():tidy(krt(RT(k,(),pre),x))[0]
kind('gsuffix','Sanskrit Suffixes','Suffixes','Gone, going, to go, having gone')
AU='Forms that never change'; PT='Participles'; WD='Word builders'
def K1(code,name,note,x,t,grp,tail='',q='{} + {}',lab=''):
    o=[]
    for l in t.split(';'):
        k,w,en=l.split('=')[:3]; pre=(); o.append([q.format(RN[k],lab),kr(k,x)+tail,[y+tail for y in w.split(',')],en])
    X(code,name,note,o,grp)
K1('GJ1','-त्वा: having done','गत्वा means "having gone". It tells what one person did first.',Krt.ktvA,'gam=गमित्वा,गन्त्वा=having gone;kf=कर्त्वा,करित्वा=having done;dfS=दर्शित्वा,दृशित्वा=having seen;Sru=शृत्वा,श्रोत्वा=having heard;paW=पठ्त्वा,पाठत्वा=having read;pA=पात्वा,पिबत्वा=having drunk;nI=नयित्वा,नित्वा=having led;jYA=जात्वा,जानित्वा=having known;dA=दात्वा,दित्वा=having given;tyaj=त्यजित्वा,त्यज्त्वा=having given up;smf=स्मर्त्वा,स्मरित्वा=having remembered',AU,lab='त्वा')
pre=[('A','gam','आगत्य','आगत्वा;आगमित्वा','having come'),('pra','nam','प्रणम्य','प्रणत्वा;प्रनम्य','having bowed'),('vi','jYA','विज्ञाय','विज्ञात्वा;विज्ञय','having understood'),('A','nI','आनीय','आनीत्वा;आनय','having brought'),('sam','BU','सम्भूय','सम्भूत्वा;सम्भव्य','having come together'),('pari','tyaj','परित्यज्य','परित्यक्त्वा;परित्याज','having left'),('A','dA','आदाय','आदत्त्वा;आदत्य','having taken'),('upa','gam','उपगम्य','उपगत्वा;उपगमित्वा','having approached'),('vi','hA','विहाय','विहित्वा;विहत्य','having left behind'),('ava','gam','अवगम्य','अवगत्वा;अवगमित्वा','having understood')]
X('GJ2','-य: having done, with a prefix','When the root has a prefix, use य in place of त्वा. Short roots may add त्: आगत्य.',[[f'{D(p)} + {D(r_)}'+('्' if not r_[-1] in 'aAiIuUfeo' else ''),a,w.split(';'),en] for p,r_,a,w,en in pre],AU)
K1('GJ3','-तुम्: to do','गन्तुम् means "to go". Use it with इच्छति (wants) and शक्नोति (is able).',Krt.tumun,'gam=गमितुम्,गच्छितुम्=to go;kf=कृतुम्,करितुम्=to do;dfS=दृष्टुम्,दर्शितुम्=to see;Sru=श्रुतुम्,श्रवितुम्=to hear;paW=पठतुम्,पाठितुम्=to read;pA=पीतुम्,पिबितुम्=to drink;nI=नीतुम्,नयितुम्=to lead;jYA=जानितुम्,ज्ञीतुम्=to know;dA=दत्तुम्,ददितुम्=to give;BU=भूतुम्,भोतुम्=to be;laB=लभितुम्,लभ्तुम्=to get',AU,lab='तुम्')
K1('GJ4','-त: done','गत means "gone". It works as an adjective. Here it is in the masculine.',Krt.kta,'gam=गम्तः,गमितः=gone;kf=कर्तः,करितः=done;dfS=दर्शितः,दृश्तः=seen;Sru=श्रोतः,श्रवितः=heard;paW=पठ्तः,पाठतः=read;pA=पातः,पिबितः=drunk;nI=नयितः,नेतः=led;jYA=जातः,जानितः=known;dA=दातः,दितः=given;BU=भवितः,भोतः=become;laB=लभितः,लभ्तः=gained;tyaj=त्यजितः,त्यज्तः=given up',PT,tail='ः',lab='त')
X('GJ5','-त or -तवत्?','गतः: he has gone, or it was gone to. कृतवान्: he did it. The doer of a -त word of action is in case 3; the doer of -तवत् is in case 1.','''रामेण पत्रम् ____ ।|लिखितम्|लिखितवान्;लिखति|The letter was written by Rama.
रामः पत्रम् ____ ।|लिखितवान्|लिखितम्;लिख्यते|Rama wrote a letter.
सीतया गीतम् ____ ।|गीतम्|गीतवती;गायति|The song was sung by Sita.
सीता गीतम् ____ ।|गीतवती|गीतम्;गीयते|Sita sang a song.
बालकेन फलम् ____ ।|खादितम्|खादितवान्;खादति|The fruit was eaten by the boy.
बालकः फलम् ____ ।|खादितवान्|खादितम्;खाद्यते|The boy ate the fruit.
मया कार्यम् ____ ।|कृतम्|कृतवान्;करोमि|The work was done by me.
छात्राः ग्रन्थम् ____ ।|पठितवन्तः|पठितः;पठ्यते|The students read the book.''',PT)
sat=lambda k:tidy(krt(RT(k),Krt.Satf,'m')[0][0])[0]
X('GJ6','-अत् and -मान: while doing','गच्छन् means "while going". Verbs with middle endings take मान: सेवमानः.',[[f'{v1(k)} →',sat(k),w.split(';'),en] for k,w,en in [('gam','गतः;गमन्','while going'),('paW','पठितः;पठमानः','while reading'),('vad','उदितः;वदमानः','while speaking'),('dfS','दृष्टः;दर्शन्','while seeing'),('pA','पीतः;पान्','while drinking'),('liK','लिखितः;लेखन्','while writing'),('kf','कृतः;करन्','while doing')]]+[['सेवते →','सेवमानः',['सेवितः','सेवन्'],'while serving'],['लभते →','लभमानः',['लब्धः','लभन्'],'while getting'],['वर्तते →','वर्तमानः',['वृत्तः','वर्तन्'],'while existing'],['मोदते →','मोदमानः',['मुदितः','मोदन्'],'while being glad']],PT)
X('GJ7','-तव्य, -अनीय, -य: to be done','All three say that something should or can be done: कर्तव्यम्, करणीयम्, कार्यम्.','''कृ + तव्य|कर्तव्य|कृतव्य;करितव्य|to be done
कृ + अनीय|करणीय|करनीय;कृणीय|to be done
कृ + य|कार्य|कृय;कर्य|to be done, work
गम् + तव्य|गन्तव्य|गमतव्य;गततव्य|to be gone to
दृश् + अनीय|दर्शनीय|दृशनीय;दर्शणीय|worth seeing
पा + अनीय|पानीय|पाणीय;पेनीय|to be drunk, water
पठ् + अनीय|पठनीय|पाठनीय;पठणीय|to be read
श्रु + तव्य|श्रोतव्य|श्रुतव्य;श्रवितव्य|to be heard
दा + य|देय|दाय;दीय|to be given
ज्ञा + तव्य|ज्ञातव्य|ज्ञेतव्य;जानितव्य|to be known
स्मृ + अनीय|स्मरणीय|स्मरनीय;स्मृणीय|to be remembered''',PT)
X('GJ8','Words for doers and deeds','-तृ and -अक name the doer. -अन names the deed or the tool. -ति names the deed and is feminine.','''कृ + तृ|कर्तृ|कृतृ;करितृ|doer
नी + अक|नायक|नीयक;नयक|leader
पठ् + अक|पाठक|पठक;पठिक|reader
गम् + अन|गमन|गामन;गच्छन|going
नी + अन|नयन|नीयन;नायन|leading; eye
भज् + ति|भक्ति|भजति;भग्ति|devotion
मन् + ति|मति|मन्ति;मनति|thought
दा + तृ|दातृ|ददितृ;दत्तृ|giver
श्रु + ति|श्रुति|श्रोति;शृति|hearing, scripture
श्रु + अन|श्रवण|श्रवन;श्रुण|hearing
लिख् + अक|लेखक|लिखक;लेखिक|writer
गै + अक|गायक|गैक;गेयक|singer''',WD)
X('GJ9','Words from other words','-त्व and -ता make a quality. -मत् and -वत् mean "having". -इन् means "one who has". -इक means "to do with".','''मनुष्य + त्व|मनुष्यत्व|मनुष्यता;मानुष|being human
सुन्दर + ता|सुन्दरता|सुन्दरत्व;सौन्दर्य|beauty
धन + वत्|धनवत्|धनमत्;धनिन्|having wealth
बुद्धि + मत्|बुद्धिमत्|बुद्धिवत्;बौद्ध|having wit
ज्ञान + इन्|ज्ञानिन्|ज्ञानवत्;ज्ञानीय|one who knows
धर्म + इक|धार्मिक|धर्मिक;धर्मीय|to do with dharma
दिन + इक|दैनिक|दिनिक;दीनिक|daily
श्री + मत्|श्रीमत्|श्रीवत्;श्रीन्|having splendour
गुण + वत्|गुणवत्|गुणमत्;गौण|having merit
वेद + इक|वैदिक|वेदिक;विदिक|of the Vedas
सुख + इन्|सुखिन्|सुखमत्;सौख्य|happy one''',WD)
X('GJ10','More and most','-तर compares two and -तम picks the best of many. Some words have their own forms with -ईयस् and -इष्ठ.','''उच्च, more|उच्चतर|उच्चतम;उच्च|higher
उच्च, most|उच्चतम|उच्चतर;औच्च|highest
लघु, more|लघुतर / लघीयस्|लघुतम;लाघव|lighter
प्रिय, most|प्रियतम / प्रेष्ठ|प्रियतर;प्रिय|dearest
गुरु, most|गुरुतम / गरिष्ठ|गुरुतर;गौरव|heaviest
प्रशस्य, more|श्रेयस्|श्रेष्ठ;श्री|better
प्रशस्य, most|श्रेष्ठ|श्रेयस्;श्री|best
वृद्ध, most|ज्येष्ठ|कनिष्ठ;वृद्धि|eldest
युवन्, most|कनिष्ठ|ज्येष्ठ;यौवन|youngest''',WD)
# ---------------- small words
kind('gsmall','Sanskrit Small Words','Prefixes and small words','Prefixes, adverbs, च, वा, न, इति')
X('GK1','Prefixes change the meaning','A prefix (उपसर्गः) goes before the verb. हृ means "carry", but each prefix gives it a new sense.',auto('''आ + गच्छति|comes|आगच्छति
निः + गच्छति|goes out|निर्गच्छति
अनु + गच्छति|follows|अनुगच्छति
अव + गच्छति|understands|अवगच्छति
उप + गच्छति|goes near|उपगच्छति
सम् + गच्छते|comes together|सङ्गच्छते
प्र + हरति|strikes|प्रहरति
वि + हरति|strolls|विहरति
सम् + हरति|destroys|संहरति
उत् + हरति|lifts up|उद्धरति
परि + हरति|avoids|परिहरति
आ + नयति|brings|आनयति'''),'Prefixes')
X('GK2','Prefix and verb together','Sandhi works between the prefix and the verb. In the past, अ stays between them: आ + अगच्छत्.','''उत् + गच्छति|उद्गच्छति|उत्गच्छति;उङ्गच्छति|rises
सम् + करोति|संस्करोति|सङ्करति;सम्करोति|refines
निः + चिनोति|निश्चिनोति|निस्चिनोति;निर्चिनोति|decides
प्रति + आगच्छति|प्रत्यागच्छति|प्रतीगच्छति;प्रतिआगच्छति|comes back
आ + अगच्छत्|आगच्छत्|अआगच्छत्;एगच्छत्|came
अनु + अगच्छत्|अन्वगच्छत्|अनुगच्छत्;अनूगच्छत्|followed
प्र + नमति|प्रणमति|प्रनमति;पर्णमति|bows
उप + अविशत्|उपाविशत्|उपविशत्;उपेविशत्|sat down
अभि + अवदत्|अभ्यवदत्|अभिवदत्;अभीवदत्|greeted
वि + अस्मरत्|व्यस्मरत्|विस्मरत्;वीस्मरत्|forgot''','Prefixes')
X('GK3','Adverbs of place and time','These words never change their form (अव्ययम्).',auto('''अत्र|here
तत्र|there
सर्वत्र|everywhere
अद्य|today
श्वः|tomorrow
ह्यः|yesterday
इदानीम्|now
सदा|always
शीघ्रम्|quickly
शनैः|slowly
पुनः|again
उच्चैः|loudly''',3),'Adverbs')
X('GK4','And, or, not','च and वा come after the word they join. न comes before the verb. मा forbids.',auto('''रामः सीता ____ गच्छतः ।|च|Rama and Sita go.
फलम् जलम् ____ यच्छ ।|वा|Give fruit or water.
सः असत्यम् ____ वदति ।|न|He does not tell lies.
____ वद असत्यम् ।|मा|Do not tell a lie!
अहम् ____ गच्छामि ।|अपि|I am going too.
सत्यम् ____ जयते ।|एव|Truth alone wins.
सः आगच्छत्, ____ न अवदत् ।|किन्तु|He came, but did not speak.
____ बालकः आसीत् ।|एकदा|Once there was a boy.
सिंहः ____ वीरः ।|इव|a hero like a lion'''),'Joining words')
X('GK5','इति, इव, एव, अपि','इति closes a quotation. इव compares. एव stresses. अपि adds or asks.',auto('''"आगच्छामि" ____ सः वदति ।|इति|"I am coming," he says.
सा चन्द्रः ____ शोभते ।|इव|She shines like the moon.
सः ____ मम गुरुः ।|एव|He alone is my teacher.
बालकः ____ जानाति ।|अपि|Even a boy knows.
"सत्यम् वद" ____ गुरुः उपदिशति ।|इति|"Speak the truth," the teacher advises.
माता देवी ____ पूज्या ।|इव|Mother is to be honoured like a goddess.
ज्ञानम् ____ बलम् ।|एव|Knowledge alone is strength.
____ कुशलम् भवतः ?|अपि|Are you well, sir?''',3),'Joining words')
# ---------------- compounds
kind('gcompound','Sanskrit Compounds','Compounds','Join words, and take them apart')
TY='Name the type'; BD='Build and undo'
X('GL1','Four families of compound','तत्पुरुषः: the last word leads. द्वन्द्वः: both lead. बहुव्रीहिः: it describes someone else. अव्ययीभावः: it works as an adverb.',auto('''राजपुत्रः|तत्पुरुषः|king's son
रामलक्ष्मणौ|द्वन्द्वः|Rama and Lakshmana
पीताम्बरः|बहुव्रीहिः|one with yellow clothes
यथाशक्ति|अव्ययीभावः|as far as one can
देवालयः|तत्पुरुषः|god's home
पाणिपादम्|द्वन्द्वः|hands and feet
चक्रपाणिः|बहुव्रीहिः|one with a disc in hand
प्रतिदिनम्|अव्ययीभावः|every day
ग्रामगतः|तत्पुरुषः|gone to the village
मातापितरौ|द्वन्द्वः|mother and father
लम्बोदरः|बहुव्रीहिः|the big-bellied one
उपनदम्|अव्ययीभावः|near the river
जलपानम्|तत्पुरुषः|drinking of water
दशाननः|बहुव्रीहिः|the ten-faced one''',3),TY)
X('GL2','तत्पुरुषः: which case is hidden?','The first word has lost its ending. Ask how it relates to the last word.','''राजपुत्रः|राज्ञः पुत्रः|राज्ञा पुत्रः;राज्ञि पुत्रः|king's son
ग्रामगतः|ग्रामम् गतः|ग्रामे गतः;ग्रामात् गतः|gone to the village
अग्निदग्धः|अग्निना दग्धः|अग्नेः दग्धः;अग्नये दग्धः|burnt by fire
गोहितम्|गोभ्यः हितम्|गोभिः हितम्;गाः हितम्|good for cows
चोरभयम्|चोरात् भयम्|चोरेण भयम्;चोराय भयम्|fear of a thief
शास्त्रनिपुणः|शास्त्रे निपुणः|शास्त्रात् निपुणः;शास्त्राय निपुणः|skilled in the science
विद्यालयः|विद्यायाः आलयः|विद्याम् आलयः;विद्यया आलयः|home of learning
देवपूजा|देवस्य पूजा|देवेन पूजा;देवात् पूजा|worship of god
रोगमुक्तः|रोगात् मुक्तः|रोगस्य मुक्तः;रोगम् मुक्तः|freed from illness
बाणहतः|बाणेन हतः|बाणस्य हतः;बाणात् हतः|struck by an arrow''',BD)
X('GL3','कर्मधारयः and द्विगुः','Both words point to the same thing: a blue lotus. If the first word is a number, it is called द्विगुः.','''नीलम् उत्पलम्|नीलोत्पलम्|नीलमुत्पलम्;नीलुत्पलम्|blue lotus
महान् राजा|महाराजः|महान्राजा;महत्राजः|great king
त्रयाणाम् लोकानाम् समाहारः|त्रिलोकी|त्रयलोकः;त्रिलोकाः|the three worlds together
परमः आत्मा|परमात्मा|परमोत्मा;परमत्मा|the highest self
महान् देवः|महादेवः|महान्देवः;महद्देवः|great god
सप्तानाम् अह्नाम् समाहारः|सप्ताहः|सप्ताहनी;सप्तमहः|a week
कृष्णः सर्पः|कृष्णसर्पः|कृष्णोसर्पः;कृष्णस्सर्पम्|black snake
घनः इव श्यामः|घनश्यामः|घनेवश्यामः;घनोश्यामः|dark as a cloud''',BD)
X('GL4','द्वन्द्वः: and','Two things take the dual, three or more the plural. As a set, they may be neuter singular.','''रामः च कृष्णः च|रामकृष्णौ|रामकृष्णः;रामकृष्णाः|Rama and Krishna
सूर्यः च चन्द्रः च|सूर्यचन्द्रौ|सूर्यचन्द्रः;सूर्यचन्द्राः|sun and moon
धर्मः च अर्थः च कामः च|धर्मार्थकामाः|धर्मार्थकामौ;धर्मार्थकामः|duty, wealth and love
माता च पिता च|मातापितरौ|मातृपिता;मातापिताः|mother and father
पाणी च पादौ च|पाणिपादम्|पाणिपादौ;पाणिपादाः|hands and feet
सीता च रामः च|सीतारामौ|सीतारामः;सीतारामाः|Sita and Rama
हरिः च हरः च|हरिहरौ|हरिहरः;हरिहराः|Vishnu and Shiva
फलम् च पुष्पम् च पत्रम् च|फलपुष्पपत्राणि|फलपुष्पपत्रे;फलपुष्पपत्रः|fruit, flower and leaf''',BD)
X('GL5','बहुव्रीहिः: whose?','The compound describes a person or thing outside it. Say "whose ... is ..." to test it.','''पीतम् अम्बरम् यस्य सः|पीताम्बरः|पीताम्बरम्;पीतम्बरः|whose clothes are yellow: Vishnu
लम्बम् उदरम् यस्य सः|लम्बोदरः|लम्बोदरम्;लम्बुदरः|whose belly is big: Ganesha
चक्रम् पाणौ यस्य सः|चक्रपाणिः|चक्रपाणौ;चक्रपाणम्|who has a disc in hand: Vishnu
नीलः कण्ठः यस्य सः|नीलकण्ठः|नीलकण्ठम्;नीलोकण्ठः|whose throat is blue: Shiva
दश आननानि यस्य सः|दशाननः|दशाननम्;दशाननानि|who has ten faces: Ravana
चत्वारि मुखानि यस्य सः|चतुर्मुखः|चत्वारिमुखः;चतुर्मुखम्|who has four faces: Brahma
महान् आत्मा यस्य सः|महात्मा|महानात्मा;महदात्मा|whose soul is great
जितानि इन्द्रियाणि येन सः|जितेन्द्रियः|जितेन्द्रियम्;जितिन्द्रियः|who has mastered the senses''',BD)
X('GL6','अव्ययीभावः: adverbs','The first word is a small word that never changes. The whole becomes an adverb, often ending in म्.','''दिने दिने|प्रतिदिनम्|प्रतिदिनः;दिनप्रति|every day
शक्तिम् अनतिक्रम्य|यथाशक्ति|यथाशक्तिः;शक्तियथा|as far as one can
गृहस्य समीपम्|उपगृहम्|उपगृहः;गृहोपम्|near the house
मक्षिकाणाम् अभावः|निर्मक्षिकम्|निर्मक्षिका;नमक्षिकम्|without flies
गङ्गायाः समीपम्|उपगङ्गम्|उपगङ्गा;गङ्गोपम्|near the Ganga
गृहे गृहे|प्रतिगृहम्|प्रतिगृहः;गृहप्रति|in every house
जन्मनः आ|आजन्म|आजन्मः;जन्मा|since birth
विधिम् अनतिक्रम्य|यथाविधि|यथाविधिः;विधियथा|by the rules''',BD)
X('GL7','Not: अ- and अन्-','न becomes अ before a consonant and अन् before a vowel.','''न + सत्यम्|असत्यम्|अन्सत्यम्;नसत्यम्|untruth
न + अर्थः|अनर्थः|आर्थः;नार्थः|harm, nonsense
न + ज्ञानम्|अज्ञानम्|अन्ज्ञानम्;नज्ञानम्|ignorance
न + उचितम्|अनुचितम्|ओचितम्;नोचितम्|improper
न + आदिः|अनादिः|आदिः;नादिः|without beginning
न + धर्मः|अधर्मः|अन्धर्मः;नधर्मः|wrong
न + एकः|अनेकः|ऐकः;अएकः|more than one
न + शान्तिः|अशान्तिः|अन्शान्तिः;नशान्तिः|unrest
न + इच्छा|अनिच्छा|एच्छा;नेच्छा|unwillingness''',BD)
# ---------------- sentences
kind('gsentence','Sanskrit Sentences','Sentences','Agreement, word order, meaning')
AG='Agreement'; MN='Meaning'
X('GM1','Verb and subject agree','Person and number must match: बालकः पठति, बालकौ पठतः, बालकाः पठन्ति.','''बालकाः ____ ।|पठन्ति|पठति;पठतः|The boys read.
अहम् पुस्तकम् ____ ।|पठामि|पठति;पठसि|I read a book.
त्वम् कुत्र ____ ?|गच्छसि|गच्छति;गच्छामि|Where are you going?
रामः सीता च वनम् ____ ।|गच्छतः|गच्छति;गच्छन्ति|Rama and Sita go to the forest.
वयम् गीतम् ____ ।|गायामः|गायन्ति;गायामि|We sing a song.
यूयम् किम् ____ ?|कुरुथ|कुर्वन्ति;करोति|What are you all doing?
भवान् कुत्र ____ ?|वसति|वससि;वसामि|Where do you live, sir?
आवाम् ____ ।|क्रीडावः|क्रीडामः;क्रीडतः|We two play.
खगाः आकाशे ____ ।|उड्डयन्ते|उड्डयते;उड्डयसे|The birds fly in the sky.''',AG)
X('GM2','Adjective and noun agree','An adjective copies the gender, number and case of its noun.','''____ बालकः (सुन्दर)|सुन्दरः|सुन्दरा;सुन्दरम्|a fine boy
____ नदी (दीर्घ)|दीर्घा|दीर्घः;दीर्घम्|a long river
____ फलम् (मधुर)|मधुरम्|मधुरः;मधुरा|a sweet fruit
____ बालकाः (चतुर)|चतुराः|चतुरः;चतुराणि|clever boys
____ पुष्पाणि (श्वेत)|श्वेतानि|श्वेताः;श्वेते|white flowers
____ गजेन (विशाल)|विशालेन|विशालः;विशालम्|by a huge elephant
____ वृक्षे (उन्नत)|उन्नते|उन्नतः;उन्नतेन|in a tall tree
____ बालिकायै (लघु)|लघ्व्यै / लघवे|लघुः;लघुम्|for a small girl
____ जलम् (शीतल)|शीतलम्|शीतलः;शीतला|cool water
____ मालाः (नूतन)|नूतनाः|नूतनानि;नूतना|new garlands''',AG)
X('GM3','Sentences without a verb','"Is" is often left out. The two parts share the same case, and where they can, the same gender.','''रामः ____ ।|वीरः|वीरम्;वीरेण|Rama is brave.
सीता ____ ।|सुन्दरी|सुन्दरः;सुन्दरम्|Sita is beautiful.
जलम् ____ ।|शीतलम्|शीतलः;शीतला|The water is cool.
सत्यम् एव ____ ।|ईश्वरः|ईश्वरम्;ईश्वरे|Truth alone is God.
एते ____ ।|छात्राः|छात्रः;छात्रान्|These are students.
संस्कृतम् ____ ।|मधुरम्|मधुरः;मधुरा|Sanskrit is sweet.
विद्या परमम् ____ ।|धनम्|धनेन;धनस्य|Learning is the highest wealth.
वयम् ____ ।|भारतीयाः|भारतीयः;भारतीयम्|We are Indians.''',AG)
X('GM4','What does it mean?','Find the verb first, then the doer, then the rest.',auto('''छात्रः गुरुम् नमति ।|The student bows to the teacher.
गुरुः छात्रम् पश्यति ।|The teacher sees the student.
बालिका पुष्पाणि आनयति ।|The girl brings flowers.
सिंहः वने गर्जति ।|The lion roars in the forest.
माता पुत्राय फलम् यच्छति ।|Mother gives fruit to her son.
पुत्रः मात्रा सह गच्छति ।|The son goes with his mother.
वृक्षात् फलानि पतन्ति ।|Fruits fall from the tree.
वृक्षे खगाः वसन्ति ।|Birds live in the tree.
मित्रस्य गृहम् विशालम् ।|The friend's house is big.
वयम् सदा सत्यम् वदामः ।|We always speak the truth.'''),MN)
X('GM5','Say it in Sanskrit','Choose the sentence that says exactly this. Look at the endings, not the word order.','''The boy sees the elephant.|बालकः गजम् पश्यति ।|बालकम् गजः पश्यति ।;बालकः गजः पश्यति ।
The elephant sees the boy.|बालकम् गजः पश्यति ।|बालकः गजम् पश्यति ।;बालकेन गजम् पश्यति ।
I am going home.|अहम् गृहम् गच्छामि ।|अहम् गृहम् गच्छति ।;अहम् गृहे गच्छसि ।
The girls are singing.|बालिकाः गायन्ति ।|बालिका गायति ।;बालिके गायतः ।
Give me water.|मह्यम् जलम् यच्छ ।|माम् जलेन यच्छ ।;मम जलम् यच्छामि ।
Rama went to the forest.|रामः वनम् अगच्छत् ।|रामः वनम् गच्छेत् ।;रामः वनेन गमिष्यति ।
We shall read the book.|वयम् पुस्तकम् पठिष्यामः ।|वयम् पुस्तकम् अपठाम ।;वयम् पुस्तके पठामः ।
One should speak the truth.|सत्यम् वदेत् ।|सत्यम् अवदत् ।;सत्येन वदति ।
Having bathed, he eats.|स्नात्वा सः खादति ।|स्नातुम् सः खादति ।;स्नानम् सः अखादत् ।
He wants to go.|सः गन्तुम् इच्छति ।|सः गत्वा इच्छति ।;सः गतः इच्छति ।''',MN)
X('GM6','First this, then that','Use -त्वा or -य for what came first, and -तुम् for the purpose.','''बालकः ____ खादति । (स्ना)|स्नात्वा|स्नातुम्;स्नातः|After bathing, the boy eats.
सः ____ इच्छति । (पठ्)|पठितुम्|पठित्वा;पठितः|He wants to read.
सीता ____ गच्छति । (जलम् आनी)|आनेतुम्|आनीय;आनीता|Sita goes to bring water.
गुरुम् ____ उपविशति । (प्रणम्)|प्रणम्य|प्रणन्तुम्;प्रणतः|Having bowed to the teacher, he sits.
अहम् ____ शक्नोमि । (गै)|गातुम्|गीत्वा;गीतम्|I can sing.
फलम् ____ सः हसति । (दृश्)|दृष्ट्वा|द्रष्टुम्;दृष्टः|Seeing the fruit, he laughs.
कथाम् ____ बालाः स्वपन्ति । (श्रु)|श्रुत्वा|श्रोतुम्;श्रुताः|After hearing the story, the children sleep.
वयम् ____ आगताः । (क्रीड्)|क्रीडितुम्|क्रीडित्वा;क्रीडन्|We have come to play.''','Longer sentences')
X('GM7','When and while: सति सप्तमी','A noun and a participle, both in case 7, mean "when this happens": सूर्ये उदिते, when the sun has risen.','''____ उदिते खगाः गायन्ति ।|सूर्ये|सूर्यः;सूर्यम्|When the sun has risen, birds sing.
रामे वनम् ____ दशरथः मृतः ।|गते|गतः;गतम्|When Rama had gone, Dasharatha died.
गुरौ ____ छात्राः तिष्ठन्ति ।|आगते|आगतः;आगतम्|When the teacher has come, the students stand.
मेघे ____ मयूराः नृत्यन्ति ।|गर्जति|गर्जन्;गर्जितः|While the cloud thunders, peacocks dance.
____ पतिते बालाः हसन्ति ।|फले|फलम्;फलेन|When the fruit has fallen, the children laugh.
चन्द्रे ____ कुमुदम् विकसति ।|उदिते|उदितः;उदितम्|When the moon has risen, the water lily opens.''','Longer sentences')
# ---------------- numbers
kind('gnumber','Sanskrit Numbers to Crores','Numbers in depth','Counting, order, gender, big numbers')
DG=lambda n:''.join('०१२३४५६७८९'[int(c)] for c in str(n))
NM='एकम् द्वे त्रीणि चत्वारि पञ्च षट् सप्त अष्ट नव दश एकादश द्वादश त्रयोदश चतुर्दश पञ्चदश षोडश सप्तदश अष्टादश नवदश विंशतिः'.split()
TE={20:'विंशतिः',30:'त्रिंशत्',40:'चत्वारिंशत्',50:'पञ्चाशत्',60:'षष्टिः',70:'सप्ततिः',80:'अशीतिः',90:'नवतिः',100:'शतम्'}
def num(l): 
    ws=[w for _,w in l]; return [[f'{DG(n)}  ({n})',w,[ws[(i+2)%len(ws)],ws[(i+5)%len(ws)]],''] for i,(n,w) in enumerate(l)]
X('GN1','1 to 20','From 11 on, the small number comes first: एका-दश, one and ten.',num([(i+1,w) for i,w in enumerate(NM)]),'Counting')
X('GN2','Tens to 100','From 20 on, each ten is a noun of its own.',num(list(TE.items())),'Counting')
X('GN3','In between','Put the small number first: पञ्च + विंशतिः, 25. One before a ten can be एकोन: एकोनविंशतिः, 19.',num([(21,'एकविंशतिः'),(22,'द्वाविंशतिः'),(23,'त्रयोविंशतिः'),(24,'चतुर्विंशतिः'),(25,'पञ्चविंशतिः'),(26,'षड्विंशतिः'),(29,'नवविंशतिः / एकोनत्रिंशत्'),(32,'द्वात्रिंशत्'),(36,'षट्त्रिंशत्'),(45,'पञ्चचत्वारिंशत्'),(54,'चतुःपञ्चाशत्'),(64,'चतुःषष्टिः'),(75,'पञ्चसप्ततिः'),(82,'द्व्यशीतिः'),(99,'नवनवतिः / एकोनशतम्')]),'Counting')
X('GN4','First, second, third','Order words are adjectives: प्रथमः, प्रथमा, प्रथमम्.',auto('''1st|प्रथमः
2nd|द्वितीयः
3rd|तृतीयः
4th|चतुर्थः
5th|पञ्चमः
6th|षष्ठः
7th|सप्तमः
8th|अष्टमः
9th|नवमः
10th|दशमः
11th|एकादशः
20th|विंशतितमः / विंशः
100th|शततमः'''),'Order')
X('GN5','One to four have gender','एक, द्वि, त्रि and चतुर् agree with the noun. From पञ्च on there is one form for all.','''____ बालकः (1)|एकः|एका;एकम्|one boy
____ बालिका (1)|एका|एकः;एकम्|one girl
____ बालकौ (2)|द्वौ|द्वे;द्वयः|two boys
____ फले (2)|द्वे|द्वौ;द्वि|two fruits
____ बालकाः (3)|त्रयः|तिस्रः;त्रीणि|three boys
____ बालिकाः (3)|तिस्रः|त्रयः;त्रीणि|three girls
____ फलानि (3)|त्रीणि|त्रयः;तिस्रः|three fruits
____ वेदाः (4)|चत्वारः|चतस्रः;चत्वारि|four Vedas
____ दिशः (4)|चतस्रः|चत्वारः;चत्वारि|four directions
____ पुस्तकानि (4)|चत्वारि|चत्वारः;चतस्रः|four books
____ पाण्डवाः (5)|पञ्च|पञ्चाः;पञ्चानि|five Pandavas
____ ऋतवः (6)|षट्|षटः;षडाः|six seasons''','Counting things')
X('GN6','Big numbers','Each of these has its own name. They are nouns.',auto('''1,000|सहस्रम्
10,000|अयुतम्
1,00,000|लक्षम्|one lakh
10,00,000|प्रयुतम् / नियुतम्|ten lakh
1,00,00,000|कोटिः|one crore
200|द्विशतम् / द्वे शते
300|त्रिशतम् / त्रीणि शतानि
500|पञ्चशतम् / पञ्च शतानि
100|शतम्
108|अष्टोत्तरशतम्|a hundred with eight over'''),'Counting')
X('GN7','How many times, in how many ways','सकृत् once, द्विः twice, त्रिः three times. -धा means "in so many ways" and -शः "in groups".',auto('''once|सकृत्
twice|द्विः
three times|त्रिः
four times|चतुः
in one way|एकधा
in two ways|द्विधा
in many ways|बहुधा
by hundreds|शतशः
one by one|एकैकशः
five times|पञ्चकृत्वः'''),'Counting things')
# ---------------- Panini
kind('gpanini','How Panini Works','Panini','Sound lists, short codes and rules')
SS=[('अइउ','ण्'),('ऋऌ','क्'),('एओ','ङ्'),('ऐऔ','च्'),('हयवर','ट्'),('ल','ण्'),('ञमङणन','म्'),('झभ','ञ्'),('घढध','ष्'),('जबगडद','श्'),('खफछठथचटत','व्'),('कप','य्'),('शषस','र्'),('ह','ल्')]
def prat(a,b,second=False):
    o=[];on=False;hit=0
    for l,m in SS:
        for ch in l:
            if ch==a and not on: on=True
            if on and ch not in o: o.append(ch)
        if on and m==b:
            hit+=1
            if not second or hit==2: return ' '.join(o)
assert prat('अ','क्')=='अ इ उ ऋ ऌ' and prat('य','ण्',0)=='य व र ल',prat('य','ण्')
X('GO1','The fourteen Shiva Sutras','Panini lists all the sounds in 14 short lines. The last consonant of each line is only a marker. Which marker ends each line?',[[ ' '.join(l)+' + ?',m,[x for x in ('ण्','क्','ङ्','च्','ट्','म्','ञ्','ष्','श्','व्','य्','र्','ल्') if x!=m][i%11:i%11+2],f'line {i+1}'] for i,(l,m) in enumerate(SS)],'The sound list')
pr=[('अच्',prat('अ','च्'),'all vowels'),('अक्',prat('अ','क्'),'simple vowels'),('इक्',prat('इ','क्'),'simple vowels but अ'),('एच्',prat('ए','च्'),'compound vowels'),('यण्',prat('य','ण्'),'semivowels'),('एङ्',prat('ए','ङ्'),'the two गुण vowels'),('शर्',prat('श','र्'),'the three sibilants'),('ऐच्',prat('ऐ','च्'),'the two वृद्धि vowels'),('जश्',prat('ज','श्'),'voiced stops without breath'),('झष्',prat('झ','ष्'),'voiced stops with breath'),('ञम्',prat('ञ','म्'),'nasals'),('चर्',prat('च','र्'),'unvoiced stops without breath, and sibilants')]
X('GO2','Short codes: प्रत्याहारः','Take one sound and a later marker. The code means every sound from the first up to that marker, leaving markers out.',[[a,b,[pr[(i+3)%12][1],pr[(i+5)%12][1]],en] for i,(a,b,en) in enumerate(pr)],'The sound list')
X('GO3','What does the rule say?','Short rules: case 6 is what changes, case 1 is what it becomes, case 7 is what follows, case 5 is what comes before.','''इको यणचि (6.1.77)|इ उ ऋ become य् व् र् before a vowel|vowels vanish before य;य् becomes इ before a vowel|यदि + अपि = यद्यपि
आद् गुणः (6.1.87)|अ + another vowel gives one गुण vowel|अ always stays;अ becomes long|न + इति = नेति
वृद्धिरेचि (6.1.88)|अ + ए ओ ऐ औ gives one वृद्धि vowel|ए becomes इ;अ vanishes|सदा + एव = सदैव
अकः सवर्णे दीर्घः (6.1.101)|two like vowels give one long vowel|like vowels stay apart;the second vowel vanishes|विद्या + आलयः = विद्यालयः
एचोऽयवायावः (6.1.78)|ए ओ ऐ औ become अय् अव् आय् आव् before a vowel|ए becomes ऐ;vowels become long|ने + अनम् = नयनम्
एङः पदान्तादति (6.1.109)|after a word-final ए or ओ, अ is absorbed|ए becomes अय्;अ becomes आ|वने + अत्र = वनेऽत्र
स्तोः श्चुना श्चुः (8.4.40)|स and त sounds become श and च sounds next to them|च becomes त;श becomes स|सत् + चित् = सच्चित्
मोऽनुस्वारः (8.3.23)|final म् becomes anusvara, the dot, before a consonant|anusvara becomes म्;न् becomes ण्|वनम् + गच्छति = वनं गच्छति''','The rules')
X('GO4','Which rule worked here?','Look at the two sounds that met, and at what came out.',auto('''रवि + इन्द्रः = रवीन्द्रः|अकः सवर्णे दीर्घः|lord of the sun
देव + इन्द्रः = देवेन्द्रः|आद् गुणः|king of gods
एक + एकम् = एकैकम्|वृद्धिरेचि|one by one
इति + आदि = इत्यादि|इको यणचि|and so on
भो + अनम् = भवनम्|एचोऽयवायावः|house
हरे + अव = हरेऽव|एङः पदान्तादति|Hari, protect!
सत् + जनः = सज्जनः|स्तोः श्चुना श्चुः|good person
सत्यम् + वद = सत्यं वद|मोऽनुस्वारः|speak the truth
सु + आगतम् = स्वागतम्|इको यणचि|welcome
सूर्य + उदयः = सूर्योदयः|आद् गुणः|sunrise''',2),'The rules')
X('GO5','Silent markers: इत्','Panini ties extra sounds to roots and endings as signals. They vanish in real words. What is left?','''क्त|त|क्त;क्|makes गत
क्त्वा|त्वा|क्त्वा;वा|makes गत्वा
तुमुन्|तुम्|तुमुन्;तु|makes गन्तुम्
शप्|अ|शप्;श|the अ of भवति
श्यन्|य|श्यन्;श्य|the य of नृत्यति
सुप्|सु|सुप्;प्|the सु of रामेषु
तिप्|ति|तिप्;ि|the ति of भवति
ल्युट्|अन|युट्;ल्यु|यु is replaced by अन: गमन
ण्वुल्|अक|वुल्;ण्वु|वु is replaced by अक: पाठक''','The rules')
X('GO6','How the book is built','The अष्टाध्यायी has eight chapters, each with four parts. A rule number gives chapter, part and rule.','''6.1.77: what is 6?|the chapter (अध्यायः)|the part (पादः);the rule (सूत्रम्)
6.1.77: what is 1?|the part (पादः)|the chapter (अध्यायः);the word (पदम्)
6.1.77: what is 77?|the rule (सूत्रम्)|the chapter (अध्यायः);the page
Chapters in the book|8|4;14
Parts in each chapter|4|8;2
Rules in the whole book|about 4,000|about 400;about 40,000
A संज्ञा rule|gives a name|gives an exception;lists roots
An अधिकार rule|heads a whole section|names one word;ends the book
The list of roots|धातुपाठः|गणपाठः;वार्तिकम्''','The rules')
# ---------------- reading
kind('gread','Sanskrit Reading','Reading practice','A story, verses, and questions')
def RD(code,name,note,text,t,grp): X(code,name,note,t,grp,text=text.split('\n'))
RD('GP1','काकः घटः च: a clever crow','Read aloud twice. Sandhi is undone so that each word is clear.','एकः काकः आसीत् । सः तृषितः आसीत् । सः वने एकम् घटम् अपश्यत् ।\nघटे अल्पम् जलम् आसीत् । काकः पाषाणान् आनयत्, घटे च अक्षिपत् ।\nजलम् उपरि आगच्छत् । काकः जलम् पीत्वा सन्तुष्टः अभवत् ।','''कः तृषितः आसीत् ?|काकः|घटः;सिंहः|Who was thirsty?
काकः वने किम् अपश्यत् ?|घटम्|फलम्;नदीम्|What did the crow see in the forest?
घटे कियत् जलम् आसीत् ?|अल्पम्|बहु;उष्णम्|How much water was in the pot?
काकः किम् आनयत् ?|पाषाणान्|पुष्पाणि;पत्राणि|What did the crow bring?
सः पाषाणान् कुत्र अक्षिपत् ?|घटे|वृक्षे;मार्गे|Where did he throw the stones?
किम् उपरि आगच्छत् ?|जलम्|काकः;पाषाणः|What came up?
"पीत्वा" means|having drunk|to drink;drinking''','Stories')
RD('GP2','सिंहः मूषकः च: the lion and the mouse','An old tale told simply. Underline each verb as you read.','एकदा सिंहः वने सुप्तः आसीत् । मूषकः तस्य शरीरे अधावत् ।\nसिंहः क्रुद्धः अभवत्, मूषकम् च अगृह्णात् । मूषकः अवदत् "माम् मुञ्च" इति ।\nसिंहः हसित्वा तम् अमुञ्चत् । अनन्तरम् सिंहः जाले अपतत् ।\nमूषकः जालम् दन्तैः अकृन्तत् । तौ मित्रे अभवताम् ।','''कः सुप्तः आसीत् ?|सिंहः|मूषकः;गजः|Who was asleep?
मूषकः कुत्र अधावत् ?|सिंहस्य शरीरे|वृक्षे;जले|Where did the mouse run?
सिंहः कम् अगृह्णात् ?|मूषकम्|मृगम्;काकम्|Whom did the lion catch?
सिंहः कुत्र अपतत् ?|जाले|कूपे;नद्याम्|Where did the lion fall?
मूषकः जालम् कैः अकृन्तत् ?|दन्तैः|पादैः;पाषाणैः|With what did the mouse cut the net?
"अमुञ्चत्" means|let go|ate;caught
"तौ अभवताम्" is|dual: they two became|singular: he became;plural: they became''','Stories')
RD('GP3','सुभाषितानि: wise sayings','Three old sayings that every student learns. First the saying, then its words.','सत्यमेव जयते ।   (सत्यम् एव जयते)\nविद्या ददाति विनयम् ।\nअहिंसा परमो धर्मः ।   (अहिंसा परमः धर्मः)','''किम् जयते ?|सत्यम्|असत्यम्;धनम्|What wins?
विद्या किम् ददाति ?|विनयम्|धर्मम्;सत्यम्|What does learning give?
कः परमः धर्मः ?|अहिंसा|विद्या;विनयः|What is the highest duty?
"विनयः" means|humility|anger;victory
"परमो धर्मः" without sandhi|परमः धर्मः|परमा धर्मः;परमम् धर्मः|visarga became ओ
"सत्यमेव" without sandhi|सत्यम् एव|सत्य मेव;सत्यः एव|म् joined ए
"ददाति" comes from|दा|धा;दह्|give''','Verses')
RD('GP4','भगवद्गीता 2.47','Krishna to Arjuna: act, and do not cling to the result. The words are given without sandhi below the verse.','कर्मण्येवाधिकारस्ते मा फलेषु कदाचन ।\nमा कर्मफलहेतुर्भूर्मा ते सङ्गोऽस्त्वकर्मणि ॥\nकर्मणि एव अधिकारः ते, मा फलेषु कदाचन । मा कर्म-फल-हेतुः भूः, मा ते सङ्गः अस्तु अकर्मणि ।','''"कर्मणि" is which case?|case 7, in action|case 1;case 4
"फलेषु" is|plural, case 7|singular, case 7;plural, case 3|in the fruits
"ते" here means|your (तव)|they;that
"कदाचन" with मा means|never|always;once
"सङ्गोऽस्तु" without sandhi|सङ्गः अस्तु|सङ्गे अस्तु;सङ्गम् अस्तु|visarga became ओ
"अस्तु" is a form of|अस्|आस्;इ|let it be
"अकर्मणि" means|in not acting|in bad action;from action''','Verses')
RD('GP5','भगवद्गीता 4.7','Krishna says when he comes. Note the linked pair यदा ... तदा.','यदा यदा हि धर्मस्य ग्लानिर्भवति भारत ।\nअभ्युत्थानमधर्मस्य तदात्मानं सृजाम्यहम् ॥\nयदा यदा हि धर्मस्य ग्लानिः भवति भारत, अभ्युत्थानम् अधर्मस्य, तदा आत्मानम् सृजामि अहम् ।','''यदा ... answers with|तदा|तत्र;तथा|when ... then
"धर्मस्य" is which case?|case 6, of dharma|case 4;case 5
"ग्लानिर्भवति" without sandhi|ग्लानिः भवति|ग्लानि भवति;ग्लानिम् भवति|visarga became र्
"भारत" here is|case 8, calling Arjuna|case 1;case 7
"सृजामि" means|I send forth|you send forth;he sent forth
"अधर्मस्य" is made of|अ + धर्मस्य|अध + र्मस्य;आ + धर्मस्य|of non-dharma
"आत्मानम्" is which case?|case 2|case 3;case 6|from आत्मन्''','Verses')
RD('GP6','पुरुषसूक्तम्, verse 1','From Rigveda 10.90, printed here without accent marks. The Vedic language is older than the Gita.','सहस्रशीर्षा पुरुषः सहस्राक्षः सहस्रपात् ।\nस भूमिं विश्वतो वृत्वात्यतिष्ठद्दशाङ्गुलम् ॥\nसहस्रशीर्षा पुरुषः सहस्राक्षः सहस्रपात् । सः भूमिम् विश्वतः वृत्वा अति अतिष्ठत् दशाङ्गुलम् ॥','''"सहस्राक्षः" means|thousand-eyed|thousand-headed;thousand-footed
"सहस्रपात्" means|thousand-footed|thousand-eyed;thousand-handed
"सहस्राक्षः" is which compound?|बहुव्रीहिः|द्वन्द्वः;अव्ययीभावः|whose eyes are a thousand
"वृत्वा" means|having covered|to cover;covered by
"अतिष्ठत्" comes from|स्था|अस्;दिश्|stand
"भूमिम्" is which case?|case 2|case 1;case 6|the earth
"विश्वतः" means|on every side|once;never''','Verses')
if __name__=='__main__':
    bad=[];seen=0
    for c in COURSE:
        for l in c['levels']:
            if 'items' not in l: continue
            q=[i[0]+i[3] for i in l['items']]; 
            if len(q)!=len(set(q)): print('DUP',l['code'])
            for i in l['items']:
                seen+=1
                if i[1] in i[2] or len(i[2])<1 or len(set(i[2]))!=len(i[2]): print('WRONGS',l['code'],i)
    print('items',seen,'lessons',sum(len(c['levels']) for c in COURSE),[ (c['k'],len(c['levels'])) for c in COURSE])
    # are all words of whole sentences real? (sentences and right answers, not wrong options)
    unk={}
    for c in COURSE:
        if c['k'] in('gcase','guse','groot','gsentence','gsmall','gread','gnumber','gsuffix','gcompound'):
            for l in c['levels']:
                for i in l['items']:
                    t=(i[0].replace('____',' ')+' '+i[1]+' '+' '.join(l.get('text',[]))) if re.search('[।?]',i[0]) or c['k']=='gread' else i[1]
                    for w in words(t):
                        if not known(w): unk.setdefault(l['code'],set()).add(w)
    for k,v in unk.items(): print(k,sorted(v))
