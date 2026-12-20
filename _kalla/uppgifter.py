# Tio övningar i båda delarna, med nivå 1–3 (2026-12-20).
# Nivå 1: få ord och bildstöd. Nivå 2: lite längre. Nivå 3: utmaning för den som vill ha mer, färre ledtrådar.
# Allt innehåll är skrivet för Språkkompassen. 'sv' = svenska delen, 'en' = engelska delen.

# 1 BILD OCH ORD: dra ordet till rätt bild. Nivå 1 enkla ord, nivå 2 med en/ett (a/an), nivå 3 verb.
BILD = {
 'sv': {1: [('🐱', 'katt'), ('🐶', 'hund'), ('🍎', 'äpple'), ('🏠', 'hus'), ('🚗', 'bil'), ('📖', 'bok'), ('☀️', 'sol'), ('🪑', 'stol'), ('🍌', 'banan'), ('⚽', 'boll')],
        2: [('👕', 'en tröja'), ('🪟', 'ett fönster'), ('🧦', 'en strumpa'), ('🛏️', 'en säng'), ('✏️', 'en penna'), ('🌳', 'ett träd'), ('🔑', 'en nyckel'),
            ('🎒', 'en ryggsäck'), ('🕰️', 'en klocka'), ('🥚', 'ett ägg')],
        3: [('🏃', 'springa'), ('😴', 'sova'), ('📖', 'läsa'), ('✍️', 'skriva'), ('🍳', 'laga mat'), ('🏊', 'simma'), ('🎤', 'sjunga'), ('🧹', 'städa'),
            ('🚲', 'cykla'), ('🤔', 'tänka')]},
 'en': {1: [('🐱', 'cat'), ('🐶', 'dog'), ('🍎', 'apple'), ('🏠', 'house'), ('🚗', 'car'), ('📖', 'book'), ('☀️', 'sun'), ('🪑', 'chair'), ('🍌', 'banana'), ('⚽', 'ball')],
        2: [('👕', 'a T-shirt'), ('🪟', 'a window'), ('🧦', 'a sock'), ('🛏️', 'a bed'), ('✏️', 'a pencil'), ('🌳', 'a tree'), ('🔑', 'a key'),
            ('🎒', 'a school bag'), ('🕰️', 'a clock'), ('🥚', 'an egg')],
        3: [('🏃', 'run'), ('😴', 'sleep'), ('📖', 'read'), ('✍️', 'write'), ('🍳', 'cook'), ('🏊', 'swim'), ('🎤', 'sing'), ('🧹', 'clean'),
            ('🚲', 'ride a bike'), ('🤔', 'think')]},
}

# 2 LUCKTEXT: ord inom [ ] blir luckor. Nivå 3 har extra ord som inte ska användas.
LUCKTEXT = {
 'sv': {1: [dict(e='🐱', text='Jag har en [katt]. Den är [svart]. Den gillar att [sova].'),
            dict(e='🏫', text='Vi går till [skolan]. Där [läser] vi böcker. Sedan äter vi [lunch].'),
            dict(e='❄️', text='Det är [kallt] ute. Jag tar på mig [mössa] och [vantar].')],
        2: [dict(e='🎮', text='I helgen var jag hos min [kompis]. Vi [spelade] spel och [åt] pizza. Sedan [tittade] vi på en film. Det var en [rolig] dag.'),
            dict(e='⏰', text='Varje morgon [vaknar] jag klockan sju. Jag [borstar] tänderna och äter [frukost]. Bussen [går] kvart över sju, så jag måste [skynda] mig.')],
        3: [dict(text='Igår [började] det snöa på eftermiddagen. Eftersom vägarna var [hala] kom bussen [försenad]. Många elever [missade] första lektionen, '
                      'men läraren [förklarade] att det inte gjorde något. Vi fick i stället [skriva] om vintern.', extra=['snabbt', 'glömde', 'varma']),
            dict(text='När jag [flyttade] till Sverige förstod jag nästan ingen svenska. Det [kändes] ensamt i början. Men efter några månader [började] jag förstå mer, '
                      'och nu [hänger] jag med på lektionerna. Det [viktigaste] är att inte ge [upp].', extra=['ner', 'sämsta', 'slutade'])]},
 'en': {1: [dict(e='🐱', text='I have a [cat]. It is [black]. It likes to [sleep].'),
            dict(e='🏫', text='We go to [school]. We [read] books there. Then we eat [lunch].'),
            dict(e='❄️', text='It is [cold] outside. I put on my [hat] and [gloves].')],
        2: [dict(e='🎮', text='At the weekend I [visited] my friend. We [played] games and [ate] pizza. Then we [watched] a film. It was a [fun] day.'),
            dict(e='⏰', text='Every morning I [wake] up at seven. I [brush] my teeth and have [breakfast]. The bus [leaves] at quarter past seven, so I have to [hurry].')],
        3: [dict(text='Yesterday it [started] snowing in the afternoon. Because the roads were [icy], the bus was [late]. Many students [missed] the first lesson, '
                      'but the teacher [explained] that it didn\'t matter. We had to [write] about winter instead.', extra=['quickly', 'forgot', 'warm']),
            dict(text='When I [moved] to a new country, I hardly understood anything. It [felt] lonely at first. But after a few months I [began] to understand more, '
                      'and now I can [follow] the lessons. The most [important] thing is not to give [up].', extra=['down', 'worst', 'stopped'])]},
}

