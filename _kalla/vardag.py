# Vardagsengelska: korta lektioner med dialog, fraser och interaktiva övningar.
# Egna dialoger och övningar (inspirerade av ämnena i en nybörjarkurs, inte kopierade).
# Övningar: rätt svar står FÖRST i alt (blandas på sidan).
#   V(fråga, alt)              välj rätt svar (frågan på engelska)
#   S(fråga, alt)              välj rätt svar (frågan på svenska, svaren på engelska)
#   L(text, alt)               lyssna (datorns brittiska röst) och välj rätt svenska betydelse
#   LT(text, alt)              lyssna och välj rätt siffror/tid/pris
#   K(tim, min, alt)           klocka: vad är klockan?
#   P(scen, prep, fraga, alt)  bild med katt: välj rätt preposition (scen = 'bord' eller 'lada')
#   B(emoji, fraga, alt)       bild (emoji) och fråga


def V(q, alt): return dict(typ='val', q=q, qlang='en', alt=alt, altlang='en')
def S(q, alt): return dict(typ='val', q=q, qlang='sv', alt=alt, altlang='en')
def SV(q, alt): return dict(typ='val', q=q, qlang='sv', alt=alt, altlang='sv')
def L(text, alt): return dict(typ='lyssna', ljud=text, alt=alt, altlang='sv')
def LT(text, alt): return dict(typ='lyssna', ljud=text, alt=alt, altlang='')
def K(h, m, alt): return dict(typ='klocka', h=h, m=m, alt=alt, altlang='en')
def P(scen, prep, q, alt): return dict(typ='prep', scen=scen, prep=prep, q=q, qlang='en', alt=alt, altlang='en')
def B(emoji, q, alt): return dict(typ='bild', emoji=emoji, q=q, qlang='en', alt=alt, altlang='en')


