# Svenska delen: övningar på svenska (eget innehåll skrivet för Språkkompassen).
# Samma form som de engelska övningarna i innehall.py, så att samma kod (ova.js) kan visa båda.

# BYGG MENINGAR: (mening, bildstöd). Orden blandas och eleven drar dem till rätt plats.
# Stor bokstav och punkt visar var meningen börjar och slutar.
SV_MENINGAR = {
    1: [
        ('Jag har en katt.', '🐱'),
        ('Vi äter lunch.', '🍽️'),
        ('Solen skiner idag.', '☀️'),
        ('Bussen är sen.', '🚌'),
        ('Jag gillar musik.', '🎵'),
        ('Hunden springer fort.', '🐕'),
        ('Det regnar ute.', '🌧️'),
        ('Boken ligger på bordet.', '📖'),
    ],
    2: [
        ('Jag åker buss till skolan.', '🚌'),
        ('Efter skolan spelar vi fotboll.', '⚽'),
        ('Kan jag få ett glas vatten?', '🥛'),
        ('Vi har idrott på tisdagar.', '🏃'),
        ('Jag behöver hjälp med uppgiften.', '✋'),
        ('Biblioteket stänger klockan fyra.', '🕓'),
        ('Min bror tycker om att rita.', '🎨'),
        ('Hon läser en bok i soffan.', '🛋️'),
    ],
    3: [
        ('Igår gick vi till museet med klassen.', '🏛️'),
        ('När det regnar stannar jag hellre inne.', '☔'),
        ('Jag kan inte komma eftersom jag är sjuk.', '🤒'),
        ('Om du vill kan vi plugga tillsammans.', '📚'),
        ('På lördag ska vi hälsa på min mormor.', '👵'),
        ('Han sa att han inte hade gjort läxan.', '📝'),
        ('Varje morgon dricker jag ett glas juice.', '🧃'),
        ('Efter lunchen brukar vi gå en promenad.', '🚶'),
    ],
}

# LÄSFÖRSTÅELSE: rätt svar står först, ordningen blandas på sidan.
SV_LASTEXTER = [
    dict(id='morgon', niva=1, titel='En vanlig morgon', text=(
        'Klockan är sju. Noor vaknar och tittar ut genom fönstret. Det snöar! '
        'Hon äter frukost i köket: en smörgås med ost och ett glas mjölk. '
        'Sedan tar hon på sig en varm jacka, mössa och vantar. Bussen går kvart över sju. '
        'Noor kommer till skolan i tid. Första lektionen är bild, och det är hennes favoritämne.'),
        fragor=[
            ('Vad är klockan när Noor vaknar?', ['Sju', 'Åtta', 'Sex', 'Halv sju']),
            ('Hur är vädret?', ['Det snöar', 'Det regnar', 'Solen skiner', 'Det blåser']),
            ('Vad dricker Noor till frukost?', ['Mjölk', 'Juice', 'Te', 'Vatten']),
            ('Vilket ämne tycker Noor mest om?', ['Bild', 'Matematik', 'Musik', 'Idrott']),
        ]),
    dict(id='utflykt', niva=2, titel='Utflykten', text=(
        'I fredags åkte klass 8A på utflykt till ett naturreservat utanför staden. Alla skulle ha med sig matsäck och bra skor. '
        'Läraren hade delat in klassen i grupper om fyra. Varje grupp fick en karta och fem frågor om växter och djur. '
        'Leos grupp hittade en gammal ek som var över tvåhundra år. Efter lunchen började det regna, '
        'så klassen gick tillbaka till bussen tidigare än planerat. Ändå tyckte de flesta att det var en rolig dag.'),
        fragor=[
            ('Vart åkte klassen?', ['Till ett naturreservat', 'Till ett museum', 'Till stranden', 'Till en simhall']),
            ('Hur många var det i varje grupp?', ['Fyra', 'Fem', 'Tre', 'Sex']),
            ('Vad hittade Leos grupp?', ['En gammal ek', 'En räv', 'En karta', 'En sjö']),
            ('Varför gick klassen tillbaka tidigare?', ['Det började regna', 'Bussen kom tidigt', 'Någon blev sjuk', 'De var hungriga']),
        ]),
    dict(id='skolgarden', niva=3, titel='Den nya skolgården', text=(
        'Elevrådet på Lindskolan har länge önskat sig en bättre skolgård. I höstas fick alla elever skriva förslag på lappar, '
        'som samlades i en låda utanför matsalen. Det kom in nästan trehundra förslag. De vanligaste önskemålen var fler sittplatser, '
        'en plats för basket och mer grönska. Rektorn förklarade att skolan inte hade råd med allt på en gång. '
        'Därför bestämde man att bygga i två steg. Först byggs bänkar och planteras träd, och nästa år kommer en basketplan. '
        'Många elever är nöjda, men några tycker att det tar för lång tid.'),
        fragor=[
            ('Hur samlades förslagen in?', ['På lappar i en låda', 'Via mejl', 'På ett möte', 'I en enkät på datorn']),
            ('Ungefär hur många förslag kom in?', ['Nästan trehundra', 'Ungefär trettio', 'Över tusen', 'Exakt hundra']),
            ('Varför byggs skolgården i två steg?', ['Skolan har inte råd med allt på en gång', 'Eleverna kunde inte bestämma sig',
                                                     'Det var för kallt på vintern', 'Rektorn ville ha basketplanen först']),
            ('Vad tycker några elever?', ['Att det tar för lång tid', 'Att bänkarna är fula', 'Att träden är onödiga', 'Att basket är tråkigt']),
        ]),
]

