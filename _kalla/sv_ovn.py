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
    # Nikolas texter med egna inspelningar (2026-12-20)
    dict(id='gamlaboken', niva=2, titel='Meddelandet i den gamla boken',
         nyckelord=[('avta', 'bli mindre, minska'), ('sliten', 'gammal och använd'), ('veckla ut', 'öppna något som är vikt'),
                    ('springa', 'en smal öppning'), ('rostig', 'har fått rost, är gammal och brun'), ('bevara', 'spara, ta hand om'),
                    ('bibliotekarie', 'en person som arbetar på ett bibliotek'), ('fynd', 'något man har hittat')], text=(
        'Det var en regnig torsdagseftermiddag när Elias bestämde sig för att stanna kvar i skolbiblioteket. Hans kompisar hade redan gått hem, '
        'men Elias väntade på att regnet skulle avta innan han cyklade hem. '
        'Medan han väntade gick han runt bland bokhyllorna. Han tyckte egentligen inte särskilt mycket om att läsa, men ibland kunde gamla böcker vara ganska intressanta. '
        'Längst in i biblioteket hittade han en bok med ett mörkblått omslag. Den såg sliten ut och saknade titel. '
        'När Elias öppnade boken föll ett vikt papper ut på golvet. Han plockade upp det och vecklade försiktigt ut det. På pappret stod det: '
        '”Om du har hittat detta meddelande betyder det att någon äntligen har öppnat boken igen. Leta där tiden står stilla.” '
        'Elias läste meddelandet flera gånger. Vad kunde det betyda? Han funderade en stund och tittade sedan mot bibliotekets gamla väggklocka. '
        'Den hade stannat på tio över tre. '
        'Bakom klockan upptäckte han en liten springa i väggen. Där låg en rostig nyckel och ytterligare en lapp. På den stod det: ”Vissa historier är värda att bevara.” '
        'Nyckeln passade till ett litet skåp längst ner i en bokhylla. När Elias öppnade det hittade han ett gammalt fotografi av skolans första bibliotekarie. '
        'På baksidan stod ett datum från 1968 och en kort hälsning till framtidens elever. '
        'Elias blev förvånad. Han hade trott att han bara skulle vänta ut regnet, men nu hade han upptäckt en liten del av skolans historia. '
        'När han till slut gick hem hade regnet slutat. Han bestämde sig för att berätta om fyndet för sin lärare nästa dag.'),
        fragor=[
            ('Varför stannade Elias kvar i skolbiblioteket?', ['Han väntade på att regnet skulle avta.', 'Han skulle träffa sin lärare.', 'Han hade glömt sina böcker.', 'Han skulle hjälpa bibliotekarien.']),
            ('Hur beskrivs boken som Elias hittar?', ['Den har ett slitet, mörkblått omslag och saknar titel.', 'Den är ny och har ett rött omslag.', 'Den är stor och har många bilder.', 'Den ligger på bibliotekariens skrivbord.']),
            ('Vad händer när Elias öppnar boken?', ['Ett vikt papper faller ut.', 'En nyckel faller ut.', 'Ett fotografi ramlar ut.', 'En annan bok faller ut.']),
            ('Vad betyder ledtråden ”Leta där tiden står stilla”?', ['Att leta vid den gamla väggklockan.', 'Att leta i en historiebok.', 'Att leta utanför skolan.', 'Att leta i klassrummet.']),
            ('Vilken tid visar den gamla klockan?', ['Tio över tre.', 'Fem över tio.', 'Halv fyra.', 'Fem över tre.']),
            ('Vad hittar Elias bakom klockan?', ['En rostig nyckel och en lapp.', 'Ett fotografi och en bok.', 'En gammal karta.', 'En gammal klocka.']),
            ('Vad finns i det lilla skåpet?', ['Ett fotografi av skolans första bibliotekarie.', 'Gamla skolböcker.', 'Ett brev från Elias föräldrar.', 'En samling mynt.']),
            ('Vad kan man dra för slutsats om meddelandet i boken?', ['Någon ville bevara skolans historia för framtiden.', 'Någon ville skrämma eleverna.', 'Någon hade glömt sina läxor.', 'Någon ville sälja gamla böcker.']),
        ]),
    dict(id='anteckningsboken', niva=3, titel='Anteckningsboken i förrådet',
         nyckelord=[('förråd', 'ett rum där man förvarar saker'), ('läktare', 'platser där publiken sitter och tittar'), ('nyfikenheten tog över', 'hon ville så gärna veta mer'),
                    ('understruken', 'med ett streck under'), ('träpanel', 'en vägg av träplankor'), ('omtanke', 'att bry sig om andra'),
                    ('gemenskap', 'att höra ihop med andra'), ('anonym', 'ingen vet vem det gäller')], text=(
        'Det var nästan mörkt när Samira klev av bussen vid den gamla idrottsplatsen. Hon hade egentligen tänkt åka hem direkt efter skolan, '
        'men hennes lärare hade bett henne hämta en låda med fotografier från föreningens förråd. Skolan skulle ordna en utställning om hur området '
        'hade förändrats genom åren, och Samira hade fått ansvar för att välja ut några bilder. '
        'Förrådet låg bakom läktaren, i en låg byggnad som mest verkade användas för att förvara trasiga stolar och gammal utrustning. '
        'Samira låste upp dörren och tände lampan. Den blinkade ett par gånger innan rummet fylldes av ett svagt, gulaktigt sken. '
        'Lådan stod längst in under ett bord. När Samira drog fram den hörde hon något skrapa mot golvet. Det var en tunn anteckningsbok som hade fastnat bakom lådan. '
        'Omslaget var slitet och på framsidan stod ett namn skrivet med blå penna: ”M. Lind, 1989”. '
        'Hon borde ha lagt tillbaka den och gått därifrån, men nyfikenheten tog över. På de första sidorna fanns listor över matcher och träningar. '
        'Längre fram hade någon skrivit om en stormig höstkväll då delar av idrottsplatsens gamla träbyggnad skadades. '
        'Samira kände igen platsen från fotografierna, men hon hade aldrig hört talas om händelsen. '
        'På en sida fanns en mening som var understruken två gånger: ”Det viktigaste finns inte alltid på bilden.” '
        'Under meningen stod en kort anteckning: ”Titta bakom den tredje plankbiten från dörren.” '
        'Samira såg sig omkring. Bakom dörren satt en vägg av träpanel. Hon räknade plankorna och tryckte försiktigt på den tredje. Den rörde sig. '
        'Bakom den låg ett kuvert, skyddat av en genomskinlig plastficka. I kuvertet fanns ett fotografi av ett ungdomslag och ett brev. '
        'Brevet var skrivet av en tidigare tränare. Han berättade att laget hade samlat in pengar för att kunna köpa nya matchtröjor åt en spelare vars familj hade det svårt. '
        'Ingen skulle få veta vem hjälpen var till för. ”Vi ville att alla skulle känna att de hörde hemma här”, stod det i slutet. '
        'Samira blev sittande en stund. Hon hade väntat sig att hitta något spännande eller gammalt, kanske en bortglömd medalj. '
        'I stället hade hon hittat en berättelse om omtanke och gemenskap. Den kändes på något sätt viktigare än själva fotografiet. '
        'Nästa dag tog hon med sig anteckningsboken och brevet till sin lärare. De bestämde att brevet skulle visas på utställningen, '
        'men utan att försöka ta reda på vem spelaren var. Samira valde också ut ett fotografi från samma år. Nu förstod hon vad den understrukna meningen betydde: '
        'en bild kunde visa vilka som var där, men inte alltid vad människor hade gjort för varandra.'),
        fragor=[
            ('Varför åkte Samira till den gamla idrottsplatsen?', ['Hon skulle hämta fotografier till en skolutställning.', 'Hon skulle träffa en kompis efter skolan.', 'Hon hade glömt sin träningsväska i förrådet.', 'Hon skulle hjälpa till att städa läktaren.']),
            ('Hur beskrivs förrådet?', ['Som en låg byggnad där gammal och trasig utrustning förvarades.', 'Som en ny och välordnad byggnad.', 'Som ett stort rum fullt av träningsredskap.', 'Som ett låst rum inne i skolans huvudbyggnad.']),
            ('Vad hittar Samira bakom lådan?', ['En sliten anteckningsbok.', 'En medalj från en gammal turnering.', 'En nyckel med ett namn på.', 'Ett fotografi av en tränare.']),
            ('Vad handlar de första sidorna i anteckningsboken främst om?', ['Matcher och träningar.', 'Skolans historia.', 'Samiras familj.', 'Planer på att bygga en ny idrottshall.']),
            ('Vad upptäcker Samira när hon läser om den stormiga höstkvällen?', ['Att en del av den gamla träbyggnaden hade skadats.', 'Att föreningen hade flyttat till en annan stad.', 'Att laget hade vunnit en viktig match.', 'Att förrådet hade varit stängt i flera år.']),
            ('Varför tror du att meningen ”Det viktigaste finns inte alltid på bilden” var understruken?', ['För att berättelsen bakom ett fotografi kan vara viktigare än det som syns.', 'För att fotografierna var dåligt tagna.', 'För att någon ville påminna sig om att skriva fler anteckningar.', 'För att fotografiet hade försvunnit.']),
            ('Vad hittar Samira bakom den tredje plankbiten?', ['Ett kuvert med ett fotografi och ett brev.', 'En låda med gamla matchtröjor.', 'En lista över alla spelare i föreningen.', 'En medalj och ett gammalt protokoll.']),
            ('Varför samlade ungdomslaget in pengar enligt brevet?', ['För att en spelare skulle få matchtröjor.', 'För att renovera förrådet.', 'För att ordna en avslutningsfest.', 'För att köpa nya bollar till laget.']),
            ('Varför bestämmer Samira och läraren att inte försöka ta reda på vem spelaren var?', ['De vill respektera att hjälpen skulle vara anonym.', 'De tror att namnet redan står på fotografiet.', 'De vill att spelaren ska synas på utställningen.', 'De har inte tid att undersöka saken.']),
            ('Vilket påstående sammanfattar bäst textens budskap?', ['Små handlingar av omtanke kan betyda mycket för andra.', 'Gamla förråd innehåller ofta värdefulla föremål.', 'Det är viktigt att dokumentera alla idrottsresultat.', 'Fotografier berättar alltid hela sanningen om det förflutna.']),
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