# 3 SANT ELLER FALSKT: påståenden om läs- och hörtexterna (texternas id). True = sant.
SANT = {
 'sv': {'morgon': [('Noor vaknar klockan sju.', True), ('Det regnar när Noor vaknar.', False), ('Noor går till skolan.', False), ('Noor tycker mest om bild.', True)],
        'utflykt': [('Klassen åkte till ett naturreservat.', True), ('De skulle ha med sig badkläder.', False), ('Varje grupp fick en karta.', True),
                    ('Det regnade hela dagen.', False), ('De flesta tyckte att dagen var rolig.', True)],
        'skolgarden': [('Förslagen samlades i en låda utanför matsalen.', True), ('Det kom in nästan tusen förslag.', False),
                       ('Basketplanen byggs först.', False), ('Skolan bygger i två steg.', True), ('Alla elever är nöjda.', False)],
        'affaren': [('Sam handlar med sin pappa.', True), ('De köper tolv ägg.', False), ('Sam vill ha bananer.', True), ('Pappa betalar med sedlar.', False)],
        'meddelande': [('Provet flyttas till fredag.', True), ('Eleverna får använda formelbladet.', False), ('Jonas vill plugga på biblioteket.', True),
                       ('Mira ska ringa tillbaka.', False)],
        'skolradio': [('Eleverna är lediga på onsdag.', True), ('En musiker kommer på torsdag.', False), ('Frågor lämnas till mentorn senast på tisdag.', True),
                      ('Fredagens lasagne byts mot soppa.', False), ('Man röstar i lådan vid entrén.', True)],
        'gamlaboken': [('Det regnade när Elias var i biblioteket.', True), ('Boken hade ett rött omslag.', False), ('Väggklockan hade stannat.', True),
                       ('Elias hittade en nyckel i boken.', False), ('Fotografiet var från 1968.', True)],
        'anteckningsboken': [('Samira skulle hämta fotografier till en utställning.', True), ('Anteckningsboken låg på bordet.', False),
                             ('Bakom den tredje plankan låg ett kuvert.', True), ('Laget samlade in pengar till en ny idrottshall.', False),
                             ('Brevet visades på utställningen.', True)]},
 'en': {'morning': [('Emma is thirteen years old.', True), ('Emma has a big sister.', False), ('Emma goes to school by bike.', True), ('Her favourite subject is maths.', False)],
        'trip': [('Class 8B went to the zoo.', True), ('It was sunny all day.', False), ('Omar thought the snakes were scary.', True),
                 ('The students had no homework.', False), ('They watched the penguins being fed.', True)],
        'hobby': [('Jonas knew many people in the new town.', False), ('He saw a poster at the library.', True), ('He had climbed many times before.', False),
                  ('The other members gave him tips.', True), ('Jonas climbs twice a week now.', True)],
        'cafe': [('Tom is at a café with his friend Mia.', True), ('Tom wants a cup of tea.', False), ('Mia wants a cheese sandwich.', True), ('It costs eighteen pounds.', False)],
        'weekend': [('The football match is on Saturday.', True), ('The match is in the evening.', False), ('Lily\'s dad can drive them home.', True),
                    ('Sam should answer after the match.', False)],
        'announcement': [('The trip has been cancelled because of the snow.', True), ('The first lesson starts at eight o\'clock.', False),
                         ('The trip has been moved to next Thursday.', True), ('Students must bring money for lunch.', False)]},
}

