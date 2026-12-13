# Grammatik: engelska verbtider för åk 7–9. Egna förklaringar och exempel.
# Varje text är (svenska, engelska). Övningar: rätt svar står FÖRST (blandas på sidan).
# tidslinje: 'vana' | 'nu' | 'forr' | 'forr-pagar' | 'forr-till-nu' | 'framtid'

TIDER = [
    dict(
        id='present-simple', namn='Present Simple', sv=('Presens – det som brukar hända', 'Things that usually happen'),
        farg='bla', tidslinje='vana',
        nar=[
            ('Vanor och saker som händer ofta', 'Habits and things that happen often'),
            ('Fakta och sådant som alltid är sant', 'Facts and things that are always true'),
            ('Scheman och tidtabeller', 'Timetables and schedules'),
        ],
        bildning=('Grundformen av verbet. Med he, she och it lägger du till -s (eller -es).',
                  'The base form of the verb. With he, she and it, add -s (or -es).'),
        tabell=[
            ('+', 'I play football.', 'She plays football.'),
            ('–', "I don't play football.", "She doesn't play football."),
            ('?', 'Do you play football?', 'Does she play football?'),
        ],
        tips=[
            ('Glöm inte -s med he, she, it: he works, she watches, it goes.', "Don't forget the -s with he, she, it: he works, she watches, it goes."),
            ('Med does och doesn\'t försvinner -s: Does she play? (inte plays)', "With does and doesn't the -s goes away: Does she play? (not plays)"),
            ('Slutar verbet på konsonant + y blir det -ies: study → studies.', 'If the verb ends in consonant + y, it becomes -ies: study → studies.'),
        ],
        signal=['always', 'usually', 'often', 'sometimes', 'never', 'every day', 'on Mondays'],
        exempel=[
            ('I usually walk to school.', 'Jag brukar gå till skolan.'),
            ('Water boils at 100 degrees.', 'Vatten kokar vid 100 grader.'),
            ('The bus leaves at 8.15.', 'Bussen går 8.15.'),
            ("My brother doesn't like fish.", 'Min bror tycker inte om fisk.'),
        ],
        ovning=[
            ('She ___ to music every evening.', ['listens', 'listen', 'is listen', 'listening']),
            ('___ you like pizza?', ['Do', 'Does', 'Are', 'Is']),
            ("He ___ play the piano.", ["doesn't", "don't", "isn't", "not"]),
            ('The sun ___ in the east.', ['rises', 'rise', 'is rise', 'rising']),
            ('My parents ___ in a bank.', ['work', 'works', 'working', 'is work']),
        ]),
    dict(
        id='present-continuous', namn='Present Continuous', sv=('Presens – det som pågår just nu', 'Things happening right now'),
        farg='mint', tidslinje='nu',
        nar=[
            ('Något som pågår just nu, när man pratar', 'Something happening right now, as you speak'),
            ('Något som pågår under en period runt nu', 'Something happening around now, for a period'),
            ('Bestämda planer för den närmaste framtiden', 'Fixed plans for the near future'),
        ],
        bildning=('am / is / are + verb med -ing.', 'am / is / are + verb with -ing.'),
        tabell=[
            ('+', "I'm reading.", "He's reading."),
            ('–', "I'm not reading.", "He isn't reading."),
            ('?', 'Are you reading?', 'Is he reading?'),
        ],
        tips=[
            ('Stumt -e försvinner: write → writing, make → making.', 'A silent -e disappears: write → writing, make → making.'),
            ('Kort verb med en vokal + en konsonant dubblar konsonanten: sit → sitting, run → running.', 'Short verbs with one vowel + one consonant double the consonant: sit → sitting, run → running.'),
            ('Verb som like, know, want och love används nästan aldrig i -ing-form: I know (inte I am knowing).', 'Verbs like like, know, want and love are rarely used in the -ing form: I know (not I am knowing).'),
        ],
        signal=['now', 'right now', 'at the moment', 'today', 'this week', 'Look!', 'Listen!'],
        exempel=[
            ("Be quiet, I'm doing my homework.", 'Var tyst, jag gör mina läxor.'),
            ('Look! It is snowing.', 'Titta! Det snöar.'),
            ("We're reading a good book in class this week.", 'Vi läser en bra bok i klassen den här veckan.'),
            ("I'm meeting Sara after school.", 'Jag ska träffa Sara efter skolan.'),
        ],
        ovning=[
            ('Listen! The baby ___.', ['is crying', 'cries', 'cry', 'are crying']),
            ('They ___ football at the moment.', ['are playing', 'is playing', 'play', 'playing']),
            ('I ___ TV right now.', ["'m not watching", "don't watch", "isn't watching", 'not watching']),
            ('___ she sleeping?', ['Is', 'Are', 'Does', 'Do']),
            ('He is ___ in the pool.', ['swimming', 'swiming', 'swims', 'swim']),
        ]),
    dict(
        id='past-simple', namn='Past Simple', sv=('Preteritum – det som hände', 'Things that happened'),
        farg='terra', tidslinje='forr',
        nar=[
            ('Något som hände och är avslutat i det förflutna', 'Something that happened and finished in the past'),
            ('När man berättar vad som hände, steg för steg', 'Telling a story, step by step'),
            ('Ofta tillsammans med en tidpunkt: yesterday, last week', 'Often with a time: yesterday, last week'),
        ],
        bildning=('Regelbundna verb får -ed. Oregelbundna verb har en egen form som man lär sig utantill: go → went, see → saw.',
                  'Regular verbs add -ed. Irregular verbs have their own form to learn: go → went, see → saw.'),
        tabell=[
            ('+', 'I played. / I went.', 'She played. / She went.'),
            ('–', "I didn't play. / I didn't go.", "She didn't play. / She didn't go."),
            ('?', 'Did you play? / Did you go?', 'Did she play? / Did she go?'),
        ],
        tips=[
            ('Efter did och didn\'t används grundformen: Did you go? (inte went)', "After did and didn't, use the base form: Did you go? (not went)"),
            ('Vanliga oregelbundna verb: be → was/were, have → had, do → did, get → got, make → made, come → came.', 'Common irregular verbs: be → was/were, have → had, do → did, get → got, make → made, come → came.'),
            ('Konsonant + y blir -ied: study → studied. Men play → played.', 'Consonant + y becomes -ied: study → studied. But play → played.'),
        ],
        signal=['yesterday', 'last week', 'last year', 'ago', 'in 2020', 'when I was little'],
        exempel=[
            ('We visited London last summer.', 'Vi besökte London förra sommaren.'),
            ('I saw a great film yesterday.', 'Jag såg en jättebra film igår.'),
            ("She didn't come to school on Monday.", 'Hon kom inte till skolan i måndags.'),
            ('Did you finish your homework?', 'Blev du klar med läxan?'),
        ],
        ovning=[
            ('We ___ to the cinema last Saturday.', ['went', 'go', 'goed', 'have gone']),
            ('I ___ my keys yesterday.', ['lost', 'lose', 'losed', 'am losing']),
            ('___ you see the match?', ['Did', 'Do', 'Have', 'Were']),
            ("He didn't ___ the email.", ['read', 'reads', 'readed', 'reading']),
            ('They ___ in Spain two years ago.', ['were', 'was', 'are', 'have been']),
        ]),
    dict(
        id='past-continuous', namn='Past Continuous', sv=('Preteritum – det som pågick', 'Things that were going on'),
        farg='lila', tidslinje='forr-pagar',
        nar=[
            ('Något som pågick vid en viss tidpunkt i det förflutna', 'Something going on at a certain time in the past'),
            ('Något som pågick när något annat hände (ofta med when)', 'Something going on when something else happened (often with when)'),
            ('Två saker som pågick samtidigt (ofta med while)', 'Two things going on at the same time (often with while)'),
        ],
        bildning=('was / were + verb med -ing.', 'was / were + verb with -ing.'),
        tabell=[
            ('+', 'I was sleeping.', 'They were sleeping.'),
            ('–', "I wasn't sleeping.", "They weren't sleeping."),
            ('?', 'Were you sleeping?', 'Were they sleeping?'),
        ],
        tips=[
            ('I, he, she, it → was. You, we, they → were.', 'I, he, she, it → was. You, we, they → were.'),
            ('Det som pågick står i past continuous, det som avbröt i past simple: I was eating when the phone rang.', 'The longer action is past continuous, the interruption is past simple: I was eating when the phone rang.'),
        ],
        signal=['when', 'while', 'at 8 o\'clock yesterday', 'all evening', 'at that moment'],
        exempel=[
            ('I was watching TV when you called.', 'Jag tittade på tv när du ringde.'),
            ('At 7 o\'clock we were having dinner.', 'Klockan sju åt vi middag.'),
            ('While Mum was cooking, Dad was cleaning.', 'Medan mamma lagade mat städade pappa.'),
            ("It wasn't raining when we left.", 'Det regnade inte när vi gick.'),
        ],
        ovning=[
            ('I ___ a shower when the lights went out.', ['was having', 'had', 'were having', 'am having']),
            ('What ___ you doing at 9 last night?', ['were', 'was', 'did', 'are']),
            ('She was reading when he ___ in.', ['came', 'was coming', 'comes', 'come']),
            ('While we ___, it started to rain.', ['were walking', 'walked', 'was walking', 'walk']),
            ('They ___ listening to the teacher.', ["weren't", "wasn't", "didn't", "aren't"]),
        ]),
    dict(
        id='present-perfect', namn='Present Perfect', sv=('Perfekt – det som har hänt', 'Things that have happened'),
        farg='gul', tidslinje='forr-till-nu',
        nar=[
            ('Erfarenheter – något man har gjort någon gång (när spelar ingen roll)', 'Experiences – something you have done at some time (when is not important)'),
            ('Något som började förr och fortfarande pågår (med for och since)', 'Something that started in the past and is still going on (with for and since)'),
            ('Något som just har hänt och märks nu', 'Something that has just happened and matters now'),
        ],
        bildning=('have / has + verbets perfektform (participle): played, gone, seen, eaten.', 'have / has + the past participle: played, gone, seen, eaten.'),
        tabell=[
            ('+', "I've finished.", "She's finished."),
            ('–', "I haven't finished.", "She hasn't finished."),
            ('?', 'Have you finished?', 'Has she finished?'),
        ],
        tips=[
            ('Säger du NÄR det hände, använd past simple: I saw it yesterday. (inte I have seen it yesterday)', 'If you say WHEN it happened, use past simple: I saw it yesterday. (not I have seen it yesterday)'),
            ('for = hur länge (for two years), since = sedan när (since 2020).', 'for = how long (for two years), since = from when (since 2020).'),
            ('Likt svenskans "har gjort": Jag har varit i London = I have been to London.', 'Like Swedish "har gjort": Jag har varit i London = I have been to London.'),
        ],
        signal=['ever', 'never', 'already', 'yet', 'just', 'for', 'since', 'so far'],
        exempel=[
            ('Have you ever been to London?', 'Har du någon gång varit i London?'),
            ("I've lived here since 2019.", 'Jag har bott här sedan 2019.'),
            ("She has just left.", 'Hon har just gått.'),
            ("We haven't finished the project yet.", 'Vi är inte klara med projektet än.'),
        ],
        ovning=[
            ('I ___ never eaten sushi.', ['have', 'has', 'am', 'did']),
            ('She has ___ that film three times.', ['seen', 'saw', 'see', 'seeing']),
            ('We have lived here ___ ten years.', ['for', 'since', 'ago', 'from']),
            ('I ___ my phone yesterday.', ['lost', 'have lost', 'has lost', 'lose']),
            ('___ he finished his homework yet?', ['Has', 'Have', 'Did', 'Is']),
        ]),
    dict(
        id='future', namn='Future: will / going to', sv=('Framtid – det som ska hända', 'Things that will happen'),
        farg='gron', tidslinje='framtid',
        nar=[
            ('will: beslut man fattar just nu, löften och gissningar', 'will: decisions made now, promises and predictions'),
            ('going to: planer man redan har bestämt', 'going to: plans you have already decided'),
            ('going to: när man ser att något snart kommer att hända', 'going to: when you can see something is about to happen'),
        ],
        bildning=('will + grundform: I will help. / am, is, are + going to + grundform: I am going to help.',
                  'will + base form: I will help. / am, is, are + going to + base form: I am going to help.'),
        tabell=[
            ('+', "I'll help you. / I'm going to study.", "It'll rain. / She's going to study."),
            ('–', "I won't tell anyone. / I'm not going to study.", "It won't rain. / She isn't going to study."),
            ('?', 'Will you help me? / Are you going to study?', 'Will it rain? / Is she going to study?'),
        ],
        tips=[
            ("won't = will not.", "won't = will not."),
            ('Efter will kommer alltid grundformen: She will come. (inte will comes)', 'After will, always use the base form: She will come. (not will comes)'),
            ('Ett bra knep: bestämt innan → going to. Bestämmer just nu → will.', 'A good trick: decided before → going to. Deciding right now → will.'),
        ],
        signal=['tomorrow', 'next week', 'soon', 'in the future', 'tonight', 'I think …', 'probably'],
        exempel=[
            ("I'm thirsty. – I'll get you some water.", 'Jag är törstig. – Jag hämtar lite vatten åt dig.'),
            ("I think it will be sunny tomorrow.", 'Jag tror att det blir soligt i morgon.'),
            ("We're going to visit Grandma this weekend.", 'Vi ska hälsa på mormor i helgen.'),
            ("Look at those clouds! It's going to rain.", 'Titta på molnen! Det kommer att regna.'),
        ],
        ovning=[
            ('The phone is ringing. – I ___ answer it!', ["'ll", "'m going to", 'am', 'will to']),
            ("We ___ to visit Paris next summer. We've booked the tickets.", ['are going', 'will', 'go', 'going']),
            ("I promise I ___ tell anyone.", ["won't", "don't", "am not", "willn't"]),
            ('She will ___ us tomorrow.', ['call', 'calls', 'calling', 'to call']),
            ('Look out! You ___ fall!', ["'re going to", "'ll going to", 'will to', 'falls']),
        ]),
]
