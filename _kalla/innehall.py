# Innehåll för Språkkompassen. Ändra här och kör: python3 _kalla/bygg.py
#
# ORDBANKEN (engelska)
# Varje ord: id = filnamnets början för inspelningarna, us/uk = ordet på amerikansk/brittisk engelska,
# sv = svensk översättning, e = bild (emoji), typ = 'uttal' | 'stavning' | 'ord'.
# Inspelningar läggs i mappen ljud/ som  <id>-us.m4a  och  <id>-uk.m4a  (även .mp3 fungerar).
# Saknas en fil blir knappen grå ("Inspelning kommer") tills filen finns.

TYPER = {
    'uttal':    ('Samma ord, olika uttal', 'Same word, different pronunciation'),
    'stavning': ('Olika stavning', 'Different spelling'),
    'ord':      ('Olika ord', 'Different words'),
}

ORD = [
    # Samma ord, olika uttal
    dict(id='water', us='water', uk='water', sv='vatten', e='💧', typ='uttal'),
    dict(id='tomato', us='tomato', uk='tomato', sv='tomat', e='🍅', typ='uttal'),
    dict(id='banana', us='banana', uk='banana', sv='banan', e='🍌', typ='uttal'),
    dict(id='apple', us='apple', uk='apple', sv='äpple', e='🍎', typ='uttal'),
    dict(id='dance', us='dance', uk='dance', sv='dansa', e='💃', typ='uttal'),
    dict(id='bottle', us='bottle', uk='bottle', sv='flaska', e='🍼', typ='uttal'),
    dict(id='car', us='car', uk='car', sv='bil', e='🚗', typ='uttal'),
    dict(id='schedule', us='schedule', uk='schedule', sv='schema', e='📅', typ='uttal'),
    dict(id='garage', us='garage', uk='garage', sv='garage', e='🏠', typ='uttal'),
    dict(id='often', us='often', uk='often', sv='ofta', e='🔁', typ='uttal'),
    # Olika stavning
    dict(id='color', us='color', uk='colour', sv='färg', e='🎨', typ='stavning'),
    dict(id='favorite', us='favorite', uk='favourite', sv='favorit', e='⭐', typ='stavning'),
    dict(id='center', us='center', uk='centre', sv='centrum, mitt', e='🎯', typ='stavning'),
    dict(id='gray', us='gray', uk='grey', sv='grå', e='🐘', typ='stavning'),
    dict(id='neighbor', us='neighbor', uk='neighbour', sv='granne', e='🏘️', typ='stavning'),
    # Olika ord
    dict(id='elevator', us='elevator', uk='lift', sv='hiss', e='🛗', typ='ord'),
    dict(id='cookie', us='cookie', uk='biscuit', sv='kaka, kex', e='🍪', typ='ord'),
    dict(id='apartment', us='apartment', uk='flat', sv='lägenhet', e='🏢', typ='ord'),
    dict(id='fall', us='fall', uk='autumn', sv='höst', e='🍂', typ='ord'),
    dict(id='truck', us='truck', uk='lorry', sv='lastbil', e='🚚', typ='ord'),
    dict(id='sweater', us='sweater', uk='jumper', sv='tröja', e='🧶', typ='ord'),
    dict(id='trash', us='trash', uk='rubbish', sv='skräp, sopor', e='🗑️', typ='ord'),
    dict(id='candy', us='candy', uk='sweets', sv='godis', e='🍬', typ='ord'),
    dict(id='soccer', us='soccer', uk='football', sv='fotboll', e='⚽', typ='ord'),
    dict(id='pants', us='pants', uk='trousers', sv='byxor', e='👖', typ='ord'),
    dict(id='vacation', us='vacation', uk='holiday', sv='semester, lov', e='🏖️', typ='ord'),
    dict(id='line', us='line', uk='queue', sv='kö', e='🧍', typ='ord'),
    dict(id='fries', us='French fries', uk='chips', sv='pommes frites', e='🍟', typ='ord'),
]

