# Svenska delen uppdelad efter område. 'ovn' är id:n på övningarna i ova.js/ovn10.js, i den ordning de visas.
# 'didaktik' visas för den som vill veta varför (öppnas med ett klick, i du-form, ingen elev pekas ut).
SV_OMRADEN = [
    dict(fil='svenska-lasa.html', namn='Läsa', e='📖', farg='aprikos', ovn=['las', 'sant', 'lucka'],
         kort='Läs texter och visa att du förstår dem, i tre nivåer.',
         didaktik='Du tränar att hitta information i texten, att dra slutsatser och att läsa mellan raderna. '
                  'Sant eller falskt hjälper dig att kontrollera din förståelse, och lucktexten tränar ord i ett sammanhang.'),
    dict(fil='svenska-lyssna.html', namn='Lyssna', e='🎧', farg='bla', ovn=['hortext', 'lyssnagor'],
         kort='Lyssna på texter och instruktioner och visa att du förstår.',
         didaktik='Innan du lyssnar får du se viktiga ord och frågorna, så att du vet vad du ska lyssna efter. '
                  'Du kan lyssna flera gånger och mening för mening. Lyssna och gör tränar att förstå instruktioner.'),
    dict(fil='svenska-ord.html', namn='Ord', e='🔤', farg='gron', ovn=['bild10', 'ordkarta', 'ordburk'],
         kort='Lär dig nya ord och kom ihåg dem.',
         didaktik='Ord fastnar bättre när de kopplas till bilder, sorteras i grupper som hör ihop och repeteras flera gånger. '
                  'I Ordburken kommer orden du har svårt för tillbaka tills du kan dem.'),
    dict(fil='svenska-meningar.html', namn='Meningar', e='🧩', farg='lila', ovn=['bygg', 'fraga', 'ordning'],
         kort='Bygg meningar och frågor, och sätt saker i rätt ordning.',
         didaktik='Du tränar svensk ordföljd, till exempel att verbet kommer på andra plats ("Igår gick vi …"), '
                  'hur man bildar frågor och hur ord som först, sedan och till sist binder ihop en text.'),
    dict(fil='svenska-skriva.html', namn='Skriva', e='✍️', farg='mintgron', ovn=['startare'], skrivstudio=True,
         kort='Skriv egna texter med stöd av meningsstartare och ordbank.',
         didaktik='Meningsstartare och en ordbank gör det lättare att komma igång. En text med början, mitt och slut '
                  'är grunden för berättande. Här finns inga rätt eller fel svar.'),
    dict(fil='svenska-samtala.html', namn='Samtala', e='💬', farg='rod', ovn=['dialog', 'tavla'],
         kort='Träna vardagssamtal och säg det du vill med färdiga ord.',
         didaktik='I Dialog väljer du vad som passar att svara i vanliga situationer. I Säg det med ord bygger du '
                  'det du vill säga och kan få det uppläst eller visat stort.'),
]