# 4 SÄTT I ORDNING: stegen står i rätt ordning här och blandas på sidan.
ORDNING = {
 'sv': {1: [dict(namn='Morgon', steg=['⏰ Jag vaknar.', '🪥 Jag borstar tänderna.', '🚌 Jag åker till skolan.']),
            dict(namn='Plantera', steg=['🕳️ Gräv ett hål.', '🌱 Lägg fröet i jorden.', '💧 Vattna.']),
            dict(namn='Middag', steg=['🛒 Vi handlar mat.', '🍳 Vi lagar mat.', '🍽️ Vi äter.']),
            dict(namn='Te', steg=['🔥 Koka vatten.', '🫖 Häll vattnet i en kopp.', '🍵 Drick teet.'])],
        2: [dict(namn='Smörgås', steg=['🍞 Ta fram en brödskiva.', '🧈 Bred på smör.', '🧀 Lägg på ost.', '🍅 Lägg på en skiva tomat.', '😋 Ät smörgåsen.']),
            dict(namn='Brev', steg=['✍️ Skriv brevet.', '✉️ Lägg brevet i ett kuvert.', '🏷️ Skriv adressen på kuvertet.', '📮 Sätt på ett frimärke.', '📬 Lägg brevet i brevlådan.']),
            dict(namn='Bussen', steg=['🚏 Gå till hållplatsen.', '⏳ Vänta på bussen.', '🎫 Visa din biljett.', '💺 Sätt dig.', '🔔 Tryck på knappen före din hållplats.'])],
        3: [dict(namn='Projektet', steg=['Först läste Sara instruktionen noga.', 'Sedan samlade hon allt material hon behövde.', 'Därefter gjorde hon en skiss på papper.',
                                         'När skissen var klar började hon bygga.', 'Till sist visade hon resultatet för klassen.']),
            dict(namn='Försovningen', steg=['Väckarklockan ringde, men Ali stängde av den och somnade om.', 'En halvtimme senare vaknade han med ett ryck.',
                                            'Han klädde på sig så fort han kunde.', 'Han sprang till bussen, men den hade redan gått.',
                                            'Därför fick han gå hela vägen till skolan.', 'Han kom fram precis när lektionen började.'])]},
 'en': {1: [dict(namn='Morning', steg=['⏰ I wake up.', '🪥 I brush my teeth.', '🚌 I go to school.']),
            dict(namn='Planting', steg=['🕳️ Dig a hole.', '🌱 Put the seed in the soil.', '💧 Water it.']),
            dict(namn='Dinner', steg=['🛒 We buy food.', '🍳 We cook.', '🍽️ We eat.']),
            dict(namn='Tea', steg=['🔥 Boil some water.', '🫖 Pour the water into a cup.', '🍵 Drink the tea.'])],
        2: [dict(namn='Sandwich', steg=['🍞 Take a slice of bread.', '🧈 Spread some butter on it.', '🧀 Put some cheese on it.', '🍅 Add a slice of tomato.', '😋 Eat your sandwich.']),
            dict(namn='Letter', steg=['✍️ Write the letter.', '✉️ Put the letter in an envelope.', '🏷️ Write the address on the envelope.', '📮 Put a stamp on it.', '📬 Post the letter.']),
            dict(namn='The bus', steg=['🚏 Walk to the bus stop.', '⏳ Wait for the bus.', '🎫 Show your ticket.', '💺 Sit down.', '🔔 Press the button before your stop.'])],
        3: [dict(namn='The project', steg=['First, Sara read the instructions carefully.', 'Then she collected all the materials she needed.', 'After that, she made a sketch on paper.',
                                           'When the sketch was ready, she started building.', 'Finally, she showed the result to the class.']),
            dict(namn='Oversleeping', steg=['The alarm went off, but Ali switched it off and fell asleep again.', 'Half an hour later he woke up with a start.',
                                            'He got dressed as fast as he could.', 'He ran to the bus stop, but the bus had already left.',
                                            'So he had to walk all the way to school.', 'He arrived just as the lesson started.'])]},
}