# ORD I SAMMANHANG: exempelmening (brittisk engelska) och en enkel förklaring på engelska för varje ord i ORD.
# Används på ordkorten och i Ordmemory (ord mot förklaring). Ord ska inte läras isolerat.
ORDSTOD = {
    'water': ('Can I have a glass of water, please?', 'You drink it when you are thirsty.'),
    'tomato': ('I put a tomato in my salad.', 'A red, round vegetable for salads.'),
    'banana': ('I eat a banana after school.', 'A long, yellow fruit.'),
    'apple': ('An apple a day keeps the doctor away.', 'A round fruit, red or green.'),
    'dance': ('We dance to music at the party.', 'To move your body to music.'),
    'bottle': ('She fills her bottle with water.', 'You keep drinks in it.'),
    'car': ('My dad drives the car to work.', 'It has four wheels and you drive it.'),
    'schedule': ('Our school schedule changes on Monday.', 'A plan that shows when things happen.'),
    'garage': ('We keep our bikes in the garage.', 'A building where you park a car.'),
    'often': ('I often play football with my friends.', 'Many times.'),
    'color': ('What is your favourite colour?', 'Red, blue and green are examples.'),
    'favorite': ('Pizza is my favourite food.', 'The one you like best.'),
    'center': ('We met in the town centre.', 'The middle of something.'),
    'gray': ('The sky is grey today.', 'The colour between black and white.'),
    'neighbor': ('Our neighbour has a big dog.', 'A person who lives next to you.'),
    'elevator': ('Take the lift to the third floor.', 'It takes you up and down in a building.'),
    'cookie': ('I had a biscuit with my tea.', 'A small, sweet, dry cake.'),
    'apartment': ('They live in a flat in Malmö.', 'A home in a big building.'),
    'fall': ('The leaves fall off the trees in autumn.', 'The season after summer.'),
    'truck': ('A big lorry stopped outside the shop.', 'A large vehicle that carries goods.'),
    'sweater': ('Put on a warm jumper. It is cold.', 'Warm clothes for the top of your body.'),
    'trash': ('Please put the rubbish in the bin.', 'Things you throw away.'),
    'candy': ('We buy sweets on Saturdays.', 'Small, sweet things to eat.'),
    'soccer': ('We play football in the park.', 'A sport where you kick a ball into a goal.'),
    'pants': ('My new trousers are black.', 'Clothes for your legs.'),
    'vacation': ('We went to Spain on holiday.', 'Time away from school or work.'),
    'line': ('There was a long queue at the shop.', 'People waiting one after another.'),
    'fries': ('Can I have fish and chips, please?', 'Long pieces of fried potato.'),
}

# MOTSATSORD: (ord, motsats, svenska för ordet). Övningen visar ett ord och fyra alternativ.
MOTSATSORD = [
    ('hot', 'cold', 'varm'), ('big', 'small', 'stor'), ('happy', 'sad', 'glad'), ('early', 'late', 'tidig'),
    ('open', 'closed', 'öppen'), ('full', 'empty', 'full'), ('cheap', 'expensive', 'billig'), ('easy', 'difficult', 'lätt'),
    ('fast', 'slow', 'snabb'), ('young', 'old', 'ung'), ('heavy', 'light', 'tung'), ('quiet', 'loud', 'tyst'),
    ('tall', 'short', 'lång'), ('clean', 'dirty', 'ren'), ('strong', 'weak', 'stark'), ('first', 'last', 'först'),
    ('always', 'never', 'alltid'), ('buy', 'sell', 'köpa'), ('win', 'lose', 'vinna'), ('remember', 'forget', 'komma ihåg'),
]

