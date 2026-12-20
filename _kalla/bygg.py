#!/usr/bin/env python3
# Bygger Språkkompassen från _kalla/innehall.py till arkivets rot. Kör: python3 _kalla/bygg.py
# Svenska sidor i roten, engelska i en/. Alla länkar är relativa, så sajten fungerar på vilken adress som helst.
import os, re, json, html, hashlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grammatik import TIDER
from vardag import LEKTIONER
from svenska import FORHANDS, KANSLA, SKRIV, INSPEL
from uppgifter import upp as uppgifter
from sv_omraden import SV_OMRADEN
from sv_ovn import SV_MENINGAR, SV_LASTEXTER, SV_HORTEXTER, ORDTAVLA
import math
from innehall import ORD, TYPER, FRASER, LARARE, MENINGAR, LASTEXTER, HORTEXTER, ORDSTOD, MOTSATSORD, GRADERA, MINIPAR

ROT = os.environ.get('SK_UT', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LJUD = os.path.join(ROT, 'ljud')
e = html.escape

# Organisk färgskala (Nikola 2026-12-13): huvudton, mörk textton (kontrast ≥ 6:1 mot ljus), ljus bakgrund
FARG = dict(bla=('#0B5ED7', '#0A4A9E', '#E3F2FF'),        # Ocean (Nikolas färgskala 2026-12-20, kväll)
            mint=('#4DA8FF', '#0A4A9E', '#E3F2FF'),       # ljusare blå
            gron=('#30B155', '#1B5E28', '#EDF7E6'),       # Luigi
            mintgron=('#79CE67', '#1B5E28', '#EDF7E6'),   # ljusare grön
            terra=('#B71C1C', '#8E1414', '#FFE5E5'),      # Crimson
            rod=('#FF7A7A', '#8E1414', '#FFE5E5'),        # ljusare röd
            aprikos=('#B71C1C', '#8E1414', '#FFE5E5'),
            gul=('#FBB931', '#8A3F00', '#FFF1DA'),        # Orange Organic, ljusare
            lila=('#F88F22', '#8A3F00', '#FFF1DA'),       # Orange Organic
            karamell=('#EA6113', '#8A3F00', '#FFF1DA'),
            ljuslila=('#4DA8FF', '#0A4A9E', '#E3F2FF'),
            beige=('#C3AE99', '#6D553D', '#F7EFE4'))      # varm beige (lärare)
# Mörk textton har kontrast minst 6:1 mot den ljusa bakgrunden och mot vitt.

# Texter: (svenska, engelska)
T = dict(
    namn=('Språkkompassen', 'Språkkompassen'),
    under=('Engelska och svenska i skolan', 'English and Swedish at school'),
    hoppa=('Hoppa till innehållet', 'Skip to content'),
    start=('Start', 'Home'),
    engelska=('Engelska', 'English'),
    svenska=('Svenska', 'Swedish'),
    ordbank=('Ordbanken', 'Word bank'),
    ovningar=('Övningar', 'Exercises'),
    minrost=('Min röst', 'My voice'),
    larare=('För lärare', 'For teachers'),
    grammatik=('Grammatik', 'Grammar'),
    vardag=('Vardagsengelska', 'Everyday English'),
    vardag_text=('Korta lektioner: dialog att lyssna på, fraser och övningar.', 'Short lessons: a dialogue to listen to, phrases and exercises.'),
    gram_text=('Verbtiderna förklarade, med tidslinje, exempel och övning.', 'The verb tenses explained, with timeline, examples and practice.'),
    byt=('English', 'Svenska'),
    meny=('Meny', 'Menu'),
    forra=('Föregående', 'Previous'),
    nasta=('Nästa', 'Next'),
    bytlang=('Read this page in English', 'Läs sidan på svenska'),
    fot=('Språkkompassen · Allt du skriver stannar i din egen webbläsare. Ingen inloggning, inget skickas någonstans.',
         'Språkkompassen · Everything you write stays in your own browser. No login, nothing is sent anywhere.'),
    hjalte=('Språkkompassen', 'Språkkompassen'),
    hjalte_kort=('Träna svenska och engelska i din egen takt: läs, lyssna, bygg meningar och lär dig nya ord.',
                 'Practise English and Swedish at your own pace: words, pronunciation and grammar in English, and tools for writing and having text read aloud in Swedish.'),
    hjalte_p=('Här tränar du både engelska och svenska. I den engelska delen övar du ord, uttal, grammatik och vardagsfraser, '
              'och lyssnar på brittiskt och amerikanskt uttal inspelat av våra lärare. I den svenska delen finns verktyg för att '
              'skriva, få text uppläst och uttrycka dig i din egen takt. Instruktionerna finns på svenska och engelska – byt språk med knappen högst upp.',
              'Here you practise both English and Swedish. In the English part you practise words, pronunciation, grammar and everyday phrases, '
              'and listen to British and American pronunciation recorded by our teachers. In the Swedish part there are tools for writing, '
              'having text read aloud and expressing yourself at your own pace. The instructions are in Swedish and English – switch language with the button at the top.'),
    eng_text=('Här tränar du engelska: ord med 🇬🇧 brittiskt och 🇺🇸 amerikanskt uttal, övningar, vardagsengelska och grammatik.', 'One word, two buttons: 🇬🇧 British and 🇺🇸 American pronunciation.'),
    sv_text=('Välj vad du vill träna. Varje område har övningar i tre nivåer, från lätt till utmaning.', 'Tools to express yourself in writing, at your own pace.'),
    ordbank_text=('Ord med brittiskt och amerikanskt uttal.', 'Words with British and American pronunciation.'),
    sv_ova_text=('Läs- och hörförståelse, bygg meningar, bild och ord, lucktext, dialog och mycket mer, i tre nivåer.', ''),
    ova_text=('Läs- och hörförståelse, bygg meningar, bild och ord, lucktext, dialog och mycket mer, i tre nivåer.', 'Practise words, build sentences, reading and listening.'),
    rost_text=('Skriv, så läser datorn upp. Spara egna snabbfraser.', 'Write and the computer reads aloud. Save your own quick phrases.'),
    kansla=('Dagens känsla', 'Feeling of the day'),
    kansla_text=('En lugn incheckning utan ord.', 'A calm check-in without words.'),
    skriv=('Skrivstudio', 'Writing studio'),
    skriv_text=('Korta och trygga skrivuppgifter.', 'Short, safe writing tasks.'),
    inspel=('Min inspelning', 'My recording'),
    inspel_text=('Helt valfritt och privat: spela in och lyssna själv.', 'Completely optional and private: record and listen yourself.'),
    kommer=('Kommer snart', 'Coming soon'),
    forhands=('Förhandsvisning', 'Preview'),
    ord_n=('ord', 'words'),
    klar=('Klar att använda', 'Ready to use'),
    niva_fraga=('Hur bra kan jag ordet?', 'How well do I know the word?'),
    niva_text=('Markera varje ord med den symbol som stämmer just nu. Det sparas bara på den här datorn och du kan ändra när du vill.',
               'Mark each word with the symbol that is true right now. It is only saved on this computer and you can change it any time.'),
    bara_trana=('Visa bara ord jag behöver träna mer', 'Only show words I need to practise more'),
    # Ordbanken
    ob_ingress=('Tryck på 🇬🇧 för brittiskt uttal och 🇺🇸 för amerikanskt. Ibland skiljer sig också stavningen eller hela ordet.',
                'Press 🇬🇧 for British and 🇺🇸 for American pronunciation. Sometimes the spelling or the whole word is different too.'),
    sok=('Sök ord', 'Search words'), sok_ph=('Sök på engelska eller svenska', 'Search in English or Swedish'),
    alla=('Alla', 'All'),
    us_namn=('Amerikanskt', 'American'), uk_namn=('Brittiskt', 'British'),
    saknas=('Inspelning kommer', 'Recording coming'),
    lyssna=('Lyssna', 'Listen'),
    # Övningar
    ov_ingress=('Välj en övning. Du kan göra om dem hur många gånger du vill.', 'Choose an exercise. You can do them again as many times as you like.'),
    # Min röst
    mr_ingress=('Skriv det du vill säga och tryck på Läs upp. Du bestämmer själv när och om något ska höras. '
                'Allt stannar på den här datorn.',
                'Write what you want to say and press Read aloud. You decide when, and if, anything is heard. '
                'Everything stays on this computer.'),
    # Lärare
    la_ingress=('Så lägger ni in inspelningarna. Varje ord blir en egen ljudfil.', 'How to add the recordings. Each word is its own audio file.'),
)

def t(k, l): return T[k][l]

def version(fil):
    return hashlib.md5(open(os.path.join(ROT, fil), 'rb').read()).hexdigest()[:8]

def ljudfil(id_, v):
    """Relativ sökväg (från roten) till inspelningen om den finns, annars None."""
    for ext in ('m4a', 'mp3', 'aac', 'wav'):
        if os.path.exists(os.path.join(LJUD, f'{id_}-{v}.{ext}')):
            return f'ljud/{id_}-{v}.{ext}'
    return None

FILER = ['index.html', 'ordbank.html', 'ovningar.html', 'min-rost.html', 'larare.html']

STI_EN = '<p class="sti"><a href="index.html">Start</a> › <a href="engelska.html">Engelska</a></p>'
STI_SV = '<p class="sti"><a href="index.html">Start</a> › <a href="svenska.html">Svenska</a></p>'

def sida(fil, titel, innehall, l, farg=None, aktiv=None, skript=(), amne='', omrade=''):
    """l = 0 svenska (roten), 1 engelska (en/)."""
    upp = '../' if l else ''
    m, d, lj = FARG[farg] if farg else ('#C3AE99', '#6D553D', '#F7F2EA')
    andra = ('en/' if not l else '../') + fil
    def lank(f, k, c):
        return f'<a href="{f}"{" class=on aria-current=page" if aktiv == f else ""}><i style="background:{FARG[c][0]}"></i>{e(t(k, l) if k in T else k)}</a>'
    eng = [('ordbank.html', 'ordbank', 'bla'), ('ovningar.html', 'ovningar', 'mint'), ('vardag.html', 'vardag', 'gron'), ('grammatik.html', 'grammatik', 'lila')]
    sve = [(o['fil'], o['namn'], o['farg']) for o in SV_OMRADEN]
    # Min inspelning är pausad tills vidare (2026-12-20) och visas inte för elever
    flagg = lambda kod: f'<img class="flagga" src="{upp}flaggor/{kod}.svg" alt="">'
    nav = (f'<a href="index.html"{" class=on aria-current=page" if aktiv == "index.html" else ""}><i style="background:#2F2B26"></i>{t("start", l)}</a>'
           f'<div class="grupp" role="group" aria-label="{t("engelska", l)}"><a class="gnamn{" on" if aktiv == "engelska.html" else ""}" href="engelska.html">{flagg("uk")}{flagg("us")} {t("engelska", l)}</a>' + ''.join(lank(*x) for x in eng) + '</div>'
           f'<div class="grupp" role="group" aria-label="{t("svenska", l)}"><a class="gnamn{" on" if aktiv == "svenska.html" else ""}" href="svenska.html">{flagg("se")} {t("svenska", l)}</a>' + ''.join(lank(*x) for x in sve) + '</div>')
    innehall = flaggor(innehall, upp)
    # Startsidan har ingen meny: de två stora valen räcker (Nikola 2026-12-20)
    meny = '</div>' if fil == 'index.html' else (
        f'<span class="toppknappar"><button class="menyknapp" type="button" aria-expanded="false" aria-controls="meny"><span aria-hidden="true">☰</span> {t("meny", l)}</button></span></div>'
        f'<nav class="wrap" id="meny" aria-label="{t("meny", l)}">{nav}</nav>')
    js = ''.join(f'<script src="{upp}{s}?v={version(s)}"></script>' for s in ('sk.js',) + tuple(skript))
    return f'''<!doctype html>
<html lang="{'en' if l else 'sv'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titel)} – Språkkompassen</title>
<meta name="description" content="{e(t('hjalte_kort', l))}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="icon" type="image/png" sizes="32x32" href="{upp}bilder/favicon-32.png"><link rel="apple-touch-icon" href="{upp}bilder/ikon-180.png">
<link rel="manifest" href="{upp}manifest.webmanifest"><meta name="theme-color" content="#0B5ED7">
<meta name="apple-mobile-web-app-title" content="Språkkompassen"><meta name="apple-mobile-web-app-capable" content="yes">
<link rel="stylesheet" href="{upp}stil.css?v={version('stil.css')}">
<style>:root{{--m:{m};--d:{d};--l:{lj}}}</style></head><body data-lang="{'en' if l else 'sv'}" data-upp="{upp}"{f' data-amne="{amne}"' if amne else ''}{f' data-omrade="{omrade}"' if omrade else ''}>
<a class="hoppa" href="#innehall">{t('hoppa', l)}</a>
<div class="rand" aria-hidden="true"><i style="background:#0B5ED7"></i><i style="background:#4DA8FF"></i><i style="background:#30B155"></i><i style="background:#79CE67"></i><i style="background:#B71C1C"></i><i style="background:#F88F22"></i><i style="background:#FBB931"></i></div>
<header><div class="wrap topp"><a class="logo" href="index.html"><img class="lm" src="{upp}bilder/kompass-liten.png" alt=""><span>{t('namn', l)}<small>{t('under', l)}</small></span></a>
{meny}</header>
<main id="innehall" class="wrap">{innehall}</main>
<footer class="wrap"><p>{t('fot', l)}</p></footer>
{js}
</body></html>
'''

def flaggor(txt, upp):
    """Byt flagg-emoji mot bilder: Windows visar inte flagg-emoji (bara bokstäverna US/GB)."""
    for emo, kod in (('🇺🇸', 'us'), ('🇬🇧', 'uk'), ('🇸🇪', 'se')):
        txt = txt.replace(emo, f'<img class="flagga" src="{upp}flaggor/{kod}.svg" alt="" aria-hidden="true">')
    return txt

def visa_ord(o):
    return o['us'] if o['us'] == o['uk'] else f"{o['uk']} / {o['us']}"

def ljudknapp(o, v, l, upp):
    fil = ljudfil(o['id'], v)
    flagga, kod = ('🇺🇸', LARARE['us']) if v == 'us' else ('🇬🇧', LARARE['uk'])
    namn = t('us_namn' if v == 'us' else 'uk_namn', l)
    ord_ = o[v]
    if fil:
        return (f'<button class="ljud {v}" data-src="{upp}{fil}" aria-label="{e(t("lyssna", l))}: {e(ord_)} ({namn}, {e(kod)})" title="{namn}: {e(kod)}">'
                f'{flagga} {e(kod)}</button>')
    return (f'<button class="ljud {v}" disabled aria-label="{e(ord_)} ({namn}, {e(kod)}): {t("saknas", l)}" title="{e(kod)}: {t("saknas", l)}">'
            f'{flagga} {e(kod)}</button>')

NIVAER = ([('❔', 'Känner inte till ordet'), ('👂', 'Har hört ordet men vet inte vad det betyder'), ('🤔', 'Tror att jag vet vad det betyder'), ('✅', 'Vet vad det betyder och kan använda det')],
          [('❔', "I don't know the word"), ('👂', "I've heard it but don't know what it means"), ('🤔', 'I think I know what it means'), ('✅', 'I know what it means and can use it')])

def ordkort(o, l, upp):
    if o['us'] == o['uk']:
        rubrik = f'<h3 lang="en">{e(o["us"])}</h3>'
    else:
        rubrik = (f'<h3 lang="en" class="tva"><span><small>🇬🇧 UK</small>{e(o["uk"])}</span>'
                  f'<span><small>🇺🇸 US</small>{e(o["us"])}</span></h3>')
    sok = ' '.join({o['us'], o['uk'], o['sv']}).lower()
    return (f'<li class="kort ordkort" data-typ="{o["typ"]}" data-sok="{e(sok)}" id="{o["id"]}"><div class="emo" aria-hidden="true">{o["e"]}</div>'
            f'<div class="kt">{rubrik}<p class="sv" lang="sv">{"" if not l else "🇸🇪 "}{e(o["sv"])}</p>'
            f'<p class="exmening"><button class="tala-en" data-text="{e(ORDSTOD[o["id"]][0])}" aria-label="{t("lyssna", l)}: {e(ORDSTOD[o["id"]][0])}">▶</button>'
            f'<span lang="en">{e(ORDSTOD[o["id"]][0])}</span></p>'
            f'<div class="knappar">{ljudknapp(o, "uk", l, upp)}{ljudknapp(o, "us", l, upp)}</div>'
            f'<div class="nivaval" role="group" aria-label="{t("niva_fraga", l)}: {e(visa_ord(o))}">'
            + ''.join(f'<button data-n="{n}" title="{e(namn)}" aria-label="{e(namn)}" aria-pressed="false">{emo}</button>' for n, (emo, namn) in enumerate(NIVAER[l], 1))
            + '</div></div></li>')

def data_js():
    data = [dict(id=o['id'], us=o['us'], uk=o['uk'], sv=o['sv'], e=o['e'], typ=o['typ'], ex=ORDSTOD[o['id']][0], forkl=ORDSTOD[o['id']][1],
                 a={v: ljudfil(o['id'], v) for v in ('us', 'uk') if ljudfil(o['id'], v)}) for o in ORD]
    open(os.path.join(ROT, 'ord-data.js'), 'w', encoding='utf-8').write(
        '// Byggs av _kalla/bygg.py från _kalla/innehall.py\nwindow.ORD=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n'
        'window.FRASER=' + json.dumps(FRASER, ensure_ascii=False) + ';\n'
        'window.MENINGAR=' + json.dumps(MENINGAR, ensure_ascii=False) + ';\n'
        'window.LASTEXTER=' + json.dumps(LASTEXTER, ensure_ascii=False) + ';\n'
        'window.HORTEXTER=' + json.dumps([dict(h, a={v: ljudfil('text-' + h['id'], v) for v in ('uk', 'us') if ljudfil('text-' + h['id'], v)}) for h in HORTEXTER], ensure_ascii=False) + ';\n'
        'window.LARARE=' + json.dumps(LARARE, ensure_ascii=False) + ';\n'
        'window.MOTSATSORD=' + json.dumps(MOTSATSORD, ensure_ascii=False) + ';\n'
        'window.GRADERA=' + json.dumps(GRADERA, ensure_ascii=False) + ';\n'
        'window.MINIPAR=' + json.dumps(MINIPAR, ensure_ascii=False) + ';\n'
        'window.ORDTAVLA=' + json.dumps(ORDTAVLA['en'], ensure_ascii=False) + ';\n'
        'window.UPP=' + json.dumps(uppgifter('en'), ensure_ascii=False) + ';\n')
    # Svenska delens övningar: samma namn på variablerna, så att ova.js fungerar likadant
    open(os.path.join(ROT, 'sv-data.js'), 'w', encoding='utf-8').write(
        '// Byggs av _kalla/bygg.py från _kalla/sv_ovn.py\n'
        'window.MENINGAR=' + json.dumps(SV_MENINGAR, ensure_ascii=False) + ';\n'
        'window.LASTEXTER=' + json.dumps(SV_LASTEXTER, ensure_ascii=False) + ';\n'
        'window.HORTEXTER=' + json.dumps([dict(h, a={'sv': ljudfil('text-' + h['id'], 'sv')} if ljudfil('text-' + h['id'], 'sv') else {}) for h in SV_HORTEXTER], ensure_ascii=False) + ';\n'
        'window.ORDTAVLA=' + json.dumps(ORDTAVLA['sv'], ensure_ascii=False) + ';\n'
        'window.UPP=' + json.dumps(uppgifter('sv'), ensure_ascii=False) + ';\n')

def bygg(l):
    upp = '../' if l else ''
    ut = os.path.join(ROT, 'en') if l else ROT
    os.makedirs(ut, exist_ok=True)
    def skriv(fil, txt): open(os.path.join(ut, fil), 'w', encoding='utf-8').write(txt)
    sti = f'<p class="sti"><a href="index.html">{t("start", l)}</a></p>'
    sti_en = STI_EN; sti_sv = STI_SV
    inspelade = sum(1 for o in ORD for v in ('us', 'uk') if ljudfil(o['id'], v))

    # Startsida: två stora val. Allt gränssnitt är på svenska; engelskan finns där den är det man tränar.
    def ruta(href, k, tk, farg, em):
        m, dk, lj = FARG[farg]
        return f'<li><a href="{href}" style="--m:{m};--d:{dk};--l:{lj}"><b>{t(k, l)}</b><span>{t(tk, l)}</span><em>{em}</em></a></li>'
    def val(href, flaggor, namn, text, innehall, farg, band):
        m, dk, lj = FARG[farg]
        return (f'<li><a class="sprakval band-{band}" href="{href}" style="--m:{m};--d:{dk};--l:{lj}"><span class="valflagg" aria-hidden="true">{flaggor}</span>'
                f'<b>{namn}</b><span class="valtext">{text}</span><ul class="valinnehall">' + ''.join(f'<li>{x}</li>' for x in innehall) + '</ul>'
                f'<em>Gå till {namn.lower()} →</em></a></li>')
    start = (f'<section class="startval"><h1>Vad vill du träna idag?</h1></section>'
             '<ul class="sprakvalen">'
             + val('svenska.html', '🇸🇪', 'Svenska', 'Läs, lyssna, lär dig nya ord, bygg meningar, skriv och samtala på svenska.',
                   [o['namn'] for o in SV_OMRADEN], 'bla', 'se')
             + val('engelska.html', '🇬🇧 🇺🇸', 'Engelska', 'Ord med brittiskt och amerikanskt uttal, övningar, vardagsengelska och grammatik.',
                   ['Ordbanken', 'Läsförståelse', 'Hörförståelse', 'Bygg meningar', 'Vardagsengelska', 'Grammatik'], 'terra', 'en')
             + '</ul>')
    skriv('index.html', sida('index.html', t('start', l), start, l, aktiv='index.html'))

    # Engelska delen
    eng = (sti + f'<h1><span class="flaggpar" aria-hidden="true">🇬🇧 🇺🇸</span> Engelska</h1><p class="ingress">{t("eng_text", l)}</p><ul class="delar">'
           + ruta('ordbank.html', 'ordbank', 'ordbank_text', 'bla', f'{len(ORD)} {t("ord_n", l)}')
           + ruta('ovningar.html', 'ovningar', 'ova_text', 'mint', '22 övningar')
           + ruta('vardag.html', 'vardag', 'vardag_text', 'gron', f'{len(LEKTIONER)} lektioner')
           + ruta('grammatik.html', 'grammatik', 'gram_text', 'lila', f'{len(TIDER)} verbtider') + '</ul>')
    skriv('engelska.html', sida('engelska.html', 'Engelska', eng, l, 'bla', 'engelska.html'))

    # Svenska delen: övningarna uppdelade efter område, med det didaktiska syftet under (Nikola 2026-12-20).
    # Min röst och Dagens känsla visas inte för elever just nu; sidorna byggs ändå så att de kan tas fram igen.
    sve = (sti + f'<h1><span aria-hidden="true">🇸🇪</span> Svenska</h1><p class="ingress">{t("sv_text", l)}</p><ul class="delar">'
           + ''.join(f'<li><a href="{o["fil"]}" style="--m:{FARG[o["farg"]][0]};--d:{FARG[o["farg"]][1]};--l:{FARG[o["farg"]][2]}">'
                     f'<span class="lekemo" aria-hidden="true">{o["e"]}</span><b>{o["namn"]}</b><span>{o["kort"]}</span>'
                     f'<em>{len(o["ovn"]) + (1 if o.get("skrivstudio") else 0)} övningar</em></a></li>' for o in SV_OMRADEN) + '</ul>')
    skriv('svenska.html', sida('svenska.html', 'Svenska', sve, l, 'terra', 'svenska.html'))
    for k, o in enumerate(SV_OMRADEN):
        fore, nasta = (SV_OMRADEN[k - 1] if k else None), (SV_OMRADEN[k + 1] if k + 1 < len(SV_OMRADEN) else None)
        extra = ''
        if o.get('skrivstudio'):
            m_, d_, l_ = FARG['mintgron']
            extra = (f'<ul class="ovningar"><li><a class="ovlank" href="skrivstudio.html" style="--m:{m_};--d:{d_};--l:{l_}"><b>Skrivstudio</b>'
                     f'<span>Korta skrivuppgifter med ord och meningsstartare som stöd.</span></a></li></ul>')
        omr = (f'<p class="sti"><a href="index.html">Start</a> › <a href="svenska.html">Svenska</a></p>'
               f'<h1><span aria-hidden="true">{o["e"]}</span> {o["namn"]}</h1><p class="ingress">{o["kort"]}</p>'
               f'<details class="lararinfo didaktik"><summary>Varför tränar vi så här?</summary><p>{o["didaktik"]}</p></details>'
               f'<div id="ovlistor"><ul class="ovningar" id="ovningar2"></ul>{extra}</div><div id="ovning" aria-live="polite"></div>'
               '<nav class="bladdra" aria-label="Fler områden">'
               + (f'<a href="{fore["fil"]}"><small>← Föregående</small>{fore["namn"]}</a>' if fore else '')
               + (f'<a class="fram" href="{nasta["fil"]}"><small>Nästa →</small>{nasta["namn"]}</a>' if nasta else '') + '</nav>')
        skriv(o['fil'], sida(o['fil'], o['namn'] + ' – svenska', omr, l, o['farg'], o['fil'], ('sv-data.js', 'ovn10.js', 'ova.js'), amne='sv', omrade=','.join(o['ovn'])))
    # Gamla adressen till alla svenska övningar skickas vidare till översikten
    skriv('svenska-ovningar.html', '<!doctype html><html lang="sv"><head><meta charset="utf-8"><title>Språkkompassen</title>'
          '<meta http-equiv="refresh" content="0; url=svenska.html"></head><body><p><a href="svenska.html">Till svenska</a></p></body></html>\n')

    # Ordbanken
    filter_ = (f'<div class="verktyg"><div class="filter" role="group" aria-label="Filter"><button class="on" data-typ="">{t("alla", l)}</button>'
               + ''.join(f'<button data-typ="{k}">{e(v[l])}</button>' for k, v in TYPER.items())
               + f'</div><label class="sokruta"><span class="dold">{t("sok", l)}</span><input id="sokord" type="search" placeholder="{t("sok_ph", l)}"></label></div>')
    skala = ''.join(f'<li><span aria-hidden="true">{emo}</span> {e(namn)}</li>' for emo, namn in NIVAER[l])
    ob = (sti_en + f'<h1>{t("ordbank", l)}</h1><p class="ingress">{t("ob_ingress", l)}</p>'
          f'<details class="lararinfo minaord" open><summary>{t("niva_fraga", l)}</summary><p>{t("niva_text", l)}</p><ul class="nivaskala">{skala}</ul>'
          f'<p id="nivasumma" class="liten" aria-live="polite"></p><label class="vaxla"><input type="checkbox" id="baratrana"> {t("bara_trana", l)}</label></details>' + filter_)
    for k, v in TYPER.items():
        ob += (f'<section class="grupp" data-grupp="{k}"><h2>{e(v[l])}</h2><ul class="kortlista">'
               + ''.join(ordkort(o, l, upp) for o in ORD if o['typ'] == k) + '</ul></section>')
    ob += f'<p id="inga" hidden>{"Inga ord hittades." if not l else "No words found."}</p>'
    skriv('ordbank.html', sida('ordbank.html', t('ordbank', l), ob, l, 'bla', 'ordbank.html'))

    # Övningar
    ov = (sti_en + f'<h1>Övningar i engelska</h1><p class="ingress">{t("ov_ingress", l)}</p>'
          f'<div id="ovlistor"><h2>{"Ord" if not l else "Words"}</h2><ul class="ovningar" id="ovningar"></ul>'
          f'<h2>{"Meningar och texter" if not l else "Sentences and texts"}</h2><ul class="ovningar" id="ovningar2"></ul>'
          f'<h2>{"Lyssna noga" if not l else "Listen carefully"}</h2><ul class="ovningar" id="ovningar3"></ul></div>'
          '<div id="ovning" aria-live="polite"></div>')
    skriv('ovningar.html', sida('ovningar.html', t('ovningar', l), ov, l, 'mint', 'ovningar.html', ('ord-data.js', 'ovn10.js', 'ova.js')))

    # Min röst
    if not l:
        mr = sti_sv + f'''<h1>{t("minrost", l)}</h1><p class="ingress">{t("mr_ingress", l)}</p>
<section class="rostkort">
<label for="text" class="dold">Det jag vill säga</label>
<textarea id="text" rows="4" placeholder="Skriv här …" lang="sv"></textarea>
<div class="rad"><button class="knapp stor-knapp" id="las">🔊 Läs upp</button><button class="knapp ljus" id="stopp">■ Stopp</button>
<button class="knapp ljus" id="visa">⛶ Visa stort</button><button class="knapp ljus" id="spara">☆ Spara som snabbfras</button><button class="knapp ljus" id="rensa">Rensa</button></div>
<details class="installningar"><summary>Röst och hastighet</summary>
<div class="rad"><label>Röst <select id="rost"></select></label><label>Hastighet <input id="fart" type="range" min="0.6" max="1.4" step="0.1" value="0.9"></label></div>
<p class="liten" id="rostinfo"></p></details>
</section>
<h2>Snabbfraser</h2><p class="liten">Tryck på en fras så läses den upp direkt. Dina egna fraser sparas bara på den här datorn.</p>
<ul class="fraser" id="fraser"></ul>
<div id="storvy" class="storvy" hidden role="dialog" aria-modal="true" aria-label="Text i stort format"><p id="stortext"></p><button class="knapp" id="stang">Stäng</button></div>'''
    else:
        mr = sti + f'''<h1>{t("minrost", l)}</h1><p class="ingress">{t("mr_ingress", l)}</p>
<section class="rostkort">
<label for="text" class="dold">What I want to say</label>
<textarea id="text" rows="4" placeholder="Write here …"></textarea>
<div class="rad"><button class="knapp stor-knapp" id="las">🔊 Read aloud</button><button class="knapp ljus" id="stopp">■ Stop</button>
<button class="knapp ljus" id="visa">⛶ Show large</button><button class="knapp ljus" id="spara">☆ Save as quick phrase</button><button class="knapp ljus" id="rensa">Clear</button></div>
<details class="installningar"><summary>Voice and speed</summary>
<div class="rad"><label>Voice <select id="rost"></select></label><label>Speed <input id="fart" type="range" min="0.6" max="1.4" step="0.1" value="0.9"></label></div>
<p class="liten" id="rostinfo"></p></details>
</section>
<h2>Quick phrases</h2><p class="liten">Press a phrase to hear it straight away. Your own phrases are only saved on this computer. The ready-made phrases are in Swedish.</p>
<ul class="fraser" id="fraser"></ul>
<div id="storvy" class="storvy" hidden role="dialog" aria-modal="true" aria-label="Large text"><p id="stortext"></p><button class="knapp" id="stang">Close</button></div>'''
    skriv('min-rost.html', sida('min-rost.html', t('minrost', l), mr, l, 'terra', 'min-rost.html', ('ord-data.js', 'rost.js')))

    # För lärare
    rader = ''.join(
        f'<tr><td lang="en">{e(visa_ord(o))}</td>'
        + ''.join(f'<td><code>{o["id"]}-{v}.m4a</code> {"✅" if ljudfil(o["id"], v) else "<span class=sakn>–</span>"}</td>' for v in ('uk', 'us'))
        + '</tr>' for o in ORD)
    trad = ''.join(f'<tr><td lang="en">{e(h["titel"])}</td>' + ''.join(
        f'<td><code>text-{h["id"]}-{v}.m4a</code> {"✅" if ljudfil("text-" + h["id"], v) else "<span class=sakn>–</span>"}</td>' for v in ('uk', 'us')) + '</tr>' for h in HORTEXTER)
    texttabell = (f'<h2>{"Hörförståelse: hela texter" if not l else "Listening: whole texts"}</h2>'
                  f'<p class="liten">{"Läs hela texten i en inspelning. Texterna står under Övningar › Hörförståelse (Visa texten). Saknas inspelning används datorns röst." if not l else "Read the whole text in one recording. Without a recording the computer voice is used."}</p>'
                  f'<div class="tabell"><table><thead><tr><th>Text</th><th>🇬🇧 {LARARE["uk"]}</th><th>🇺🇸 {LARARE["us"]}</th></tr></thead><tbody>{trad}</tbody></table></div>')
    svrad = ''.join(f'<tr><td lang="sv">{e(h["titel"])}</td><td><code>text-{h["id"]}-sv.m4a</code> {"✅" if ljudfil("text-" + h["id"], "sv") else "<span class=sakn>–</span>"}</td></tr>' for h in SV_HORTEXTER)
    texttabell += ('<h2>🇸🇪 Hörförståelse på svenska</h2><p class="liten">Läs hela texten i en inspelning och döp filen enligt tabellen. '
                   'Texterna står under Svenska › Övningar › Hörförståelse (Visa texten). Saknas inspelning läser datorns svenska röst upp texten.</p>'
                   f'<div class="tabell"><table><thead><tr><th>Text</th><th>Ljudfil</th></tr></thead><tbody>{svrad}</tbody></table></div>')
    if not l:
        la = sti + f'''<h1>{t("larare", l)}</h1><p class="ingress">{t("la_ingress", l)}</p>
<ol class="steg">
<li><h2>Spela in</h2><p>Läs in ett ord per inspelning med telefonens röstmemo (iPhone: Röstmemon). Säg bara ordet, en gång, tydligt. {LARARE['uk']} läser kolumnen 🇬🇧 (brittiskt) och {LARARE['us']} kolumnen 🇺🇸 (amerikanskt).</p></li>
<li><h2>Döp filen</h2><p>Döp varje fil exakt enligt tabellen nedan, till exempel <code>water-uk.m4a</code> och <code>water-us.m4a</code>. Små bokstäver, inga mellanslag. Röstmemon sparar som .m4a, vilket fungerar både på Chromebook och i Safari. .mp3 går också bra.</p></li>
<li><h2>Lägg in filerna</h2><p>Filerna läggs i mappen <code>ljud/</code> på webbplatsen. Skicka dem till Nikola (eller till Claude i projektet), så läggs de in och knapparna blir aktiva.</p></li>
</ol>
<h2>Inspelningar ({inspelade} av {2 * len(ORD)})</h2>
<div class="tabell"><table><thead><tr><th>Ord</th><th>🇬🇧 {LARARE['uk']} (brittiskt)</th><th>🇺🇸 {LARARE['us']} (amerikanskt)</th></tr></thead><tbody>{rader}</tbody></table></div>{texttabell}'''
    else:
        la = sti + f'''<h1>{t("larare", l)}</h1><p class="ingress">{t("la_ingress", l)}</p>
<ol class="steg">
<li><h2>Record</h2><p>Record one word per recording with the phone's voice memo app. Just say the word, once, clearly. {LARARE['uk']} reads the 🇬🇧 column (British) and {LARARE['us']} the 🇺🇸 column (American).</p></li>
<li><h2>Name the file</h2><p>Name each file exactly as in the table below, for example <code>water-uk.m4a</code> and <code>water-us.m4a</code>. Lower case, no spaces. Voice memos are saved as .m4a, which works on Chromebook and in Safari. .mp3 is fine too.</p></li>
<li><h2>Add the files</h2><p>The files go in the <code>ljud/</code> folder of the website. Send them to Nikola and the buttons become active.</p></li>
</ol>
<h2>Recordings ({inspelade} of {2 * len(ORD)})</h2>
<div class="tabell"><table><thead><tr><th>Word</th><th>🇬🇧 {LARARE['uk']} (British)</th><th>🇺🇸 {LARARE['us']} (American)</th></tr></thead><tbody>{rader}</tbody></table></div>{texttabell}'''
    # Lärarsidan är borttagen (2026-12-20): Nikola skapar och lägger in allt innehåll själv.
    # larare.html skickar gamla länkar vidare till startsidan.
    skriv('larare.html', '<!doctype html><html lang="sv"><head><meta charset="utf-8"><title>Språkkompassen</title>'
          '<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=index.html"><link rel="canonical" href="index.html"></head>'
          '<body><p><a href="index.html">Till Språkkompassen</a></p></body></html>\n')

def tidslinje(typ, l):
    """Enkel tidslinje som SVG: förr – nu – framtid, med markering för när verbtiden används."""
    m = 'var(--m)'; d = 'var(--d)'
    fig = {
        'vana': ''.join(f'<circle cx="{x}" cy="50" r="7" fill="{m}"/>' for x in range(60, 500, 55)),
        'nu': f'<rect x="235" y="40" width="90" height="20" rx="10" fill="{m}"/>',
        'forr': f'<circle cx="140" cy="50" r="11" fill="{m}"/>',
        'forr-pagar': f'<rect x="80" y="40" width="140" height="20" rx="10" fill="{m}" opacity=".55"/><path d="M150,30 l8,20 l-8,20" stroke="{d}" stroke-width="4" fill="none"/><circle cx="158" cy="50" r="7" fill="{d}"/>',
        'forr-till-nu': f'<circle cx="110" cy="50" r="9" fill="{m}"/><path d="M110,50 Q195,8 278,46" stroke="{m}" stroke-width="6" fill="none"/><path d="M266,34 l14,13 l-18,4" fill="{m}"/>',
        'framtid': f'<circle cx="430" cy="50" r="11" fill="{m}"/>',
    }[typ]
    lab = (('förr', 'nu', 'framtid'), ('past', 'now', 'future'))[l]
    return (f'<svg class="tidslinje" viewBox="0 0 560 92" role="img" aria-label="{"Tidslinje" if not l else "Timeline"}">'
            '<line x1="16" y1="50" x2="540" y2="50" stroke="#2F2B26" stroke-width="3"/><path d="M540,42 l14,8 l-14,8z" fill="#2F2B26"/>'
            '<line x1="280" y1="32" x2="280" y2="68" stroke="#2F2B26" stroke-width="3" stroke-dasharray="4 3"/>'
            f'{fig}<text x="80" y="88" text-anchor="middle">{lab[0]}</text><text x="280" y="88" text-anchor="middle" font-weight="700">{lab[1]}</text>'
            f'<text x="480" y="88" text-anchor="middle">{lab[2]}</text></svg>')

def bygg_grammatik(l):
    ut = os.path.join(ROT, 'en') if l else ROT
    def skriv(fil, txt): open(os.path.join(ut, fil), 'w', encoding='utf-8').write(txt)
    sti = STI_EN
    ingress = ('Engelskans viktigaste verbtider för åk 7–9. Varje sida visar när tiden används, hur den bildas, signalord, exempel och en kort övning.',
               'The most important English tenses for years 7–9. Each page shows when the tense is used, how it is formed, signal words, examples and a short exercise.')[l]
    rutor = ''.join(f'<li><a href="grammatik-{x["id"]}.html" style="--m:{FARG[x["farg"]][0]};--d:{FARG[x["farg"]][1]};--l:{FARG[x["farg"]][2]}">'
                    f'<b lang="en">{e(x["namn"])}</b><span>{e(x["sv"][l])}</span>{tidslinje(x["tidslinje"], l)}</a></li>' for x in TIDER)
    skriv('grammatik.html', sida('grammatik.html', t('grammatik', l),
          sti + f'<h1>{t("grammatik", l)}</h1><p class="ingress">{ingress}</p><h2>{"Verbtider" if not l else "Verb tenses"}</h2><ul class="rutor gram">{rutor}</ul>',
          l, 'lila', 'grammatik.html'))
    H = (('När använder man den?', 'Så bildas den', 'Tänk på', 'Signalord', 'Exempel', 'Öva', 'Kontrollera', 'Du fick {r} av {n} rätt.', 'Gör om', 'Rätt!', 'Fel – rätt svar:'),
         ('When do you use it?', 'How to form it', 'Remember', 'Signal words', 'Examples', 'Practise', 'Check', 'You got {r} of {n} right.', 'Try again', 'Correct!', 'Wrong – correct answer:'))[l]
    for i, x in enumerate(TIDER):
        fore = TIDER[i - 1] if i else None
        nasta = TIDER[i + 1] if i + 1 < len(TIDER) else None
        tab = ''.join(f'<tr><th>{e(tecken)}</th><td lang="en">{e(a)}</td><td lang="en">{e(b)}</td></tr>' for tecken, a, b in x['tabell'])
        ov = json.dumps([[q, alt] for q, alt in x['ovning']], ensure_ascii=False)
        innehall = (f'<p class="sti"><a href="index.html">{t("start", l)}</a> › <a href="engelska.html">Engelska</a> › <a href="grammatik.html">{t("grammatik", l)}</a></p>'
            f'<h1 lang="en">{e(x["namn"])}</h1><p class="ingress">{e(x["sv"][l])}</p>'
            f'<div class="gramgrid"><section class="gramkort"><h2>{H[0]}</h2>{tidslinje(x["tidslinje"], l)}<ul>'
            + ''.join(f'<li>{e(n[l])}</li>' for n in x['nar']) + '</ul></section>'
            f'<section class="gramkort"><h2>{H[1]}</h2><p>{e(x["bildning"][l])}</p><div class="tabell"><table class="bojning"><tbody>{tab}</tbody></table></div></section>'
            f'<section class="gramkort"><h2>{H[2]}</h2><ul class="tips">' + ''.join(f'<li>{e(tp[l])}</li>' for tp in x['tips']) + '</ul>'
            f'<h2>{H[3]}</h2><p class="signal" lang="en">' + ''.join(f'<span>{e(sg)}</span>' for sg in x['signal']) + '</p></section>'
            f'<section class="gramkort"><h2>{H[4]}</h2><ul class="exempel">' + ''.join(
                f'<li><button class="lyssna-en" data-text="{e(en_)}" aria-label="{t("lyssna", l)}">▶</button><span><b lang="en">{e(en_)}</b><small lang="sv">{e(sv_)}</small></span></li>' for en_, sv_ in x['exempel']) + '</ul></section></div>'
            f'<section class="ovkort bred gramova"><h2>{H[5]}</h2><div id="gramova" data-ov="{e(ov)}" data-h="{e(json.dumps(H[6:], ensure_ascii=False))}"></div></section>'
            '<nav class="bladdra" aria-label="Fler verbtider">'
            + (f'<a href="grammatik-{fore["id"]}.html"><small>← {t("forra", l)}</small><span lang="en">{e(fore["namn"])}</span></a>' if fore else '')
            + (f'<a class="fram" href="grammatik-{nasta["id"]}.html"><small>{t("nasta", l)} →</small><span lang="en">{e(nasta["namn"])}</span></a>' if nasta else '') + '</nav>')
        skriv(f'grammatik-{x["id"]}.html', sida(f'grammatik-{x["id"]}.html', x['namn'], innehall, l, x['farg'], 'grammatik.html', ('grammatik.js',)))

def klocka(h, m):
    """Analog klocka som SVG."""
    def hand(vinkel, langd, bredd, farg):
        a = math.radians(vinkel)
        return f'<line x1="70" y1="70" x2="{70 + langd * math.sin(a):.1f}" y2="{70 - langd * math.cos(a):.1f}" stroke="{farg}" stroke-width="{bredd}" stroke-linecap="round"/>'
    streck = ''.join(f'<line x1="{70 + 52 * math.sin(math.radians(i * 30)):.1f}" y1="{70 - 52 * math.cos(math.radians(i * 30)):.1f}" '
                     f'x2="{70 + 58 * math.sin(math.radians(i * 30)):.1f}" y2="{70 - 58 * math.cos(math.radians(i * 30)):.1f}" stroke="#2F2B26" stroke-width="{4 if i % 3 == 0 else 2}"/>' for i in range(12))
    siffror = ''.join(f'<text x="{70 + 42 * math.sin(math.radians(n * 30)):.1f}" y="{75 - 42 * math.cos(math.radians(n * 30)):.1f}" text-anchor="middle">{n}</text>' for n in (12, 3, 6, 9))
    return (f'<svg class="ovbild-svg" viewBox="0 0 140 140" role="img" aria-label="Klocka">'
            f'<circle cx="70" cy="70" r="64" fill="#fff" stroke="#2F2B26" stroke-width="5"/>{streck}<g font-size="14" font-weight="700" fill="#4A433C" font-family="Inter,sans-serif">{siffror}</g>'
            f'{hand((h % 12) * 30 + m * 0.5, 32, 7, "#2F2B26")}{hand(m * 6, 48, 4, "var(--m)")}<circle cx="70" cy="70" r="5" fill="#2F2B26"/></svg>')

def prepbild(scen, prep):
    """Bild med en katt och ett bord eller en låda."""
    katt = lambda x, y, s: f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="middle">🐱</text>'
    if scen == 'bord':
        bord = ('<rect x="70" y="70" width="140" height="12" rx="4" fill="#9A6B45"/>'
                '<rect x="82" y="82" width="10" height="62" fill="#7A5235"/><rect x="188" y="82" width="10" height="62" fill="#7A5235"/>')
        k = {'on': katt(140, 66, 44), 'under': katt(140, 140, 44), 'next to': katt(250, 142, 44)}[prep]
        inne = bord + k
    else:
        lada = '<rect x="90" y="62" width="110" height="82" rx="4" fill="#C8955F" stroke="#8A5A2E" stroke-width="3"/>'
        if prep == 'in':  # öppen låda: mörk insida, flikar uppåt, katten sticker upp ur lådan
            inne = ('<path d="M90,80 L60,52 L90,62 Z M200,80 L230,52 L200,62 Z" fill="#B07D48" stroke="#8A5A2E" stroke-width="3" stroke-linejoin="round"/>'
                    '<rect x="90" y="62" width="110" height="22" fill="#6E4A26"/>' + katt(145, 86, 46)
                    + '<rect x="90" y="80" width="110" height="64" rx="4" fill="#C8955F" stroke="#8A5A2E" stroke-width="3"/>')
        elif prep == 'behind':  # katten tittar fram bakom lådans kant
            inne = katt(205, 118, 46) + lada
        else:  # in front of
            inne = lada + katt(145, 142, 52)
    return f'<svg class="ovbild-svg bred" viewBox="0 0 300 160" role="img" aria-label="Bild"><line x1="10" y1="145" x2="290" y2="145" stroke="#0000002a" stroke-width="3"/>{inne}</svg>'

def bygg_vardag(l):
    ut = os.path.join(ROT, 'en') if l else ROT
    def skriv(fil, txt): open(os.path.join(ut, fil), 'w', encoding='utf-8').write(txt)
    sti = STI_EN
    ingress = ('Korta lektioner för att träna engelska i vardagen. Lyssna på dialogen, lär dig fraserna och gör övningarna.',
               'Short lessons to practise everyday English. Listen to the dialogue, learn the phrases and do the exercises.')[l]
    rutor = ''.join(f'<li><a href="vardag-{x["id"]}.html" style="--m:{FARG[x["farg"]][0]};--d:{FARG[x["farg"]][1]};--l:{FARG[x["farg"]][2]}">'
                    f'<span class="lekemo" aria-hidden="true">{x["emoji"]}</span><b>{n + 1}. {e(x["namn"][l])}</b><span>{e(x["mal"][l])}</span></a></li>'
                    for n, x in enumerate(LEKTIONER))
    skriv('vardag.html', sida('vardag.html', t('vardag', l), sti + f'<h1>{t("vardag", l)}</h1><p class="ingress">{ingress}</p><ul class="rutor gram">{rutor}</ul>', l, 'gron', 'vardag.html'))
    H = (('Dialog', '▶ Spela hela dialogen', 'Visa svenska', 'Fraser', 'Öva', 'Fråga', 'av', 'Rätt!', 'Fel – rätt svar:', 'Nästa', 'Du fick {r} av {n} rätt.', 'Gör om', 'Lyssna och välj rätt svar.', 'Vad är klockan?', '▶ Lyssna igen', 'Nästa lektion', '■ Stopp'),
         ('Dialogue', '▶ Play the whole dialogue', 'Show Swedish', 'Phrases', 'Practise', 'Question', 'of', 'Correct!', 'Wrong – correct answer:', 'Next', 'You got {r} of {n} right.', 'Try again', 'Listen and choose the right answer.', "What's the time?", '▶ Listen again', 'Next lesson', '■ Stop'))[l]
    for n, x in enumerate(LEKTIONER):
        nasta = LEKTIONER[n + 1] if n + 1 < len(LEKTIONER) else None
        fragor = []
        for q in x['ovning']:
            f = dict(q)
            if q['typ'] == 'klocka':
                f['bild'] = klocka(q['h'], q['m']); f['q'] = H[13]; f['qlang'] = 'en'
            elif q['typ'] == 'prep':
                f['bild'] = prepbild(q['scen'], q['prep'])
            elif q['typ'] == 'lyssna':
                f['q'] = H[12]; f['qlang'] = ''
            fragor.append(f)
        talare = []
        for namn, _, _ in x['dialog']:
            if namn not in talare: talare.append(namn)
        dialog = ''.join(f'<li class="replik t{talare.index(namn) % 2}"><button class="lyssna-en" data-text="{e(en_)}" aria-label="{t("lyssna", l)}">▶</button>'
                         f'<span><b class="namn">{e(namn)}</b> <span lang="en">{e(en_)}</span><small lang="sv">{e(sv_)}</small></span></li>' for namn, en_, sv_ in x['dialog'])
        fraser = ''.join(f'<li><button class="lyssna-en" data-text="{e(en_.replace(" – ", ", ").replace("…", ""))}" aria-label="{t("lyssna", l)}">▶</button><span><b lang="en">{e(en_)}</b><small lang="sv">{e(sv_)}</small></span></li>' for en_, sv_ in x['fraser'])
        innehall = (f'<p class="sti"><a href="index.html">{t("start", l)}</a> › <a href="engelska.html">Engelska</a> › <a href="vardag.html">{t("vardag", l)}</a></p>'
            f'<h1><span aria-hidden="true">{x["emoji"]}</span> {n + 1}. {e(x["namn"][l])}</h1><p class="ingress">{e(x["mal"][l])}</p>'
            f'<div class="gramgrid"><section class="gramkort"><h2>{H[0]}</h2><div class="rad"><button class="knapp" id="spelaalla">{H[1]}</button><button class="knapp ljus" id="stoppa">{H[16]}</button>'
            f'<label class="vaxla"><input type="checkbox" id="visasv" checked> {H[2]}</label></div><ol class="dialog" id="dialog">{dialog}</ol></section>'
            f'<section class="gramkort"><h2>{H[3]}</h2><ul class="exempel">{fraser}</ul></section></div>'
            f'<section class="ovkort bred"><h2>{H[4]}</h2><div id="vardagova" data-ov="{e(json.dumps(fragor, ensure_ascii=False))}" data-h="{e(json.dumps(H, ensure_ascii=False))}"></div></section>'
            f'<nav class="bladdra" aria-label="{t("vardag", l)}">' + (f'<a href="vardag-{LEKTIONER[n - 1]["id"]}.html"><small>← {t("forra", l)}</small>{e(LEKTIONER[n - 1]["namn"][l])}</a>' if n else '')
            + (f'<a class="fram" href="vardag-{nasta["id"]}.html"><small>{t("nasta", l)} →</small>{e(nasta["namn"][l])}</a>' if nasta else '') + '</nav>')
        skriv(f'vardag-{x["id"]}.html', sida(f'vardag-{x["id"]}.html', x['namn'][l], innehall, l, x['farg'], 'vardag.html', ('vardag.js',)))

def bygg_svenska(l):
    ut = os.path.join(ROT, 'en') if l else ROT
    def skriv(fil, txt): open(os.path.join(ut, fil), 'w', encoding='utf-8').write(txt)
    sti = STI_SV
    def topp(d, namnnyckel):
        return (sti + f'<p class="forhands">🛠️ {FORHANDS[l]}</p><h1>{t(namnnyckel, l)}</h1><p class="ingress">{e(d["om"][l])}</p>'
                f'<details class="lararinfo"><summary>{"För lärare: tänk på" if not l else "For teachers: keep in mind"}</summary><ul>'
                + ''.join(f'<li>{e(x[l])}</li>' for x in d['tips']) + '</ul></details>')
    # Dagens känsla
    k = KANSLA
    knappar = ''.join(f'<li><button class="kansla" data-emoji="{em}" data-namn="{e(n)}" style="--m:{FARG[f][0]};--d:{FARG[f][1]};--l:{FARG[f][2]}">'
                      f'<span class="kemo" aria-hidden="true">{em}</span><b lang="sv">{e(n)}</b></button></li>' for em, n, f in k['kanslor'])
    behov = ''.join(f'<li><button class="behov" lang="sv">{e(b)}</button></li>' for b in k['behov'])
    innehall = (topp(k, 'kansla') + f'<section class="ovkort bred"><h2 lang="sv">Hur känns det idag?</h2><ul class="kanslor">{knappar}</ul>'
                f'<h2 lang="sv">Vad behöver du? <small>(valfritt)</small></h2><ul class="fraser behovlista">{behov}</ul>'
                f'<label class="dold" for="kanslatext">Skriv något</label><textarea id="kanslatext" rows="2" lang="sv" placeholder="Vill du skriva något? (valfritt)"></textarea>'
                f'<div class="rad"><button class="knapp stor-knapp" id="visakansla" disabled>{"⛶ Visa för läraren" if not l else "⛶ Show the teacher"}</button>'
                f'<button class="knapp ljus" id="rensakansla">{"Börja om" if not l else "Start over"}</button></div></section>'
                f'<div id="storvy" class="storvy" hidden role="dialog" aria-modal="true"><p class="kemo-stor" id="storemoji"></p><p id="stortext" lang="sv"></p><button class="knapp" id="stang">{"Stäng" if not l else "Close"}</button></div>')
    skriv('dagens-kansla.html', sida('dagens-kansla.html', t('kansla', l), innehall, l, k['farg'], 'dagens-kansla.html', ('svenska.js',)))
    # Skrivstudio
    d = SKRIV
    rutor = ''.join(f'<li><button class="uppgiftval" data-id="{u["id"]}"><span class="lekemo" aria-hidden="true">{u["emoji"]}</span><b lang="sv">{e(u["namn"])}</b>'
                    f'<span lang="sv">{e(u["text"])}</span><em class="stjarna" data-id="{u["id"]}"></em></button></li>' for u in d['uppgifter'])
    innehall = (topp(d, 'skriv') + f'<p class="stjarnor" id="stjarnor" aria-live="polite"></p><ul class="ovningar" id="uppgifter">{rutor}</ul>'
                f'<div id="uppgift" data-uppgifter="{e(json.dumps(d["uppgifter"], ensure_ascii=False))}" data-en="{1 if l else 0}"></div>')
    skriv('skrivstudio.html', sida('skrivstudio.html', t('skriv', l), innehall, l, d['farg'], 'skrivstudio.html', ('svenska.js',)))
    # Min inspelning
    d = INSPEL
    forslag = ''.join(f'<li lang="sv">{e(f)}</li>' for f in d['forslag'])
    L2 = (('● Spela in', '■ Stoppa', 'Ta bort', 'Idéer om du vill', 'Inspelningen finns bara här på sidan och försvinner när du stänger den.', 'Den här webbläsaren kan inte spela in. Prova Chrome eller Safari.', 'Mikrofonen är inte tillåten. Du kan tillåta den i webbläsarens inställningar.', 'Spelar in …'),
          ('● Record', '■ Stop', 'Delete', 'Ideas if you want', 'The recording only exists on this page and disappears when you close it.', 'This browser cannot record. Try Chrome or Safari.', 'The microphone is not allowed. You can allow it in the browser settings.', 'Recording …'))[l]
    innehall = (topp(d, 'inspel') + f'<section class="ovkort bred inspelning" data-t="{e(json.dumps(L2, ensure_ascii=False))}">'
                f'<div class="rad"><button class="knapp stor-knapp" id="spelain">{L2[0]}</button><button class="knapp ljus" id="stoppain" hidden>{L2[1]}</button>'
                f'<span id="inspelstatus" class="liten" aria-live="polite"></span></div>'
                f'<div id="inspelningar"></div><p class="liten">🔒 {L2[4]}</p></section>'
                f'<section class="gramkort"><h2>{L2[3]}</h2><ul>{forslag}</ul></section>')
    if False:  # Min inspelning är pausad tills vidare (2026-12-20). Ändra till True för att visa sidan igen.
     skriv('min-inspelning.html', sida('min-inspelning.html', t('inspel', l), innehall, l, d['farg'], 'min-inspelning.html', ('svenska.js',)))

def main():
    os.makedirs(LJUD, exist_ok=True)
    data_js()
    # Bara en version av sajten, med svenska menyer (2026-12-20). Den gamla engelska versionen i en/ är borttagen;
    # en/index.html skickar gamla länkar vidare till startsidan.
    bygg(0); bygg_grammatik(0); bygg_vardag(0); bygg_svenska(0)
    os.makedirs(os.path.join(ROT, 'en'), exist_ok=True)
    open(os.path.join(ROT, 'en', 'index.html'), 'w', encoding='utf-8').write(
        '<!doctype html><html lang="sv"><head><meta charset="utf-8"><title>Språkkompassen</title>'
        '<meta http-equiv="refresh" content="0; url=../index.html"><link rel="canonical" href="../index.html"></head>'
        '<body><p><a href="../index.html">Till Språkkompassen</a></p></body></html>\n')
    ljusa_nyanser()
    n = sum(1 for o in ORD for v in ('us', 'uk') if ljudfil(o['id'], v))
    print(f'Byggt: {len(ORD)} ord, {len(TIDER)} verbtider, {len(LEKTIONER)} lektioner, {n} inspelningar, {len(FRASER)} snabbfraser, {len(SV_LASTEXTER)} svenska lästexter, {len(SV_HORTEXTER)} svenska hörtexter.')

# Mellannyans ur Nikolas skalor (Luigi, Sunset, Ocean, Crimson) till kanter och accenter: --s läggs bredvid --l.
MELLAN = {'#EDF7E6': '#C2DD6C', '#FFF1DA': '#FFE3B3', '#E3F2FF': '#B3D9FF', '#FFE5E5': '#FF7A7A'}
def ljusa_nyanser():
    import glob, re
    ut = os.environ.get('SK_UT', ROT)
    for f in glob.glob(os.path.join(ut, '*.html')):
        txt = open(f, encoding='utf-8').read()
        ny = re.sub(r'--l:(#[0-9A-Fa-f]{6})(?!;--s)', lambda x: x.group(0) + (f';--s:{MELLAN[x.group(1).upper()]}' if x.group(1).upper() in MELLAN else ''), txt)
        if ny != txt: open(f, 'w', encoding='utf-8').write(ny)

if __name__ == '__main__':
    main()