# 5 LYSSNA OCH GÖR: saker med namn (bestämd form), beskrivningar (nivå 2). Nivå 3 kombinerar två saker.
SAKER = [('🐱', 'katten', 'the cat'), ('🐶', 'hunden', 'the dog'), ('🍎', 'äpplet', 'the apple'), ('🚗', 'bilen', 'the car'), ('📖', 'boken', 'the book'),
         ('✏️', 'pennan', 'the pencil'), ('⚽', 'bollen', 'the ball'), ('🏠', 'huset', 'the house'), ('🌳', 'trädet', 'the tree'), ('🐦', 'fågeln', 'the bird'),
         ('🛏️', 'sängen', 'the bed'), ('🔑', 'nyckeln', 'the key'), ('🍌', 'bananen', 'the banana'), ('☂️', 'paraplyet', 'the umbrella'), ('🕰️', 'klockan', 'the clock')]
BESKRIV = {
 'sv': [('🐦', 'Tryck på djuret som kan flyga.'), ('🛏️', 'Tryck på det som man sover i.'), ('✏️', 'Tryck på det som man skriver med.'),
        ('🍌', 'Tryck på frukten som är gul.'), ('🔑', 'Tryck på det som man låser upp dörren med.'), ('☂️', 'Tryck på det som man behöver när det regnar.'),
        ('🕰️', 'Tryck på det som visar vad klockan är.'), ('🐶', 'Tryck på djuret som skäller.'), ('⚽', 'Tryck på det som man kan sparka på.'),
        ('🚗', 'Tryck på det som man kör på vägen.'), ('🌳', 'Tryck på det som har löv och grenar.'), ('📖', 'Tryck på det som man läser.')],
 'en': [('🐦', 'Press the animal that can fly.'), ('🛏️', 'Press the thing you sleep in.'), ('✏️', 'Press the thing you write with.'),
        ('🍌', 'Press the fruit that is yellow.'), ('🔑', 'Press the thing you open the door with.'), ('☂️', 'Press the thing you need when it rains.'),
        ('🕰️', 'Press the thing that tells you the time.'), ('🐶', 'Press the animal that barks.'), ('⚽', 'Press the thing you can kick.'),
        ('🚗', 'Press the thing you drive on the road.'), ('🌳', 'Press the thing that has leaves and branches.'), ('📖', 'Press the thing you read.')],
}