# GRADERA ORD: ord på en skala, från minst till mest. Eleven sätter dem i ordning.
GRADERA = [
    dict(fran=('kallast', 'coldest'), till=('varmast', 'hottest'), ord=['freezing', 'cold', 'cool', 'warm', 'hot'], e='🌡️'),
    dict(fran=('minst', 'smallest'), till=('störst', 'biggest'), ord=['tiny', 'small', 'big', 'huge'], e='🐘'),
    dict(fran=('sämst', 'worst'), till=('bäst', 'best'), ord=['terrible', 'bad', 'OK', 'good', 'amazing'], e='⭐'),
    dict(fran=('mest sällan', 'least often'), till=('oftast', 'most often'), ord=['never', 'rarely', 'sometimes', 'often', 'always'], e='🔁'),
    dict(fran=('tystast', 'quietest'), till=('högst', 'loudest'), ord=['whisper', 'talk', 'shout', 'scream'], e='🔊'),
    dict(fran=('minst arg', 'least angry'), till=('argast', 'angriest'), ord=['annoyed', 'angry', 'furious'], e='😠'),
    dict(fran=('långsammast', 'slowest'), till=('snabbast', 'fastest'), ord=['crawl', 'walk', 'jog', 'run', 'sprint'], e='🏃'),
    dict(fran=('minst glad', 'least happy'), till=('gladast', 'happiest'), ord=['miserable', 'sad', 'happy', 'thrilled'], e='😊'),
]

# MINIMALA PAR: två ord som bara skiljer sig i ett ljud. Valda efter ljud som ofta är svåra för svensktalande:
# v/w, s/z, sh/ch, th, korta och långa vokaler. (ord1, emoji1, ord2, emoji2, mening där ordet står som ___)
MINIPAR = [
    ('wine', '🍷', 'vine', '🍇', 'Look at that ___.'),
    ('west', '🧭', 'vest', '🎽', 'Is that the ___?'),
    ('ship', '🚢', 'chip', '🍟', 'I can see a ___.'),
    ('ship', '🚢', 'sheep', '🐑', 'There is a big ___ near the water.'),
    ('three', '3️⃣', 'tree', '🌳', 'I drew a ___ on the paper.'),
    ('think', '🤔', 'sink', '🚰', 'I ___ about it every day.'),
    ('price', '🏷️', 'prize', '🏆', 'What a great ___!'),
    ('cap', '🧢', 'cup', '☕', 'Where is my ___?'),
    ('pen', '🖊️', 'pan', '🍳', 'Can I borrow your ___?'),
    ('bed', '🛏️', 'bad', '👎', 'That is a ___ idea.'),
    ('live', '🏡', 'leave', '🚪', 'We ___ here.'),
    ('full', '🍽️', 'fool', '🤡', "Don't be a ___!"),
    ('jeep', '🚙', 'cheap', '💸', 'That one is ___.'),
    ('fan', '🪭', 'van', '🚐', 'The ___ is white.'),
    ('thin', '🥢', 'tin', '🥫', 'It is very ___.'),
    ('bat', '🦇', 'bath', '🛁', 'There is a ___ in the house!'),
]

# MIN RÖST: färdiga snabbfraser (eleven kan lägga till och ta bort egna; de sparas bara i webbläsaren)
FRASER = [
    'Jag vill svara.',
    'Kan du förklara igen?',
    'Jag behöver en paus.',
    'Ja.',
    'Nej.',
    'Jag vet inte.',
    'Jag förstår inte.',
    'Kan jag få hjälp?',
    'Tack!',
    'Jag är klar.',
    'Jag vill skriva mitt svar i stället.',
    'Får jag gå på toaletten?',
    'Kan du säga det igen?',
    'Kan du prata lite långsammare?',
    'Kan du skriva det på tavlan?',
    'Vad betyder det ordet?',
]

# LÄRARNA som spelar in (namnet visas på uttalsknapparna)
LARARE = {'us': 'Lisa', 'uk': 'Camilla'}

