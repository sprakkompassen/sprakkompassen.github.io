# Svenska: Dagens känsla, Skrivstudio och Min inspelning (förhandsvisning för lärare).
# Texter (svenska, engelska). Uppgifterna är på svenska eftersom eleven tränar svenska.

FORHANDS = ('Förhandsvisning för lärare. Sidan är ett utkast och innehållet kan ändras.',
            'Preview for teachers. This page is a draft and the content may change.')

KANSLA = dict(
    id='dagens-kansla', farg='gul',
    om=('En lugn incheckning utan ord. Välj det som passar bäst just nu och skriv några ord till om du vill. '
        'Valet visas stort på skärmen så att du kan vända datorn mot läraren. Inget sparas och inget skickas.',
        'A calm check-in without words. Pick what fits best right now and add a few words if you want. '
        'Your choice is shown large on the screen so you can turn the computer towards the teacher. Nothing is saved or sent.'),
    tips=[('Fråga aldrig "varför?" direkt. Ett lugnt "tack för att du visade" räcker.', 'Never ask "why?" straight away. A calm "thank you for showing me" is enough.'),
          ('Det är alltid okej att välja "Vill inte säga".', 'It is always okay to choose "Don\'t want to say".'),
          ('Kan användas av hela klassen i början av lektionen, eller när någon själv vill.', 'Can be used by the whole class at the start of a lesson, or whenever someone wants.')],
    kanslor=[('😊', 'Glad', 'gul'), ('😌', 'Lugn', 'mint'), ('😴', 'Trött', 'lila'), ('😟', 'Orolig', 'terra'),
             ('😢', 'Ledsen', 'bla'), ('😠', 'Arg', 'rod'), ('🤷', 'Vet inte', 'gron'), ('🫧', 'Vill vara ifred', 'mint'),
             ('🤐', 'Vill inte säga', 'gul')],
    behov=['Jag vill jobba som vanligt.', 'Jag behöver en lugn plats.', 'Jag behöver mer tid.', 'Jag vill ha hjälp.', 'Jag behöver en paus.'],
)

SKRIV = dict(
    id='skrivstudio', farg='mintgron',
    om=('Korta och trygga skrivuppgifter på svenska. Varje uppgift har ord och meningsstartare som stöd. '
        'Du kan låta datorn läsa upp det du har skrivit och får en stjärna för varje klar uppgift. Det finns inga rätt eller fel svar.',
        'Short, safe writing tasks in Swedish. Each task has words and sentence starters as support. '
        'You can let the computer read your text aloud and you get a star for each finished task. There are no right or wrong answers.'),
    tips=[('Ge gärna skriftlig respons, till exempel en kommentar på papper eller i chatten.', 'Give written feedback, for example a comment on paper or in the chat.'),
          ('Börja med de kortaste uppgifterna. Tre meningar räcker.', 'Start with the shortest tasks. Three sentences is enough.'),
          ('Texten sparas bara på datorn där den skrevs, tills någon trycker på Rensa.', 'The text is only saved on the computer where it was written, until someone presses Clear.')],
    uppgifter=[
        dict(id='bild', emoji='🏖️', namn='Beskriv bilden', text='Titta på bilden. Vad ser du? Skriv tre meningar.',
             ord=['sol', 'hav', 'sand', 'varmt', 'blått', 'parasoll', 'vågor'], start=['På bilden ser jag …', 'Det är …', 'Jag tror att …']),
        dict(id='berattelse', emoji='📖', namn='Fortsätt berättelsen', text='Läs början och skriv vad som händer sedan.',
             citat='Det var en vanlig tisdag. När Alva öppnade sitt skåp i skolan låg det ett litet brev där. På kuvertet stod det bara: "Till dig."',
             ord=['plötsligt', 'sedan', 'efter det', 'till slut', 'förvånad', 'glad', 'nyfiken'], start=['Alva öppnade brevet och …', 'Plötsligt …', 'Till slut …']),
        dict(id='kompis', emoji='💬', namn='Svara en kompis', text='Din kompis har skickat ett meddelande. Skriv ett svar.',
             citat='Hej! Vill du följa med till biblioteket efter skolan? 📚',
             ord=['ja', 'nej', 'gärna', 'tyvärr', 'kanske', 'i morgon', 'tack'], start=['Hej! Ja, gärna …', 'Tyvärr kan jag inte, för att …', 'Kan vi …']),
        dict(id='gillar', emoji='⭐', namn='Tre saker jag gillar', text='Skriv om tre saker du tycker om och varför.',
             ord=['musik', 'djur', 'mat', 'spel', 'att rita', 'att läsa', 'för att'], start=['Jag gillar …', 'Det bästa med … är …', 'Jag tycker om … för att …']),
        dict(id='instruktion', emoji='🥪', namn='Skriv en instruktion', text='Hur gör man en smörgås? Skriv steg för steg.',
             ord=['först', 'sedan', 'därefter', 'sist', 'bröd', 'smör', 'ost', 'skär'], start=['Först tar du …', 'Sedan …', 'Sist …']),
        dict(id='dag', emoji='🌤️', namn='En bra dag', text='Beskriv en dag som du tycker är bra. Den kan vara på riktigt eller påhittad.',
             ord=['morgon', 'förmiddag', 'eftermiddag', 'kväll', 'tillsammans', 'ensam', 'lugnt'], start=['En bra dag börjar med …', 'På eftermiddagen …', 'På kvällen …']),
    ],
)

INSPEL = dict(
    id='min-inspelning', farg='ljuslila',
    om=('Helt frivilligt. Här kan du spela in din egen röst och lyssna på den själv. Inspelningen finns bara kvar tills du stänger sidan '
        'eller trycker på Ta bort. Den sparas inte och skickas aldrig någonstans. Ingen annan hör den om du inte själv väljer att spela upp den.',
        'Completely optional. Here you can record your own voice and listen to it yourself. The recording only exists until you close the page '
        'or press Delete. It is never saved or sent anywhere. Nobody else hears it unless you choose to play it.'),
    tips=[('Ingen ska behöva spela in. Låt sidan bara finnas där som ett val för alla.', 'Nobody should have to record. Just let the page be there as an option for everyone.'),
          ('Webbläsaren frågar om lov att använda mikrofonen första gången.', 'The browser asks for permission to use the microphone the first time.'),
          ('Hörlurar gör det mer privat.', 'Headphones make it more private.')],
    forslag=['Läs en mening som du själv har skrivit.', 'Säg ett enda ord, till exempel ditt namn.', 'Nynna en melodi.',
             'Viska något – det räknas också.', 'Läs upp en snabbfras från Min röst.'],
)