# 6 ORDKARTA: sortera orden i grupper. Nivå 1–2 med bildstöd, nivå 3 utan.
ORDKARTA = {
 'sv': {1: [dict(tema='Mat', grupper=[('Frukt', ['🍎 äpple', '🍌 banan', '🍐 päron']), ('Dryck', ['🥛 mjölk', '🧃 juice', '💧 vatten'])]),
            dict(tema='Djur', grupper=[('Husdjur', ['🐱 katt', '🐶 hund', '🐰 kanin']), ('Vilda djur', ['🦁 lejon', '🐻 björn', '🐺 varg'])]),
            dict(tema='Kläder', grupper=[('Sommar', ['🩳 shorts', '🩴 sandaler', '👒 solhatt']), ('Vinter', ['🧣 halsduk', '🧤 vantar', '🥾 kängor'])])],
        2: [dict(tema='Skolan', grupper=[('Ämnen', ['➗ matematik', '🎵 musik', '🏃 idrott']), ('Saker', ['✏️ penna', '📏 linjal', '📓 skrivbok']),
                                         ('Personer', ['🧑‍🏫 lärare', '🧑‍🎓 elev', '🧑‍💼 rektor'])]),
            dict(tema='Hemma', grupper=[('Kök', ['🍳 stekpanna', '🧊 kylskåp', '🥄 sked']), ('Badrum', ['🚿 dusch', '🧼 tvål', '🪥 tandborste']),
                                        ('Sovrum', ['🛏️ säng', '🛋️ kudde', '🚪 garderob'])])],
        3: [dict(tema='Ordklasser', grupper=[('Substantiv', ['bord', 'glädje', 'vatten', 'stad']), ('Verb', ['springa', 'tänka', 'skriva', 'äta']),
                                             ('Adjektiv', ['snabb', 'glad', 'tung', 'mjuk'])]),
            dict(tema='Tid', grupper=[('Förr', ['igår', 'förra veckan', 'i fjol', 'nyss']), ('Nu', ['just nu', 'idag', 'för tillfället', 'i detta ögonblick']),
                                      ('Sedan', ['i morgon', 'nästa vecka', 'snart', 'om ett år'])])]},
 'en': {1: [dict(tema='Food', grupper=[('Fruit', ['🍎 apple', '🍌 banana', '🍐 pear']), ('Drinks', ['🥛 milk', '🧃 juice', '💧 water'])]),
            dict(tema='Animals', grupper=[('Pets', ['🐱 cat', '🐶 dog', '🐰 rabbit']), ('Wild animals', ['🦁 lion', '🐻 bear', '🐺 wolf'])]),
            dict(tema='Clothes', grupper=[('Summer', ['🩳 shorts', '🩴 sandals', '👒 sun hat']), ('Winter', ['🧣 scarf', '🧤 gloves', '🥾 boots'])])],
        2: [dict(tema='School', grupper=[('Subjects', ['➗ maths', '🎵 music', '🏃 PE']), ('Things', ['✏️ pencil', '📏 ruler', '📓 exercise book']),
                                         ('People', ['🧑‍🏫 teacher', '🧑‍🎓 student', '🧑‍💼 head teacher'])]),
            dict(tema='Home', grupper=[('Kitchen', ['🍳 frying pan', '🧊 fridge', '🥄 spoon']), ('Bathroom', ['🚿 shower', '🧼 soap', '🪥 toothbrush']),
                                       ('Bedroom', ['🛏️ bed', '🛋️ pillow', '🚪 wardrobe'])])],
        3: [dict(tema='Word classes', grupper=[('Nouns', ['table', 'happiness', 'water', 'city']), ('Verbs', ['run', 'think', 'write', 'eat']),
                                               ('Adjectives', ['fast', 'happy', 'heavy', 'soft'])]),
            dict(tema='Time', grupper=[('Past', ['yesterday', 'last week', 'last year', 'a moment ago']), ('Now', ['right now', 'today', 'at the moment', 'currently']),
                                       ('Future', ['tomorrow', 'next week', 'soon', 'in a year'])])]},
}

# 7 MENINGSSTARTARE: skriv en kort berättelse med början, mitt och slut. Inga rätt eller fel svar.
STARTARE = {
 'sv': {'delar': ['Början', 'Mitten', 'Slutet'],
        1: [['Det var en gång', 'En dag'], ['Sedan', 'Plötsligt'], ['Till sist', 'På kvällen']],
        2: [['En solig morgon', 'För länge sedan', 'Förra sommaren'], ['Efter en stund', 'Men då', 'Plötsligt hörde'], ['Till slut', 'Efter det', 'Sedan dess']],
        3: [['Ingen kunde ana att', 'Det började som en vanlig dag, men', 'Trots att det regnade'],
            ['Medan alla tittade bort', 'Eftersom ingen visste vad som hänt', 'Det visade sig att'], ['När allt var över', 'Till slut förstod alla att', 'Det enda som fanns kvar var']],
        'teman': [('🐕🌳', 'En hund i parken', ['hund', 'boll', 'springa', 'glad', 'träd', 'leta']), ('🏖️☀️', 'En dag på stranden', ['sol', 'bada', 'sand', 'glass', 'varm', 'vågor']),
               ('🎂🎈', 'Ett kalas', ['tårta', 'present', 'kompisar', 'leka', 'ljus', 'sjunga']), ('❄️⛄', 'En vinterdag', ['snö', 'kall', 'snögubbe', 'mössa', 'åka pulka', 'varm choklad']),
               ('🚀🌕', 'En resa till månen', ['raket', 'stjärnor', 'rymden', 'landa', 'mörkt', 'hem'])]},
 'en': {'delar': ['Beginning', 'Middle', 'End'],
        1: [['Once upon a time', 'One day'], ['Then', 'Suddenly'], ['Finally', 'In the evening']],
        2: [['One sunny morning', 'A long time ago', 'Last summer'], ['After a while', 'But then', 'Suddenly I heard'], ['In the end', 'After that', 'Since then']],
        3: [['Nobody could have guessed that', 'It started like a normal day, but', 'Even though it was raining'],
            ['While everyone was looking away', 'Since nobody knew what had happened', 'It turned out that'], ['When it was all over', 'In the end everyone realised that', 'The only thing left was']],
        'teman': [('🐕🌳', 'A dog in the park', ['dog', 'ball', 'run', 'happy', 'tree', 'look for']), ('🏖️☀️', 'A day at the beach', ['sun', 'swim', 'sand', 'ice cream', 'warm', 'waves']),
               ('🎂🎈', 'A party', ['cake', 'present', 'friends', 'play', 'candles', 'sing']), ('❄️⛄', 'A winter day', ['snow', 'cold', 'snowman', 'hat', 'sledge', 'hot chocolate']),
               ('🚀🌕', 'A trip to the moon', ['rocket', 'stars', 'space', 'land', 'dark', 'home'])]},
}