# BYGG MENINGAR: (engelska, svenska) per nivå. Orden blandas och eleven sätter dem i rätt ordning.
MENINGAR = {
    1: [
        ('I like apples.', 'Jag tycker om äpplen.'),
        ('She has a cat.', 'Hon har en katt.'),
        ('We play football.', 'Vi spelar fotboll.'),
        ('The car is red.', 'Bilen är röd.'),
        ('He drinks water.', 'Han dricker vatten.'),
        ('My sister is tall.', 'Min syster är lång.'),
        ('They are at school.', 'De är i skolan.'),
        ('I can swim.', 'Jag kan simma.'),
    ],
    2: [
        ('I go to school by bus.', 'Jag åker till skolan med buss.'),
        ('My brother plays the guitar.', 'Min bror spelar gitarr.'),
        ('We have English on Monday.', 'Vi har engelska på måndag.'),
        ('She is reading a good book.', 'Hon läser en bra bok.'),
        ('The dog is sleeping under the table.', 'Hunden sover under bordet.'),
        ('Can I have some water, please?', 'Kan jag få lite vatten, tack?'),
        ('It is cold in the winter.', 'Det är kallt på vintern.'),
        ('Where do you live?', 'Var bor du?'),
    ],
    3: [
        ("I didn't do my homework yesterday.", 'Jag gjorde inte min läxa igår.'),
        ('We are going to visit our grandparents this weekend.', 'Vi ska hälsa på våra far- och morföräldrar i helgen.'),
        ('Have you ever been to London?', 'Har du någon gång varit i London?'),
        ('She was tired because she went to bed late.', 'Hon var trött eftersom hon gick och lade sig sent.'),
        ('If it rains, we will stay at home.', 'Om det regnar stannar vi hemma.'),
        ('My favourite subject is English, but I also like maths.', 'Mitt favoritämne är engelska, men jag gillar också matte.'),
        ('The film was better than the book.', 'Filmen var bättre än boken.'),
        ('Could you help me with this question?', 'Kan du hjälpa mig med den här frågan?'),
    ],
}

# LÄSFÖRSTÅELSE och HÖRFÖRSTÅELSE: varje fråga har fyra svar, det RÄTTA STÅR FÖRST (de blandas på sidan).
# Hörtexterna kan spelas in: ljud/text-<id>-uk.m4a (Camilla) och ljud/text-<id>-us.m4a (Lisa).
# Finns ingen inspelning läses texten upp med datorns brittiska röst.
LASTEXTER = [
    dict(id='morning', niva=1, titel='My Morning', text=(
        'My name is Emma. I am thirteen years old and I live in Malmö with my mum, my dad and my little brother Leo. '
        'Every morning I get up at seven o\'clock. I eat breakfast in the kitchen. I usually have toast and a glass of orange juice. '
        'Then I take my bike to school. It takes fifteen minutes. My first lesson is maths. I like maths, but my favourite subject is art.'),
        fragor=[
            ('How old is Emma?', ['Thirteen', 'Twelve', 'Fifteen', 'Seven']),
            ('What does Emma usually have for breakfast?', ['Toast and orange juice', 'Cereal and milk', 'Eggs and tea', 'Pancakes']),
            ('How does she get to school?', ['By bike', 'By bus', 'On foot', 'By car']),
            ('What is her favourite subject?', ['Art', 'Maths', 'English', 'Music']),
        ]),
    dict(id='trip', niva=2, titel='The School Trip', text=(
        'Last Friday, class 8B went on a trip to the zoo. The bus left school at half past eight, and the journey took almost an hour. '
        'When they arrived, it started to rain, so the class visited the reptile house first. Omar thought the snakes were scary, but Sara loved them. '
        'After lunch the sun came out, and they watched the penguins being fed. On the way home everybody was tired but happy. '
        'Their teacher said they could write about the trip for homework.'),
        fragor=[
            ('Where did class 8B go?', ['To the zoo', 'To a museum', 'To the beach', 'To a farm']),
            ('Why did they visit the reptile house first?', ['Because it was raining', 'Because it was the closest', 'Because Omar wanted to', 'Because the penguins were asleep']),
            ('What did Sara think of the snakes?', ['She loved them', 'She thought they were scary', 'She did not see them', 'She thought they were boring']),
            ('What was the homework?', ['To write about the trip', 'To draw a penguin', 'To read a book about snakes', 'There was no homework']),
        ]),
    dict(id='hobby', niva=3, titel='A New Hobby', text=(
        'When Jonas moved to a new town, he didn\'t know anyone, and the first weeks felt long and lonely. '
        'One day he saw a poster at the library about a climbing club for teenagers. He had never tried climbing before and was a bit nervous, '
        'but he decided to go anyway. At the first session he could hardly reach the second hold, and his arms were shaking. '
        'However, the other members were friendly and gave him tips. Three months later, Jonas climbs twice a week, '
        'and two of the people from the club have become his best friends. "Trying something new was scary," he says, '
        '"but it was the best decision I have ever made."'),
        fragor=[
            ('How did Jonas feel during his first weeks in the new town?', ['Lonely', 'Excited', 'Angry', 'Busy']),
            ('Where did he find out about the climbing club?', ['On a poster at the library', 'From his teacher', 'On the internet', 'From a neighbour']),
            ('What happened at his first session?', ['He found it very difficult', 'He climbed to the top', 'He hurt his arm', 'He decided to stop']),
            ('What is the main message of the text?', ['Trying new things can change your life', 'Climbing is dangerous', 'Moving is always easy', 'You should only do things you are good at']),
        ]),
]