LEKTIONER = [
    dict(id='halsa', farg='bla', emoji='👋', namn=('Hälsa och presentera dig', 'Greetings and introductions'),
         mal=('Säga hej, presentera dig och fråga hur någon mår.', 'Say hello, introduce yourself and ask how someone is.'),
         dialog=[
             ('Sara', "Hi! I'm Sara. What's your name?", 'Hej! Jag heter Sara. Vad heter du?'),
             ('Adam', 'Hello, Sara. My name is Adam.', 'Hej Sara. Jag heter Adam.'),
             ('Sara', 'Nice to meet you, Adam. Are you new here?', 'Trevligt att träffas, Adam. Är du ny här?'),
             ('Adam', "Yes, I am. I'm in class 7B.", 'Ja, det är jag. Jag går i 7B.'),
             ('Sara', 'Me too! This is my friend Leo.', 'Jag också! Det här är min kompis Leo.'),
             ('Leo', 'Hi, Adam. How are you?', 'Hej Adam. Hur mår du?'),
             ('Adam', "I'm fine, thanks. And you?", 'Jag mår bra, tack. Och du?'),
             ('Leo', "I'm good, thanks.", 'Jag mår bra, tack.'),
         ],
         fraser=[('Good morning.', 'God morgon.'), ('Good afternoon.', 'God eftermiddag.'), ('Good evening.', 'God kväll.'),
                 ('Nice to meet you.', 'Trevligt att träffas.'), ('Excuse me.', 'Ursäkta.'), ('Thank you very much.', 'Tack så mycket.'),
                 ('See you later!', 'Vi ses senare!'), ('Goodbye.', 'Hej då.')],
         ovning=[
             V("What's your name?", ['My name is Adam.', "I'm fine, thanks.", "I'm twelve.", 'Nice to meet you.']),
             V('How are you?', ["I'm fine, thanks.", 'My name is Leo.', "I'm in class 7B.", 'Goodbye.']),
             V('Nice to meet you.', ['Nice to meet you, too.', 'Yes, I am.', 'Good evening.', "I'm Adam."]),
             V('I ___ new here.', ['am', 'is', 'are', 'be']),
             V('She ___ my friend.', ['is', 'am', 'are', 'be']),
             SV('Vad betyder "Excuse me"?', ['Ursäkta', 'Tack', 'Hej då', 'Välkommen']),
             L('See you later!', ['Vi ses senare!', 'God morgon!', 'Tack så mycket!', 'Trevligt att träffas!']),
             L('Good evening.', ['God kväll.', 'God morgon.', 'God eftermiddag.', 'God natt.']),
         ]),
    dict(id='siffror', farg='mint', emoji='🔢', namn=('Siffror och ålder', 'Numbers and age'),
         mal=('Räkna, säga hur gammal du är och ge ditt telefonnummer.', 'Count, say how old you are and give your phone number.'),
         dialog=[
             ('Mia', 'How old are you, Omar?', 'Hur gammal är du, Omar?'),
             ('Omar', "I'm thirteen. And you?", 'Jag är tretton. Och du?'),
             ('Mia', "I'm fourteen. What's your phone number?", 'Jag är fjorton. Vad har du för telefonnummer?'),
             ('Omar', "It's oh seven oh, four eight two, one five nine three.", 'Det är 070-482 15 93.'),
             ('Mia', 'Thanks! How many students are in your class?', 'Tack! Hur många elever går i din klass?'),
             ('Omar', 'There are twenty-five students.', 'Det är tjugofem elever.'),
         ],
         fraser=[('thirteen – thirty', '13 – 30'), ('fifteen – fifty', '15 – 50'), ('eighteen – eighty', '18 – 80'),
                 ('twenty-one', '21'), ('a hundred', '100'), ('How old are you?', 'Hur gammal är du?'),
                 ("I'm thirteen (years old).", 'Jag är tretton (år).'), ('How many …?', 'Hur många …?')],
         ovning=[
             LT('thirteen', ['13', '30', '3', '33']),
             LT('fifty', ['50', '15', '5', '55']),
             LT('seventy-two', ['72', '27', '62', '77']),
             LT('eighteen', ['18', '80', '8', '81']),
             S('Hur skrivs 40 på engelska?', ['forty', 'fourty', 'fourteen', 'four']),
             V('How old are you?', ["I'm thirteen.", 'I have thirteen years.', "It's thirteen o'clock.", "I'm fine."]),
             V('There ___ twenty students in my class.', ['are', 'is', 'am', 'have']),
             SV('Vad betyder "How many?"', ['Hur många?', 'Hur gammal?', 'Hur mycket kostar?', 'Hur mår du?']),
         ]),
    dict(id='vagen', farg='terra', emoji='🧭', namn=('Fråga om vägen', 'Asking for directions'),
         mal=('Fråga var något ligger och förstå vägbeskrivningar.', 'Ask where something is and understand directions.'),
         dialog=[
             ('Ella', 'Excuse me, where is the library?', 'Ursäkta, var ligger biblioteket?'),
             ('Man', 'Go straight on and turn left at the traffic lights.', 'Gå rakt fram och sväng vänster vid trafikljusen.'),
             ('Ella', 'Is it far?', 'Är det långt?'),
             ('Man', "No, it's about five minutes. It's next to the bank.", 'Nej, ungefär fem minuter. Det ligger bredvid banken.'),
             ('Ella', 'Thank you very much!', 'Tack så mycket!'),
             ('Man', "You're welcome.", 'Ingen orsak.'),
         ],
         fraser=[('Turn left.', 'Sväng vänster.'), ('Turn right.', 'Sväng höger.'), ('Go straight on.', 'Gå rakt fram.'),
                 ('on the left / on the right', 'på vänster / höger sida'), ('opposite', 'mittemot'), ('next to', 'bredvid'),
                 ('at the corner', 'i hörnet'), ('Is it far?', 'Är det långt?')],
         ovning=[
             B('⬅️', 'What do you say?', ['Turn left.', 'Turn right.', 'Go straight on.', 'Go back.']),
             B('➡️', 'What do you say?', ['Turn right.', 'Turn left.', 'Go straight on.', 'Stop.']),
             B('⬆️', 'What do you say?', ['Go straight on.', 'Turn left.', 'Turn right.', 'Go back.']),
             V('Where is the station?', ["It's on the right, next to the bank.", 'Yes, it is.', "I'm fine, thanks.", "It's five o'clock."]),
             V('Is it far?', ["No, it's about five minutes.", 'Yes, I am.', "It's left.", 'Thank you.']),
             V('Thank you very much!', ["You're welcome.", 'Excuse me.', 'Go straight on.', 'Nice to meet you.']),
             SV('Vad betyder "opposite"?', ['mittemot', 'bredvid', 'bakom', 'nära']),
             L('Turn right at the traffic lights.', ['Sväng höger vid trafikljusen.', 'Sväng vänster vid trafikljusen.', 'Gå rakt fram till trafikljusen.', 'Stanna vid trafikljusen.']),
         ]),
    dict(id='var', farg='gul', emoji='🐱', namn=('Var är katten? Prepositioner', 'Where is the cat? Prepositions'),
         mal=('Säga var saker finns: in, on, under, next to, behind …', 'Say where things are: in, on, under, next to, behind …'),
         dialog=[
             ('Liam', 'Mum, where is my phone?', 'Mamma, var är min mobil?'),
             ('Mum', 'Is it on the table?', 'Ligger den på bordet?'),
             ('Liam', "No, it isn't.", 'Nej, det gör den inte.'),
             ('Mum', 'Look under your bed.', 'Titta under din säng.'),
             ('Liam', "It isn't there.", 'Den är inte där.'),
             ('Mum', 'What about in your bag?', 'Än i din väska då?'),
             ('Liam', "Yes! It's in my bag. Thanks, Mum!", 'Ja! Den är i min väska. Tack, mamma!'),
         ],
         fraser=[('in', 'i'), ('on', 'på'), ('under', 'under'), ('next to', 'bredvid'), ('behind', 'bakom'),
                 ('in front of', 'framför'), ('between', 'mellan'), ("Where is …?", 'Var är …?')],
         ovning=[
             P('lada', 'in', 'The cat is ___ the box.', ['in', 'on', 'under', 'behind']),
             P('bord', 'on', 'The cat is ___ the table.', ['on', 'in', 'under', 'next to']),
             P('bord', 'under', 'The cat is ___ the table.', ['under', 'on', 'in', 'behind']),
             P('bord', 'next to', 'The cat is ___ the table.', ['next to', 'on', 'under', 'in front of']),
             P('lada', 'behind', 'The cat is ___ the box.', ['behind', 'in front of', 'in', 'on']),
             P('lada', 'in front of', 'The cat is ___ the box.', ['in front of', 'behind', 'in', 'under']),
             SV('Vad betyder "between"?', ['mellan', 'bakom', 'bredvid', 'framför']),
             L('The book is under the chair.', ['Boken ligger under stolen.', 'Boken ligger på stolen.', 'Boken ligger bredvid stolen.', 'Stolen står under boken.']),
         ]),
    dict(id='klockan', farg='lila', emoji='🕒', namn=('Klockan och veckodagar', 'Time and days'),
         mal=('Fråga och säga vad klockan är, och använda veckodagarna.', 'Ask and tell the time, and use the days of the week.'),
         dialog=[
             ('Noah', "What's the time, please?", 'Vad är klockan?'),
             ('Ava', "It's half past eight.", 'Den är halv nio.'),
             ('Noah', "Oh no! I'm late for school.", 'Åh nej! Jag är sen till skolan.'),
             ('Ava', 'What lesson have you got?', 'Vilken lektion har du?'),
             ('Noah', 'English. It starts at a quarter to nine.', 'Engelska. Den börjar kvart i nio.'),
             ('Ava', 'Hurry up!', 'Skynda dig!'),
         ],
         fraser=[("It's three o'clock.", 'Klockan är tre.'), ('quarter past three', 'kvart över tre'),
                 ('half past three', 'halv FYRA (OBS!)'), ('quarter to four', 'kvart i fyra'),
                 ('Monday, Tuesday, Wednesday', 'måndag, tisdag, onsdag'), ('Thursday, Friday', 'torsdag, fredag'),
                 ('Saturday, Sunday', 'lördag, söndag'), ('What day is it today?', 'Vilken dag är det idag?')],
         ovning=[
             K(8, 30, ['half past eight', 'half past nine', 'quarter past eight', "eight o'clock"]),
             K(3, 15, ['quarter past three', 'quarter to three', 'half past three', 'quarter past four']),
             K(10, 45, ['quarter to eleven', 'quarter past ten', 'quarter to ten', 'half past ten']),
             K(6, 0, ["six o'clock", "twelve o'clock", 'half past six', 'quarter to six']),
             S('Hur säger man "halv fem"?', ['half past four', 'half past five', 'quarter past four', 'quarter to five']),
             V('Which day comes after Tuesday?', ['Wednesday', 'Thursday', 'Monday', 'Sunday']),
             LT("It's a quarter to ten.", ['09:45', '10:15', '10:45', '09:15']),
             L('Saturday', ['lördag', 'söndag', 'tisdag', 'torsdag']),
         ]),
    dict(id='familj', farg='rod', emoji='👨‍👩‍👧', namn=('Beskriva människor och familj', 'Describing people and family'),
         mal=('Berätta om din familj och beskriva hur någon ser ut och är.', 'Talk about your family and describe what people look like.'),
         dialog=[
             ('Tom', 'Who is that in the photo?', 'Vem är det på fotot?'),
             ('Lina', "That's my sister, Nora.", 'Det är min syster Nora.'),
             ('Tom', "She's tall! How old is she?", 'Hon är lång! Hur gammal är hon?'),
             ('Lina', "She's sixteen. She has got long dark hair and brown eyes.", 'Hon är sexton. Hon har långt mörkt hår och bruna ögon.'),
             ('Tom', 'And who is the man with glasses?', 'Och vem är mannen med glasögon?'),
             ('Lina', "That's my uncle. He's very funny.", 'Det är min farbror. Han är jätterolig.'),
         ],
         fraser=[('tall – short', 'lång – kort'), ('young – old', 'ung – gammal'), ('kind', 'snäll'), ('funny', 'rolig'),
                 ('long / short / curly hair', 'långt / kort / lockigt hår'), ('blue eyes', 'blå ögon'),
                 ('aunt / uncle', 'faster, moster / farbror, morbror'), ('cousin', 'kusin')],
         ovning=[
             SV('Vad betyder "kind"?', ['snäll', 'rolig', 'lång', 'ung']),
             V('She ___ got blue eyes.', ['has', 'have', 'is', 'are']),
             V("My father's sister is my ___.", ['aunt', 'uncle', 'cousin', 'grandmother']),
             B('👶', 'The baby is very ___.', ['young', 'old', 'tall', 'funny']),
             V('What is the opposite of "tall"?', ['short', 'long', 'kind', 'curly']),
             V('Who is that?', ["That's my brother.", "It's on the table.", "I'm fine.", "It's ten o'clock."]),
             L('He has got short curly hair.', ['Han har kort lockigt hår.', 'Han har långt rakt hår.', 'Hon har kort lockigt hår.', 'Han har korta bruna ögon.']),
             L('My cousin is very funny.', ['Min kusin är jätterolig.', 'Min kusin är jättesnäll.', 'Min farbror är jätterolig.', 'Min kusin är jättelång.']),
         ]),
    dict(id='cafe', farg='gron', emoji='☕', namn=('På kafé och i affären', 'At the café and in the shop'),
         mal=('Beställa, fråga vad något kostar och vara artig.', 'Order, ask how much something costs and be polite.'),
         dialog=[
             ('Staff', 'Hi! Can I help you?', 'Hej! Kan jag hjälpa dig?'),
             ('Zoe', 'Yes, can I have a hot chocolate, please?', 'Ja, kan jag få en varm choklad, tack?'),
             ('Staff', 'Small or large?', 'Liten eller stor?'),
             ('Zoe', 'Small, please. And a cinnamon bun.', 'Liten, tack. Och en kanelbulle.'),
             ('Staff', 'Would you like anything else?', 'Vill du ha något mer?'),
             ('Zoe', 'No, thank you. How much is it?', 'Nej tack. Hur mycket kostar det?'),
             ('Staff', "That's four pounds fifty.", 'Det blir fyra pund och femtio.'),
             ('Zoe', 'Here you are.', 'Varsågod.'),
             ('Staff', 'Thanks. Have a nice day!', 'Tack. Ha en bra dag!'),
         ],
         fraser=[('Can I have …, please?', 'Kan jag få …, tack?'), ("I'd like …", 'Jag skulle vilja ha …'),
                 ('Would you like …?', 'Vill du ha …?'), ('Anything else?', 'Något mer?'), ('How much is it?', 'Hur mycket kostar det?'),
                 ('Here you are.', 'Varsågod. (när du ger något)'), ('Yes, please. / No, thank you.', 'Ja tack. / Nej tack.'),
                 ('Have a nice day!', 'Ha en bra dag!')],
         ovning=[
             V('Would you like some cake?', ['Yes, please.', 'Yes, I am.', 'Here you are.', "I'm fine."]),
             V('How much is it?', ["It's three pounds.", "It's three o'clock.", "I'm three.", "It's on the left."]),
             S('Hur ber du artigt om vatten?', ['Can I have some water, please?', 'Give me water.', 'I want water now.', 'Water for me you.']),
             S('Vad säger du när du räcker över pengarna?', ['Here you are.', "You're welcome.", 'Excuse me.', 'Nice to meet you.']),
             V('Small or large?', ['Small, please.', 'Yes, please.', 'Four pounds.', 'Thank you very much.']),
             LT("That's four pounds fifty.", ['£4.50', '£4.15', '£14.50', '£40.50']),
             L('Would you like anything else?', ['Vill du ha något mer?', 'Vill du ha något att dricka?', 'Kan jag hjälpa dig?', 'Hur mycket kostar det?']),
             L('Have a nice day!', ['Ha en bra dag!', 'Ha en trevlig helg!', 'Vi ses i morgon!', 'God morgon!']),
         ]),
]