# 9 STÄLL EN FRÅGA: (svar, fråga, frågeord). Nivå 1–2: välj frågeordet. Nivå 3: bygg hela frågan.
FRAGA = {
 'sv': {1: [('I skolan.', 'Var är du?', 'Var'), ('Min lärare.', 'Vem hjälper dig?', 'Vem'), ('En smörgås.', 'Vad äter du?', 'Vad'),
            ('Klockan åtta.', 'När börjar skolan?', 'När'), ('I Malmö.', 'Var bor du?', 'Var'), ('Min syster.', 'Vem ringer?', 'Vem'),
            ('På lördag.', 'När är kalaset?', 'När'), ('Fotboll.', 'Vad spelar ni?', 'Vad')],
        2: [('Med buss.', 'Hur åker du till skolan?', 'Hur'), ('För att jag är trött.', 'Varför gäspar du?', 'Varför'), ('Tre.', 'Hur många syskon har du?', 'Hur många'),
            ('Den blå.', 'Vilken tröja vill du ha?', 'Vilken'), ('Bra, tack!', 'Hur mår du?', 'Hur'), ('Eftersom det regnar.', 'Varför tar du paraply?', 'Varför'),
            ('Två.', 'Hur många pennor har du?', 'Hur många'), ('Klockan fem.', 'När slutar du idag?', 'När')],
        3: [('Jag har bott här i två år.', 'Hur länge har du bott här?'), ('Hon heter Lina.', 'Vad heter hon?'), ('Vi ska till biblioteket.', 'Vart ska ni?'),
            ('Den kostar femtio kronor.', 'Hur mycket kostar den?'), ('För att bussen var sen.', 'Varför kom du för sent?'),
            ('Jag tycker mest om matte.', 'Vilket ämne tycker du mest om?'), ('Ja, det gör jag. Jag älskar pizza.', 'Gillar du pizza?')]},
 'en': {1: [('At school.', 'Where are you?', 'Where'), ('My teacher.', 'Who helps you?', 'Who'), ('A sandwich.', 'What are you eating?', 'What'),
            ('At eight o\'clock.', 'When does school start?', 'When'), ('In London.', 'Where do you live?', 'Where'), ('My sister.', 'Who is calling?', 'Who'),
            ('On Saturday.', 'When is the party?', 'When'), ('Football.', 'What do you play?', 'What')],
        2: [('By bus.', 'How do you get to school?', 'How'), ('Because I am tired.', 'Why are you yawning?', 'Why'), ('Three.', 'How many cousins do you have?', 'How many'),
            ('The blue one.', 'Which T-shirt do you want?', 'Which'), ('Fine, thanks!', 'How are you?', 'How'), ('Because it is raining.', 'Why are you taking an umbrella?', 'Why'),
            ('Two.', 'How many pencils do you have?', 'How many'), ('At five o\'clock.', 'When do you finish today?', 'When')],
        3: [('I have lived here for two years.', 'How long have you lived here?'), ('Her name is Lina.', 'What is her name?'), ('We are going to the library.', 'Where are you going?'),
            ('It costs five pounds.', 'How much does it cost?'), ('Because the bus was late.', 'Why were you late?'),
            ('I like maths best.', 'Which subject do you like best?'), ('Yes, I do. I love pizza.', 'Do you like pizza?')]},
}
FRAGEORD = {'sv': {1: ['Vem', 'Vad', 'Var', 'När'], 2: ['Vem', 'Vad', 'Var', 'När', 'Hur', 'Varför', 'Vilken', 'Hur många']},
            'en': {1: ['Who', 'What', 'Where', 'When'], 2: ['Who', 'What', 'Where', 'When', 'How', 'Why', 'Which', 'How many']}}