# HÖRFÖRSTÅELSE: läses upp av datorns svenska röst. Viktiga ord förklaras på enkel svenska innan man lyssnar.
SV_HORTEXTER = [
    dict(id='affaren', niva=1, titel='I mataffären',
         nyckelord=[('handla', 'köpa saker i en affär'), ('kostar', 'så mycket pengar behövs'), ('kronor', 'svenska pengar'),
                    ('betala med kort', 'betala med bankkort, inte med sedlar')], text=(
        'Hej! Jag heter Sam. Idag handlar jag mat med min pappa. Vi köper bröd, mjölk och sex ägg. '
        'Jag vill också ha bananer. Allt kostar hundratjugo kronor. Pappa betalar med kort.'),
        fragor=[
            ('Vem handlar Sam med?', ['Sin pappa', 'Sin mamma', 'Sin kompis', 'Sin syster']),
            ('Hur många ägg köper de?', ['Sex', 'Tio', 'Tolv', 'Tre']),
            ('Vilken frukt vill Sam ha?', ['Bananer', 'Äpplen', 'Päron', 'Apelsiner']),
            ('Hur mycket kostar allt?', ['Hundratjugo kronor', 'Hundra kronor', 'Tvåhundra kronor', 'Tolv kronor']),
        ]),
    dict(id='meddelande', niva=2, titel='Ett röstmeddelande',
         nyckelord=[('flyttas', 'blir en annan dag'), ('i stället', 'som ersättning'), ('miniräknare', 'en liten maskin för att räkna'),
                    ('plugga', 'studera, läsa på'), ('passar', 'fungerar för dig')], text=(
        'Hej Mira, det är Jonas. Jag ringer om matteprovet på torsdag. Läraren sa idag att provet flyttas till fredag i stället, efter lunch. '
        'Vi får använda miniräknare, men inte formelbladet. Ska vi plugga tillsammans på biblioteket i morgon klockan tre? '
        'Skicka ett sms och säg om det passar. Hej då!'),
        fragor=[
            ('Vilken dag blir provet?', ['Fredag', 'Torsdag', 'Onsdag', 'Måndag']),
            ('Vad får eleverna använda på provet?', ['Miniräknare', 'Formelbladet', 'Mobilen', 'Boken']),
            ('Var vill Jonas plugga?', ['På biblioteket', 'Hemma', 'I matsalen', 'I parken']),
            ('Hur ska Mira svara?', ['Skicka ett sms', 'Ringa tillbaka', 'Skicka ett mejl', 'Säga det i skolan']),
        ]),
    dict(id='skolradio', niva=3, titel='Veckans skolradio',
         nyckelord=[('studiedag', 'en dag då lärarna arbetar och eleverna är lediga'), ('författare', 'en person som skriver böcker'),
                    ('mentor', 'en lärare som har extra ansvar för dig'), ('leverans', 'varor som kommer till skolan'),
                    ('omröstning', 'alla får rösta om något')], text=(
        'God morgon och välkomna till veckans skolradio. Först lite om veckan som kommer. På onsdag är det studiedag, '
        'vilket betyder att eleverna är lediga medan lärarna planerar. På torsdag kommer en författare och berättar om hur det är '
        'att skriva böcker för unga. Den som vill ställa frågor kan lämna dem till sin mentor senast på tisdag. '
        'Matsalen meddelar också att fredagens soppa byts mot lasagne, eftersom det kom fel leverans. '
        'Till sist: glöm inte omröstningen om ett nytt namn på skolans café. Rösta i lådan vid entrén.'),
        fragor=[
            ('Varför är eleverna lediga på onsdag?', ['Det är studiedag', 'Det är en helgdag', 'Skolan ska repareras', 'Lärarna är sjuka']),
            ('Vem kommer till skolan på torsdag?', ['En författare', 'En idrottsstjärna', 'En polis', 'En musiker']),
            ('Varför byts soppan mot lasagne?', ['Det kom fel leverans', 'Eleverna ville det', 'Soppan tog slut', 'Kocken var sjuk']),
            ('Var röstar man om caféets namn?', ['I lådan vid entrén', 'På datorn', 'Hos sin mentor', 'I matsalen']),
        ]),
]

# SÄG DET MED ORD: fri ordtavla. Eleven drar ord till en rad och kan låta datorn läsa upp eller visa meningen stort.
ORDTAVLA = {
    'sv': [
        ('Vem?', ['jag', 'du', 'vi', 'läraren', 'min kompis']),
        ('Gör', ['vill', 'behöver', 'kan', 'ha', 'förstår', 'har', 'gillar', 'är']),
        ('Vad?', ['hjälp', 'en paus', 'mer tid', 'vatten', 'gå på toaletten', 'sitta här', 'jobba själv', 'jobba i grupp',
                  'uppgiften', 'frågan', 'trött', 'klar']),
        ('Små ord', ['inte', 'och', 'men', 'också', 'nu', 'sen', 'snälla', 'tack', 'ja', 'nej', '?', '.']),
    ],
    'en': [
        ('Who?', ['I', 'you', 'we', 'the teacher', 'my friend']),
        ('Do', ['want', 'need', 'can', 'understand', 'have', 'like', 'am', 'is', "don't", "can't"]),
        ('What?', ['help', 'a break', 'more time', 'some water', 'to go to the toilet', 'to sit here', 'to work alone',
                   'to work in a group', 'the task', 'the question', 'tired', 'ready']),
        ('Small words', ['not', 'and', 'but', 'too', 'now', 'later', 'please', 'thank you', 'yes', 'no', '?', '.']),
    ],
}