HORTEXTER = [
    dict(id='cafe', niva=1, titel='At the Café', nyckelord=[('a cup of', 'en kopp'), ('a piece of', 'en bit'), ('hot chocolate', 'varm choklad'), ('altogether', 'sammanlagt'), ('pounds', 'pund (brittiska pengar)')], text=(
        'Hi, I\'m Tom. Today I am at a café with my friend Mia. I would like a cup of hot chocolate and a piece of apple cake. '
        'Mia wants a glass of water and a cheese sandwich. It costs eight pounds altogether.'),
        fragor=[
            ('Who is Tom with?', ['His friend Mia', 'His mum', 'His brother', 'His teacher']),
            ('What does Tom want to drink?', ['Hot chocolate', 'Tea', 'Water', 'Orange juice']),
            ('What does Mia want to eat?', ['A cheese sandwich', 'Apple cake', 'Soup', 'A salad']),
            ('How much does it cost?', ['Eight pounds', 'Five pounds', 'Eighteen pounds', 'Eight dollars']),
        ]),
    dict(id='weekend', niva=2, titel='Weekend Plans', nyckelord=[('free', 'ledig'), ('a match', 'en match'), ('afterwards', 'efteråt'), ('text me back', 'sms:a mig tillbaka'), ('before', 'före')], text=(
        'Hi Sam, it\'s Lily. Are you free on Saturday? There\'s a football match in the park at two o\'clock, and I thought we could go together. '
        'After the match we could get pizza at Luigi\'s. My dad can drive us home afterwards. Text me back before Friday evening, OK? See you!'),
        fragor=[
            ('What day is the football match?', ['Saturday', 'Sunday', 'Friday', 'Monday']),
            ('What time does the match start?', ['At two o\'clock', 'At twelve o\'clock', 'At four o\'clock', 'At ten o\'clock']),
            ('What do they plan to do after the match?', ['Eat pizza', 'Go swimming', 'Watch a film', 'Go shopping']),
            ('When should Sam answer?', ['Before Friday evening', 'On Saturday morning', 'After the match', 'Tomorrow at two']),
        ]),
    dict(id='announcement', niva=3, titel='School Announcement', nyckelord=[('an announcement', 'ett meddelande'), ('cancelled', 'inställd'), ('instead', 'i stället'), ('moved to', 'flyttad till'), ('a packed lunch', 'en matsäck'), ('signed', 'underskriven')], text=(
        'Good morning, everyone. This is an announcement for all students in year nine. Because of the snow, today\'s trip to the science museum has been cancelled. '
        'Instead, you will have normal lessons, but the first lesson will start twenty minutes later than usual, at nine o\'clock. '
        'The trip has been moved to next Thursday. Please remember to bring a packed lunch and the signed letter from your parents. Thank you.'),
        fragor=[
            ('Why was the trip cancelled?', ['Because of the snow', 'Because the museum was closed', 'Because the bus broke down', 'Because a teacher was ill']),
            ('When does the first lesson start today?', ['At nine o\'clock', 'At twenty to nine', 'At ten o\'clock', 'At eight o\'clock']),
            ('When is the new date for the trip?', ['Next Thursday', 'Tomorrow', 'Next Monday', 'Next month']),
            ('What do the students need to bring?', ['A packed lunch and a signed letter', 'Money and a camera', 'A coat and boots', 'Nothing']),
        ]),
]