# 10 DIALOG: ('A', replik) är den andra personen. En lista är ditt tur: rätt replik först, sedan två som inte passar.
DIALOG = {
 'sv': {1: [dict(namn='Hälsa', e='👋', rader=[('A', 'Hej! Vad heter du?'), ['Jag heter Sam.', 'Jag är tretton år.', 'Jag bor i Malmö.'],
                                               ('A', 'Hur gammal är du?'), ['Jag är tretton år.', 'Jag heter Sam.', 'Det är tisdag.'],
                                               ('A', 'Vad roligt! Vi ses!'), ['Hej då!', 'God morgon!', 'Varsågod.']]),
            dict(namn='I kiosken', e='🍦', rader=[('A', 'Hej! Vad vill du ha?'), ['En glass, tack.', 'Hej då!', 'Jag mår bra.'],
                                                  ('A', 'Det blir tjugo kronor.'), ['Här är pengarna.', 'Jag heter Sam.', 'Det regnar.'],
                                                  ('A', 'Tack! Ha en bra dag!'), ['Tack, detsamma!', 'Nej, tack.', 'Klockan är tre.']])],
        2: [dict(namn='Fråga om vägen', e='🗺️', rader=[('A', 'Hej, kan jag hjälpa dig?'), ['Ja, tack. Var ligger biblioteket?', 'Nej, jag är inte hungrig.', 'Jag gillar fotboll.'],
                                                       ('A', 'Gå rakt fram och sväng vänster vid kyrkan.'), ['Är det långt härifrån?', 'Vilken färg har kyrkan?', 'Har du en hund?'],
                                                       ('A', 'Nej, det tar ungefär fem minuter.'), ['Tack så mycket för hjälpen!', 'Fem kronor, tack.', 'Jag är fem år.']]),
            dict(namn='Hos skolsköterskan', e='🩺', rader=[('A', 'Hej! Hur mår du idag?'), ['Jag har ont i huvudet.', 'Jag har en penna.', 'Det är fint väder.'],
                                                           ('A', 'Hur länge har du haft ont?'), ['Sedan i morse.', 'I skolan.', 'Två kronor.'],
                                                           ('A', 'Har du druckit något vatten idag?'), ['Nej, inte så mycket.', 'Jag tycker om musik.', 'Hon heter Lina.'],
                                                           ('A', 'Drick ett glas vatten och vila en stund här.'), ['Okej, tack.', 'Ja, jag är tretton.', 'Var är bussen?']])],
        3: [dict(namn='Grupparbetet', e='🧩', rader=[('A', 'Vi måste bestämma vem som gör vad i projektet.'), ['Jag kan ta hand om bilderna, om ni vill.', 'Projektet är blått.', 'Jag åt lunch igår.'],
                                                     ('A', 'Bra! Men när ska vi träffas och jobba?'), ['Passar det på onsdag efter skolan?', 'Vi träffades i somras.', 'Det var roligt igår.'],
                                                     ('A', 'Onsdag funkar inte för mig, jag har träning.'), ['Vad sägs om torsdag i stället?', 'Vilken sport är bäst?', 'Då ses vi på onsdag.'],
                                                     ('A', 'Torsdag går bra. Ska vi ses i biblioteket?'), ['Ja, det låter bra. Vi ses där klockan tre.', 'Nej, jag har ingen bok.', 'Biblioteket är stort.']]),
            dict(namn='Byta en tröja', e='👕', rader=[('A', 'Hej, hur kan jag hjälpa dig?'), ['Jag skulle vilja lämna tillbaka den här tröjan.', 'Jag vill ha en glass.', 'Hur mår du?'],
                                                      ('A', 'Okej. Är det något fel på den?'), ['Ja, den är för liten för mig.', 'Nej, jag har ingen tröja.', 'Den är från i somras.'],
                                                      ('A', 'Har du kvar kvittot?'), ['Ja, här är det.', 'Kvittot är grönt.', 'Nej, jag har ingen tid.'],
                                                      ('A', 'Vill du byta till en större storlek eller få pengarna tillbaka?'), ['Jag vill gärna byta till en större.', 'Jag vill ha en mindre affär.', 'Pengar är viktiga.'],
                                                      ('A', 'Här har du en i storlek L. Något mer?'), ['Nej tack, det var allt.', 'Ja, storlek L.', 'Jag heter L.']])]},
 'en': {1: [dict(namn='Saying hello', e='👋', rader=[('A', 'Hi! What\'s your name?'), ['My name is Sam.', 'I\'m thirteen years old.', 'I live in Malmö.'],
                                                     ('A', 'How old are you?'), ['I\'m thirteen.', 'My name is Sam.', 'It\'s Tuesday.'],
                                                     ('A', 'Nice to meet you! See you!'), ['Bye!', 'Good morning!', 'Here you are.']]),
            dict(namn='At the kiosk', e='🍦', rader=[('A', 'Hello! What would you like?'), ['An ice cream, please.', 'Goodbye!', 'I\'m fine.'],
                                                     ('A', 'That\'s two pounds, please.'), ['Here you are.', 'My name is Sam.', 'It\'s raining.'],
                                                     ('A', 'Thank you! Have a nice day!'), ['Thanks, you too!', 'No, thank you.', 'It\'s three o\'clock.']])],
        2: [dict(namn='Asking the way', e='🗺️', rader=[('A', 'Hi, can I help you?'), ['Yes, please. Where is the library?', 'No, I\'m not hungry.', 'I like football.'],
                                                       ('A', 'Go straight on and turn left at the church.'), ['Is it far from here?', 'What colour is the church?', 'Have you got a dog?'],
                                                       ('A', 'No, it\'s about five minutes away.'), ['Thank you very much for your help!', 'Five pounds, please.', 'I\'m five years old.']]),
            dict(namn='At the school nurse', e='🩺', rader=[('A', 'Hello! How are you feeling today?'), ['I have a headache.', 'I have a pencil.', 'The weather is nice.'],
                                                            ('A', 'How long have you had it?'), ['Since this morning.', 'At school.', 'Two pounds.'],
                                                            ('A', 'Have you had any water today?'), ['No, not much.', 'I like music.', 'Her name is Lina.'],
                                                            ('A', 'Drink a glass of water and rest here for a while.'), ['OK, thank you.', 'Yes, I\'m thirteen.', 'Where is the bus?']])],
        3: [dict(namn='Group project', e='🧩', rader=[('A', 'We need to decide who does what in the project.'), ['I can take care of the pictures, if you like.', 'The project is blue.', 'I had lunch yesterday.'],
                                                      ('A', 'Great! But when shall we meet and work on it?'), ['Does Wednesday after school suit you?', 'We met last summer.', 'It was fun yesterday.'],
                                                      ('A', 'Wednesday doesn\'t work for me, I have training.'), ['How about Thursday instead?', 'Which sport is the best?', 'See you on Wednesday, then.'],
                                                      ('A', 'Thursday is fine. Shall we meet in the library?'), ['Yes, that sounds good. See you there at three.', 'No, I haven\'t got a book.', 'The library is big.']]),
            dict(namn='Returning a jumper', e='👕', rader=[('A', 'Hello, how can I help you?'), ['I\'d like to return this jumper, please.', 'I\'d like an ice cream.', 'How are you?'],
                                                           ('A', 'OK. Is there something wrong with it?'), ['Yes, it\'s too small for me.', 'No, I haven\'t got a jumper.', 'It\'s from last summer.'],
                                                           ('A', 'Have you still got the receipt?'), ['Yes, here it is.', 'The receipt is green.', 'No, I haven\'t got time.'],
                                                           ('A', 'Would you like a bigger size or your money back?'), ['I\'d like to change it for a bigger one, please.', 'I\'d like a smaller shop.', 'Money is important.'],
                                                           ('A', 'Here\'s one in size L. Anything else?'), ['No, thank you. That\'s all.', 'Yes, size L.', 'My name is L.']])]},
}

def upp(spr):
    """Allt för ett språk, som det skickas till sidan (window.UPP)."""
    return dict(bild=BILD[spr], lucka=LUCKTEXT[spr], sant=SANT[spr], ordning=ORDNING[spr],
                saker=[(e, sv if spr == 'sv' else en) for e, sv, en in SAKER], beskriv=BESKRIV[spr], ordkarta=ORDKARTA[spr],
                startare=STARTARE[spr], fraga=FRAGA[spr], frageord=FRAGEORD[spr], dialog=DIALOG[spr])
