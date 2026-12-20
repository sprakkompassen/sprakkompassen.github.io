// Språkkompassen: övningar med orden i ordbanken (flerval, 10 frågor per omgång).
(function () {
  const ORD = window.ORD || [];
  const en = document.body.dataset.lang === 'en';
  const upp = document.body.dataset.upp || '';
  // Svenska delen (svenska-ovningar.html) använder samma övningar med svenska texter och svensk röst
  const SV = document.body.dataset.amne === 'sv';
  const SPR = SV ? 'sv' : 'en';
  let draFlytta = null; // sätts av den övning som visas: (frånZon, frånIndex, tillZon, tillIndex)
  const L = en ? {
    fraga: 'Question', av: 'of', ratt: 'Correct!', fel: 'Not quite. The answer is', nasta: 'Next', igen: 'Play again', tillbaka: 'All exercises',
    resultat: (r, n) => `You got ${r} of ${n} right.`, spela: '▶ Play again', us: 'American', uk: 'British',
    behover: 'Needs at least 4 words with recordings.', bild: 'Which word fits the picture?', svq: 'What is this in English?',
    usuk: 'Is this word British or American?', hor: 'Listen. Which word do you hear?'
  } : {
    fraga: 'Fråga', av: 'av', ratt: 'Rätt!', fel: 'Inte riktigt. Svaret är', nasta: 'Nästa', igen: 'Spela igen', tillbaka: 'Alla övningar',
    resultat: (r, n) => `Du fick ${r} av ${n} rätt.`, spela: '▶ Spela igen', us: 'Amerikanskt', uk: 'Brittiskt',
    behover: 'Behöver minst 4 ord med inspelningar.', bild: 'Vilket ord passar bilden?', svq: 'Vad heter det på engelska?',
    usuk: 'Är ordet brittiskt eller amerikanskt?', hor: 'Lyssna. Vilket ord hör du?'
  };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const blanda = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const visaOrd = o => o.us === o.uk ? o.us : o.uk + ' / ' + o.us;
  const medLjud = ORD.filter(o => o.a && (o.a.us || o.a.uk));
  const olika = ORD.filter(o => o.us !== o.uk);

  function flerval(ratt, pool) {
    const andra = blanda(pool.filter(o => o.id !== ratt.id)).slice(0, 3);
    return blanda([ratt].concat(andra)).map(o => ({ text: visaOrd(o), ratt: o.id === ratt.id, lang: 'en' }));
  }
  const OVNINGAR = [
    { id: 'bild', namn: en ? 'Picture and word' : 'Bild och ord', text: en ? 'See a picture, choose the English word.' : 'Se en bild och välj det engelska ordet.',
      ok: () => ORD.length >= 4, fragor: () => blanda(ORD).slice(0, 10).map(o => ({ q: L.bild, stor: o.e, alt: flerval(o, ORD) })) },
    { id: 'sv', namn: en ? 'Swedish to English' : 'Svenska till engelska', text: en ? 'Read the Swedish word, choose the English.' : 'Läs det svenska ordet och välj det engelska.',
      ok: () => ORD.length >= 4, fragor: () => blanda(ORD).slice(0, 10).map(o => ({ q: L.svq, stor: o.sv, storLang: 'sv', alt: flerval(o, ORD) })) },
    { id: 'usuk', namn: en ? 'UK or US?' : 'UK eller US?', text: en ? 'Decide if a word is British or American.' : 'Avgör om ordet är brittiskt eller amerikanskt.',
      ok: () => olika.length >= 2, fragor: () => blanda(olika).slice(0, 10).map(o => {
        const v = Math.random() < .5 ? 'us' : 'uk';
        return { q: L.usuk, stor: o[v], storLang: 'en', liten: o.e + ' ' + o.sv,
          alt: [{ text: L.uk, flagga: 'uk', ratt: v === 'uk' }, { text: L.us, flagga: 'us', ratt: v === 'us' }] };
      }) },
    { id: 'hor', namn: en ? 'Listen and choose' : 'Lyssna och välj',
      text: medLjud.length >= 4 ? (en ? 'Hear a teacher say a word, choose the right one.' : 'Hör en lärare säga ett ord och välj rätt.')
                                : (en ? 'Hear a word, choose the right one. (Computer voice until the teachers\' recordings are added.)' : 'Hör ett ord och välj rätt. (Datorröst tills lärarnas inspelningar finns.)'),
      ok: () => ORD.length >= 4, fragor: () => {
        // Lärarnas inspelningar när minst 4 ord är inspelade, annars datorns röst (brittisk eller amerikansk)
        const inspelat = medLjud.length >= 4;
        return blanda(inspelat ? medLjud : ORD).slice(0, 10).map(o => {
          const v = inspelat ? (o.a.us && o.a.uk ? (Math.random() < .5 ? 'us' : 'uk') : (o.a.us ? 'us' : 'uk')) : (Math.random() < .5 ? 'us' : 'uk');
          const alt = blanda([o].concat(blanda(ORD.filter(x => x.id !== o.id)).slice(0, 3))).map(x => ({ text: x[v], ratt: x.id === o.id, lang: 'en' }));
          return inspelat ? { q: L.hor, ljud: upp + o.a[v], alt } : { q: L.hor, tal: o[v], talLang: v === 'uk' ? 'en-GB' : 'en-US', alt };
        });
      } },
  ];

  // ---------- Meningar och texter ----------
  const T2 = en ? {
    bygg: 'Build sentences', byggText: 'Put the English words in the right order.',
    las: 'Reading', lasText: 'Read a short text and answer four questions.',
    hor: 'Listening', horText: 'Listen to a text and answer four questions.',
    niva: 'Level', valjNiva: 'Choose a level', valjText: 'Choose a text',
    nivaNamn: ['', 'Level 1 – short sentences', 'Level 2 – longer sentences', 'Level 3 – challenging sentences'],
    oversatt: 'Build the sentence in English:', kontrollera: 'Check', angra: 'Start over', mening: 'Sentence',
    lyssna: '▶ Listen', langsamt: '🐢 Slowly', datorrost: 'Computer voice', visaText: 'Show the text', klar: 'Done!',
    rattSvar: 'Correct answer:', fragor: 'Questions'
  } : {
    bygg: 'Bygg meningar', byggText: SV ? 'Dra orden till rätt plats så att det blir en mening.' : 'Dra de engelska orden till rätt plats.',
    las: 'Läsförståelse', lasText: 'Läs en kort text och svara på fyra frågor.',
    hor: 'Hörförståelse', horText: 'Lyssna på en text och svara på fyra frågor.',
    niva: 'Nivå', valjNiva: 'Välj nivå', valjText: 'Välj en text',
    nivaNamn: ['', 'Nivå 1 – korta meningar', 'Nivå 2 – längre meningar', 'Nivå 3 – utmanande meningar'],
    oversatt: SV ? 'Dra orden till rätt plats. Bilden ger en ledtråd.' : 'Bygg meningen på engelska:', drahjalp: 'Dra ett ord till raden, eller tryck på det. Du kan dra orden för att byta plats.', kontrollera: 'Kontrollera', angra: 'Börja om', mening: 'Mening',
    lyssna: '▶ Lyssna', langsamt: '🐢 Långsamt', datorrost: 'Datorröst', visaText: 'Visa texten', klar: 'Klart!',
    rattSvar: 'Rätt svar:', fragor: 'Frågor'
  };
  T2.stegvis = en ? '🐢 Sentence by sentence' : '🐢 Mening för mening';
  T2.stegvisText = en ? 'Listen to one sentence at a time, as many times as you want.' : 'Lyssna på en mening i taget, så många gånger du vill.';
  T2.foreg = en ? 'Previous sentence' : 'Föregående mening'; T2.nastaM = en ? 'Next sentence' : 'Nästa mening';
  T2.nyckel = en ? 'Key words' : 'Viktiga ord';
  // Ordlistor: ordet med stor bokstav, och ett tankstreck före förklaringen
  const stor = s => s ? s.charAt(0).toUpperCase() + s.slice(1) : s;
  T2.foreRubrik = en ? 'Before you listen' : 'Innan du lyssnar';
  T2.foreText = en ? 'Look at the key words and read the questions first. Then you know what to listen for.' : 'Titta på de viktiga orden och läs frågorna först. Då vet du vad du ska lyssna efter.';
  T2.lyssnaEfter = en ? 'Listen for this' : 'Lyssna efter det här';
  T2.gissa = en ? 'Can you guess some of the answers already? Think about it before you listen.' : 'Kan du redan gissa några av svaren? Fundera innan du lyssnar.';
  T2.redo = en ? "I'm ready – listen ▶" : 'Jag är redo – lyssna ▶';
  const T3 = en ? {
    memory: 'Word memory', memoryText: 'Turn the cards and match each word with its explanation.', memoryFraga: 'Find the pairs: a word and what it means.',
    kort: 'Card', parHittade: (p, n) => `${p} of ${n} pairs found.`, inteLika: 'Not a pair. Try again!', klarMemory: f => `All pairs found in ${f} tries!`,
    motsats: 'Opposites', motsatsText: 'Choose the word that means the opposite.', motsatsFraga: 'What is the opposite?',
    gradera: 'Word scales', graderaText: 'Put the words in order, from least to most.', graderaFraga: 'Put the words in order on the scale.',
    minipar: 'Which word do you hear?', miniparText: 'Two words that sound almost the same. Listen carefully and choose.',
    minipar1: 'Level 1 – single words', minipar2: 'Level 2 – words in a sentence', horOrd: 'Listen. Which word do you hear?', horMening: 'Listen to the sentence. Which word do you hear?'
  } : {
    memory: 'Ordmemory', memoryText: 'Vänd korten och para ihop varje ord med sin förklaring.', memoryFraga: 'Hitta paren: ett ord och vad det betyder.',
    kort: 'Kort', parHittade: (p, n) => `${p} av ${n} par hittade.`, inteLika: 'Inget par. Försök igen!', klarMemory: f => `Alla par hittade på ${f} försök!`,
    motsats: 'Motsatsord', motsatsText: 'Välj ordet som betyder motsatsen.', motsatsFraga: 'Vad är motsatsen?',
    gradera: 'Gradera ord', graderaText: 'Sätt orden i ordning, från minst till mest.', graderaFraga: 'Sätt orden i ordning på skalan.',
    minipar: 'Vilket ord hör du?', miniparText: 'Två ord som låter nästan likadant. Lyssna noga och välj.',
    minipar1: 'Nivå 1 – enstaka ord', minipar2: 'Nivå 2 – ordet i en mening', horOrd: 'Lyssna. Vilket ord hör du?', horMening: 'Lyssna på meningen. Vilket ord hör du?'
  };
  const LARARE = window.LARARE || { uk: 'UK', us: 'US' };
  const flagg = v => `<img class="flagga" src="${upp}flaggor/${v}.svg" alt="">`;
  // Talsyntes: brittisk röst i engelska delen, svensk (helst kvinnlig) röst i svenska delen
  function rost() {
    const r = speechSynthesis.getVoices();
    if (SV) {
      const sv = r.filter(x => /^sv/i.test(x.lang));
      return sv.find(x => /sofie|hedvig|alva|klara|google svenska|female|kvinn/i.test(x.name)) || sv[0];
    }
    return r.find(x => /^en[-_]GB/i.test(x.lang)) || r.find(x => /^en/i.test(x.lang));
  }
  function tala(text, fart) {
    if (!window.speechSynthesis) return;
    speechSynthesis.cancel();
    const v = rost();
    (text.match(/[^.!?]+[.!?"]*/g) || [text]).forEach(del => {
      const u = new SpeechSynthesisUtterance(del.trim()); u.lang = v ? v.lang : (SV ? 'sv-SE' : 'en-GB'); if (v) u.voice = v; u.rate = fart || 0.9;
      speechSynthesis.speak(u);
    });
  }
  if (window.speechSynthesis) speechSynthesis.getVoices();

  function valj(rubrik, alternativ, vid) {
    if (window.stoppaLjud) window.stoppaLjud();
    lista.hidden = true;
    yta.innerHTML = `<div class="ovkort"><p class="ovq">${esc(rubrik)}</p><div class="alt valj">${alternativ.map((a, i) =>
      `<button data-i="${i}">${a}</button>`).join('')}</div><div class="rad"><button class="knapp ljus" id="tillbaka">← ${L.tillbaka}</button></div></div>`;
    yta.querySelectorAll('.valj button').forEach(b => b.onclick = () => vid(+b.dataset.i));
    document.getElementById('tillbaka').onclick = tillbaka;
    yta.querySelector('.valj button').focus();
  }

  // Bygg meningar
  function byggStart() {
    const nivaer = Object.keys(window.MENINGAR || {});
    valj(T2.valjNiva, nivaer.map(n => esc(T2.nivaNamn[n] || T2.niva + ' ' + n)), i => byggOmgang(nivaer[i]));
  }
  function byggOmgang(niva) {
    const fr = blanda(window.MENINGAR[niva]).slice(0, 6);
    let i = 0, poang = 0;
    const namn = T2.bygg + ' · ' + T2.niva + ' ' + niva;
    function visa() {
      const [eng, sv] = fr[i];
      const ord = eng.split(' ');
      // Svenska delen: bild som ledtråd och en knapp för att höra meningen. Engelska delen: den svenska översättningen.
      const ledtrad = SV ? `<p class="stor" aria-hidden="true">${esc(sv)}</p><p><button class="knapp ljus" id="horm">🔊 Hör meningen</button></p>`
                         : `<p class="stor mening-sv" lang="sv">${esc(sv)}</p>`;
      let pool = blanda(ord.map((o, k) => ({ o, k })));
      if (pool.every((p, k) => p.k === k) && ord.length > 1) pool.reverse();
      let svar = [];
      yta.innerHTML = `<div class="ovkort"><p class="ovnr">${esc(namn)} · ${T2.mening} ${i + 1} ${L.av} ${fr.length}</p>
        <p class="ovq">${T2.oversatt}</p>${ledtrad}
        <div class="byggsvar" id="byggsvar" data-zon="svar" lang="${SPR}" aria-label="Ditt svar"></div>
        <div class="byggpool" id="byggpool" data-zon="pool" lang="${SPR}"></div><p class="liten drahjalp">${T2.drahjalp}</p>
        <div class="rad"><button class="knapp" id="kontrollera" disabled>${T2.kontrollera}</button><button class="knapp ljus" id="angra">${T2.angra}</button></div>
        <div class="svar" id="svar"></div></div>`;
      const svarEl = document.getElementById('byggsvar'), poolEl = document.getElementById('byggpool'), kontr = document.getElementById('kontrollera');
      function rita() {
        svarEl.innerHTML = svar.map((p, n) => `<button class="bricka" data-n="${n}">${esc(p.o)}</button>`).join('') || '<span class="tomt">…</span>';
        poolEl.innerHTML = pool.map((p, n) => `<button class="bricka" data-n="${n}">${esc(p.o)}</button>`).join('');
        kontr.disabled = pool.length > 0;
        svarEl.querySelectorAll('.bricka').forEach(b => b.onclick = () => { pool.push(svar.splice(+b.dataset.n, 1)[0]); rita(); });
        poolEl.querySelectorAll('.bricka').forEach(b => b.onclick = () => { svar.push(pool.splice(+b.dataset.n, 1)[0]); rita(); (poolEl.querySelector('.bricka') || kontr).focus(); });
      }
      rita();
      draFlytta = (fz, fn, tz, ti) => { const fran = fz === 'svar' ? svar : pool, till = tz === 'svar' ? svar : pool; till.splice(ti, 0, fran.splice(fn, 1)[0]); rita(); };
      const hm = document.getElementById('horm'); if (hm) hm.onclick = () => tala(eng, 0.85);
      document.getElementById('angra').onclick = () => { pool = pool.concat(svar); svar = []; rita(); };
      kontr.onclick = () => {
        const ratt = svar.map(p => p.o).join(' ') === eng;
        if (ratt) poang++;
        svarEl.classList.add(ratt ? 'ratt' : 'fel');
        svarEl.querySelectorAll('button').forEach(b => b.disabled = true);
        document.querySelector('.ovkort .rad').hidden = true;
        document.getElementById('svar').innerHTML = `<p><strong>${ratt ? L.ratt : T2.rattSvar}</strong>${ratt ? '' : ` <span lang="${SPR}">${esc(eng)}</span>`}</p>
          <div class="rad"><button class="knapp ljus" id="lyssnam">${T2.lyssna}</button><button class="knapp" id="nasta">${L.nasta} →</button></div>`;
        document.getElementById('lyssnam').onclick = () => tala(eng);
        const n = document.getElementById('nasta'); n.focus();
        n.onclick = () => { i++; i < fr.length ? visa() : resultat(namn, poang, fr.length, () => byggOmgang(niva)); };
      };
    }
    lista.hidden = true;
    visa();
  }

  // ---------- Dra och släpp ----------
  // Fungerar med mus, pekskärm (Chromebook, mobil, surfplatta) och penna. Ett tryck utan att dra gör som förut,
  // så tangentbord och skärmläsare fungerar också. Zoner märks med data-zon, brickor med class="bricka" och data-n.
  function draSlapp(rot) {
    let d = null, slapptes = 0;
    rot.addEventListener('pointerdown', ev => {
      const b = ev.target.closest('.bricka');
      if (!b || b.disabled || ev.button > 0 || !b.closest('[data-zon]') || !draFlytta) return;
      d = { b, zon: b.closest('[data-zon]'), n: +b.dataset.n, x: ev.clientX, y: ev.clientY, igang: false, id: ev.pointerId };
    });
    function stad() {
      if (d && d.igang) { d.spoke.remove(); d.plats.remove(); d.b.classList.remove('dras'); document.body.classList.remove('drar'); }
      d = null;
    }
    window.addEventListener('pointermove', ev => {
      if (!d || ev.pointerId !== d.id) return;
      if (!d.igang) {
        if (Math.hypot(ev.clientX - d.x, ev.clientY - d.y) < 8) return;
        d.igang = true;
        const r = d.b.getBoundingClientRect();
        d.dx = d.x - r.left; d.dy = d.y - r.top;
        d.spoke = d.b.cloneNode(true); d.spoke.classList.add('spoke'); d.spoke.removeAttribute('id'); d.spoke.style.width = r.width + 'px';
        document.body.appendChild(d.spoke);
        d.b.classList.add('dras'); document.body.classList.add('drar');
        d.plats = document.createElement('span'); d.plats.className = 'plats'; d.plats.style.width = r.width + 'px'; d.plats.setAttribute('aria-hidden', 'true');
      }
      ev.preventDefault();
      d.spoke.style.left = (ev.clientX - d.dx) + 'px'; d.spoke.style.top = (ev.clientY - d.dy) + 'px';
      const under = document.elementFromPoint(ev.clientX, ev.clientY);
      const zon = under && under.closest('[data-zon]');
      if (!zon || !rot.contains(zon)) { d.plats.remove(); d.mal = null; return; }
      if (zon.dataset.zon === 'tavla') { d.plats.remove(); d.mal = { zon, i: 0 }; return; }
      const brickor = [...zon.querySelectorAll('.bricka')].filter(x => x !== d.b);
      let i = brickor.length;
      for (let k = 0; k < brickor.length; k++) {
        const r = brickor[k].getBoundingClientRect();
        if (ev.clientY < r.top || (ev.clientY <= r.bottom && ev.clientX < r.left + r.width / 2)) { i = k; break; }
      }
      d.mal = { zon, i };
      const fore = brickor[i];
      if (fore) { if (d.plats.nextSibling !== fore) fore.before(d.plats); }
      else if (zon.lastElementChild !== d.plats) { zon.querySelectorAll('.tomt').forEach(x => x.remove()); zon.appendChild(d.plats); }
    }, { passive: false });
    window.addEventListener('pointerup', ev => {
      if (!d || ev.pointerId !== d.id) return;
      const var_igang = d.igang, mal = d.mal, fran = d.zon.dataset.zon, n = d.n;
      stad();
      if (!var_igang) return;
      slapptes = Date.now();
      if (mal && draFlytta) draFlytta(fran, n, mal.zon.dataset.zon, mal.i);
    });
    window.addEventListener('pointercancel', stad);
    // Klicket som kommer efter ett släpp ska inte räknas som ett tryck
    rot.addEventListener('click', ev => { if (Date.now() - slapptes < 250) { ev.stopPropagation(); ev.preventDefault(); } }, true);
  }

  // ---------- Säg det med ord: fri ordtavla ----------
  function tavla() {
    const grupper = window.ORDTAVLA;
    const alla = grupper.flatMap(([, ord]) => ord);
    let rad = [];
    lista.hidden = true;
    const LT = { rubrik: 'Säg det med ord', fraga: 'Dra orden till raden, eller tryck på dem. Dra för att byta plats. Tryck på ett ord i raden för att ta bort det.',
                 las: '🔊 Läs upp', stort: '⛶ Visa stort', rensa: 'Rensa', eget: 'Eget ord', lagg: '+ Lägg till', stang: 'Stäng', tom: 'Din mening hamnar här …' };
    yta.innerHTML = `<div class="ovkort bred"><p class="ovnr">${LT.rubrik}</p><p class="ovq">${LT.fraga}</p>
      <div class="byggsvar meddelande" id="byggsvar" data-zon="svar" lang="${SPR}" aria-label="Din mening" aria-live="polite"></div>
      <div class="rad"><button class="knapp" id="tlas">${LT.las}</button><button class="knapp ljus" id="tstor">${LT.stort}</button><button class="knapp ljus" id="trensa">${LT.rensa}</button></div>
      <div class="ordtavla" data-zon="tavla" lang="${SPR}">${grupper.map(([namn, ord], g) => {
        const start = grupper.slice(0, g).reduce((s, [, o]) => s + o.length, 0);
        return `<div class="tgrupp"><h3>${esc(namn)}</h3><div class="byggpool">${ord.map((o, k) => `<button class="bricka" data-n="${start + k}">${esc(o)}</button>`).join('')}</div></div>`;
      }).join('')}</div>
      <div class="rad egetord"><label>${LT.eget} <input id="teget" type="text" maxlength="30" lang="${SPR}" autocomplete="off"></label><button class="knapp ljus" id="tlagg">${LT.lagg}</button></div>
      <div class="rad"><button class="knapp ljus" id="tillbaka">← ${L.tillbaka}</button></div></div>
      <div id="storvy" class="storvy" hidden role="dialog" aria-modal="true" aria-label="${LT.stort}"><p id="stortext" lang="${SPR}"></p><button class="knapp" id="stang">${LT.stang}</button></div>`;
    const radEl = document.getElementById('byggsvar');
    const text = () => { const t = rad.join(' ').replace(/ ([?.!,])/g, '$1'); return t.charAt(0).toUpperCase() + t.slice(1); };
    function rita() {
      radEl.innerHTML = rad.map((o, n) => `<button class="bricka" data-n="${n}">${esc(o)}</button>`).join('') || `<span class="tomt">${LT.tom}</span>`;
      radEl.querySelectorAll('.bricka').forEach(b => b.onclick = () => { rad.splice(+b.dataset.n, 1); rita(); });
    }
    yta.querySelectorAll('.ordtavla .bricka').forEach(b => b.onclick = () => { rad.push(alla[+b.dataset.n]); rita(); });
    draFlytta = (fz, fn, tz, ti) => {
      if (fz === 'tavla' && tz === 'svar') rad.splice(ti, 0, alla[fn]);
      else if (fz === 'svar' && tz === 'svar') rad.splice(ti, 0, rad.splice(fn, 1)[0]);
      else if (fz === 'svar' && tz === 'tavla') rad.splice(fn, 1);
      rita();
    };
    const eget = document.getElementById('teget');
    const lagg = () => { const v = eget.value.trim(); if (v) { rad.push(v); rita(); eget.value = ''; eget.focus(); } };
    document.getElementById('tlagg').onclick = lagg;
    eget.addEventListener('keydown', ev => { if (ev.key === 'Enter') { ev.preventDefault(); lagg(); } });
    document.getElementById('tlas').onclick = () => { if (rad.length) tala(text(), 0.9); };
    document.getElementById('trensa').onclick = () => { rad = []; rita(); };
    const storvy = document.getElementById('storvy');
    document.getElementById('tstor').onclick = () => { if (!rad.length) return; document.getElementById('stortext').textContent = text(); storvy.hidden = false; document.getElementById('stang').focus(); };
    document.getElementById('stang').onclick = () => { storvy.hidden = true; document.getElementById('tstor').focus(); };
    document.getElementById('tillbaka').onclick = tillbaka;
    rita();
    yta.querySelector('.ordtavla .bricka').focus();
  }

  // Resultat under en övning som redan syns (sant/falskt, dialog)
  function resultatHar(el, poang, antal, igen) {
    const s = Math.round(poang / antal * 5);
    el.innerHTML = `<p class="stor" aria-hidden="true">${'★'.repeat(s)}${'☆'.repeat(5 - s)}</p><p><strong>${L.resultat(poang, antal)}</strong></p>
      <div class="rad"><button class="knapp" id="igenH">${L.igen}</button><button class="knapp ljus" id="tillbakaH">${L.tillbaka}</button></div>`;
    document.getElementById('igenH').onclick = igen;
    document.getElementById('tillbakaH').onclick = tillbaka;
    document.getElementById('igenH').focus();
  }
  function resultat(namn, poang, antal, igen) {
    const s = Math.round(poang / antal * 5);
    yta.innerHTML = `<div class="ovkort"><p class="ovnr">${esc(namn)}</p><p class="stor" aria-hidden="true">${'★'.repeat(s)}${'☆'.repeat(5 - s)}</p><p>${L.resultat(poang, antal)}</p>
      <div class="rad"><button class="knapp" id="igen">${L.igen}</button><button class="knapp ljus" id="tillbaka">${L.tillbaka}</button></div></div>`;
    document.getElementById('igen').onclick = igen;
    document.getElementById('tillbaka').onclick = tillbaka;
    document.getElementById('igen').focus();
  }

  // Läs- och hörförståelse: text + fyra frågor med fyra alternativ (rätt svar står först i datan)
  function textStart(typ) {
    const texter = (typ === 'las' ? (window.LASTEXTER || []) : (window.HORTEXTER || [])).slice().sort((a, b) => a.niva - b.niva);
    valj(T2.valjText, texter.map(t => `<span class="nivatagg">${T2.niva} ${t.niva}</span> <span lang="${SPR}">${esc(t.titel)}</span>`), i => textOvning(typ, texter[i]));
  }
  function textOvning(typ, t, redo) {
    if (window.stoppaLjud) window.stoppaLjud();
    if (typ === 'hor' && !redo && t.nyckelord) return fore(t);
    const namn = (typ === 'las' ? T2.las : T2.hor) + ' · ' + t.titel;
    let poang = 0, besvarade = 0;
    const lyssna = typ === 'hor' ? `<div class="rad lyssnarad">
        ${(SV ? ['sv'] : ['uk', 'us']).filter(v => t.a && t.a[v]).map(v => `<button class="ljud ${v}" data-src="${upp}${t.a[v]}">${flagg(SV ? 'se' : v)} ${SV ? '▶ Lyssna' : esc(LARARE[v])}</button>`).join('')}
        ${t.a && Object.keys(t.a).length ? '' : `<button class="knapp" id="tts">${T2.lyssna}</button><button class="knapp ljus" id="tts-l">${T2.langsamt}</button><span class="liten">${flagg(SV ? 'se' : 'uk')} ${T2.datorrost}</span>`}
      </div>` : '';
    const meningar = t.text.match(/[^.!?]+[.!?"]*/g) || [t.text];
    const steg = typ === 'hor' ? `<details class="stegvis"><summary>${T2.stegvis}</summary><div class="rad">
        <button class="knapp ljus" id="mfore" aria-label="${T2.foreg}">◀</button><button class="knapp" id="mspela">▶ <span id="mnr">${T2.mening} 1 ${L.av} ${meningar.length}</span></button>
        <button class="knapp ljus" id="mnasta" aria-label="${T2.nastaM}">▶▶</button></div><p class="liten">${T2.stegvisText}</p></details>
        ${t.nyckelord ? `<details class="stegvis"><summary>${T2.nyckel}</summary><ul class="nyckelord">${t.nyckelord.map(([a, b]) => `<li><b lang="${SPR}">${esc(stor(a))}</b> – <span lang="sv">${esc(b)}</span></li>`).join('')}</ul></details>` : ''}` : '';
    const textHtml = `<div class="lastext" lang="${SPR}" id="lastext"${typ === 'hor' ? ' hidden' : ''}><h3>${esc(t.titel)}</h3><p>${esc(t.text)}</p></div>`;
    yta.innerHTML = `<div class="ovkort bred"><p class="ovnr">${esc(namn)} · ${T2.niva} ${t.niva}</p>${lyssna}${steg}${textHtml}
      <h3 class="fragrubrik">${T2.fragor}</h3>
      ${t.fragor.map(([q, alt], k) => {
        const blandat = blanda(alt.map((a, n) => ({ a, ratt: n === 0 })));
        return `<div class="textfraga" data-k="${k}"><p class="ovq" lang="${SPR}">${k + 1}. ${esc(q)}</p><div class="alt abcd">${blandat.map((x, n) =>
          `<button lang="${SPR}" data-r="${x.ratt ? 1 : 0}"><span class="bokstav" aria-hidden="true">${'ABCD'[n]}</span><span>${esc(x.a)}</span></button>`).join('')}</div></div>`;
      }).join('')}
      <div class="svar" id="svar"></div></div>`;
    if (typ === 'hor') {
      const b1 = document.getElementById('tts'), b2 = document.getElementById('tts-l');
      if (b1) { b1.onclick = () => tala(t.text, 0.9); b2.onclick = () => tala(t.text, 0.65); }
      let m = 0;
      const nr = document.getElementById('mnr');
      const spelaM = () => { nr.textContent = `${T2.mening} ${m + 1} ${L.av} ${meningar.length}`; tala(meningar[m].trim(), 0.8); };
      document.getElementById('mspela').onclick = spelaM;
      document.getElementById('mfore').onclick = () => { m = Math.max(0, m - 1); spelaM(); };
      document.getElementById('mnasta').onclick = () => { m = Math.min(meningar.length - 1, m + 1); spelaM(); };
    }
    yta.querySelectorAll('.textfraga').forEach(f => f.querySelectorAll('button').forEach(b => b.onclick = () => {
      f.querySelectorAll('button').forEach(x => { x.disabled = true; if (x.dataset.r === '1') x.classList.add('ratt'); });
      if (b.dataset.r === '1') poang++; else b.classList.add('fel');
      besvarade++;
      if (besvarade === t.fragor.length) {
        const s = Math.round(poang / besvarade * 5);
        document.getElementById('svar').innerHTML = `<p class="stor" aria-hidden="true">${'★'.repeat(s)}${'☆'.repeat(5 - s)}</p><p><strong>${L.resultat(poang, besvarade)}</strong></p>
          <div class="rad">${typ === 'hor' ? `<button class="knapp ljus" id="visatext">${T2.visaText}</button>` : ''}<button class="knapp" id="igen">${L.igen}</button><button class="knapp ljus" id="tillbaka">${L.tillbaka}</button></div>`;
        const vt = document.getElementById('visatext');
        if (vt) vt.onclick = () => { document.getElementById('lastext').hidden = false; vt.remove(); };
        document.getElementById('igen').onclick = () => textOvning(typ, t);
        document.getElementById('tillbaka').onclick = tillbaka;
        document.getElementById('igen').focus();
      }
    }));
    lista.hidden = true;
    (yta.querySelector('.lyssnarad button') || yta.querySelector('.textfraga button')).focus();
  }

  // Före lyssningen: nyckelord och frågorna först, så att eleven vet vad hon ska lyssna efter
  function fore(t) {
    lista.hidden = true;
    yta.innerHTML = `<div class="ovkort bred"><p class="ovnr">${esc(T2.hor + ' · ' + t.titel)} · ${T2.niva} ${t.niva}</p>
      <h2>${T2.foreRubrik}</h2><p>${T2.foreText}</p>
      <h3>${T2.nyckel}</h3><ul class="nyckelord">${t.nyckelord.map(([a, b]) => `<li><button class="lyssna-ord" data-text="${esc(a)}" aria-label="${esc(a)}">▶</button><b lang="${SPR}">${esc(stor(a))}</b> – <span lang="sv">${esc(b)}</span></li>`).join('')}</ul>
      <h3>${T2.lyssnaEfter}</h3><ol class="forefragor" lang="${SPR}">${t.fragor.map(([q]) => `<li>${esc(q)}</li>`).join('')}</ol>
      <p class="liten">${T2.gissa}</p>
      <div class="rad"><button class="knapp stor-knapp" id="redo">${T2.redo}</button><button class="knapp ljus" id="tillbaka">← ${L.tillbaka}</button></div></div>`;
    yta.querySelectorAll('.lyssna-ord').forEach(b => b.onclick = () => tala(b.dataset.text, 0.8));
    document.getElementById('redo').onclick = () => textOvning('hor', t, true);
    document.getElementById('tillbaka').onclick = tillbaka;
    document.getElementById('redo').focus();
  }

  // Ordmemory: ord mot förklaring (vända kort)
  function memory() {
    const valda = blanda(ORD).slice(0, 6);
    const kortA = blanda(valda.flatMap(o => [{ id: o.id, typ: 'ord', text: visaOrd(o), e: o.e }, { id: o.id, typ: 'forkl', text: o.forkl }]));
    let oppna = [], par = 0, forsok = 0, last = false;
    lista.hidden = true;
    yta.innerHTML = `<div class="ovkort bred"><p class="ovnr">${T3.memory}</p><p class="ovq">${T3.memoryFraga}</p>
      <ul class="memory" lang="en">${kortA.map((k, i) => `<li><button class="mkort ${k.typ}" data-i="${i}" aria-label="${T3.kort} ${i + 1}"><span class="bak" aria-hidden="true">?</span><span class="fram">${k.e ? `<i aria-hidden="true">${k.e}</i>` : ''}${esc(k.text)}</span></button></li>`).join('')}</ul>
      <p class="liten" id="mstatus" aria-live="polite"></p><div class="svar" id="svar"></div>
      <div class="rad"><button class="knapp ljus" id="tillbaka">← ${L.tillbaka}</button></div></div>`;
    document.getElementById('tillbaka').onclick = tillbaka;
    const knappar = [...yta.querySelectorAll('.mkort')];
    const status = document.getElementById('mstatus');
    knappar.forEach(b => b.onclick = () => {
      if (last || b.classList.contains('vand') || b.classList.contains('klar')) return;
      const k = kortA[+b.dataset.i];
      b.classList.add('vand'); b.setAttribute('aria-label', k.text);
      if (k.typ === 'ord') tala(k.text.split(' / ')[0], 0.9);
      oppna.push(b);
      if (oppna.length < 2) return;
      forsok++;
      const [x, y] = oppna.map(o => kortA[+o.dataset.i]);
      if (x.id === y.id && x.typ !== y.typ) {
        oppna.forEach(o => { o.classList.add('klar'); }); oppna = []; par++;
        status.textContent = T3.parHittade(par, valda.length);
        if (par === valda.length) {
          document.getElementById('svar').innerHTML = `<p class="stor" aria-hidden="true">🎉</p><p><strong>${T3.klarMemory(forsok)}</strong></p>
            <div class="rad"><button class="knapp" id="igen">${L.igen}</button></div>`;
          document.getElementById('igen').onclick = memory; document.getElementById('igen').focus();
        }
      } else {
        last = true; status.textContent = T3.inteLika;
        setTimeout(() => { oppna.forEach(o => { o.classList.remove('vand'); o.setAttribute('aria-label', T3.kort + ' ' + (+o.dataset.i + 1)); }); oppna = []; last = false; }, 1400);
      }
    });
    knappar[0].focus();
  }

  // Gradera ord: sätt orden i ordning på en skala
  function gradera() {
    const skalor = blanda(window.GRADERA || []).slice(0, 5);
    let i = 0, poang = 0;
    lista.hidden = true;
    function visa() {
      const sk = skalor[i];
      let pool = blanda(sk.ord.slice());
      if (pool.every((o, k) => o === sk.ord[k])) pool.reverse();
      let svar = [];
      yta.innerHTML = `<div class="ovkort bred"><p class="ovnr">${T3.gradera} · ${i + 1} ${L.av} ${skalor.length}</p>
        <p class="ovq">${T3.graderaFraga}</p>
        <div class="skala"><span>${esc(sk.fran[en ? 1 : 0])}</span><span class="pil" aria-hidden="true">${sk.e}</span><span>${esc(sk.till[en ? 1 : 0])}</span></div>
        <div class="byggsvar skalsvar" id="byggsvar" data-zon="svar" lang="en"></div><div class="byggpool" id="byggpool" data-zon="pool" lang="en"></div>
        <div class="rad"><button class="knapp" id="kontrollera" disabled>${T2.kontrollera}</button><button class="knapp ljus" id="angra">${T2.angra}</button></div>
        <div class="svar" id="svar"></div></div>`;
      const svarEl = document.getElementById('byggsvar'), poolEl = document.getElementById('byggpool'), kontr = document.getElementById('kontrollera');
      function rita() {
        svarEl.innerHTML = svar.map((o, n) => `<button class="bricka" data-n="${n}">${esc(o)}</button>`).join('<span class="mindre" aria-hidden="true">›</span>') || '<span class="tomt">…</span>';
        poolEl.innerHTML = pool.map((o, n) => `<button class="bricka" data-n="${n}">${esc(o)}</button>`).join('');
        kontr.disabled = pool.length > 0;
        svarEl.querySelectorAll('.bricka').forEach(b => b.onclick = () => { pool.push(svar.splice(+b.dataset.n, 1)[0]); rita(); });
        poolEl.querySelectorAll('.bricka').forEach(b => b.onclick = () => { tala(b.textContent, 0.9); svar.push(pool.splice(+b.dataset.n, 1)[0]); rita(); (poolEl.querySelector('.bricka') || kontr).focus(); });
      }
      rita();
      draFlytta = (fz, fn, tz, ti) => { const fran = fz === 'svar' ? svar : pool, till = tz === 'svar' ? svar : pool; till.splice(ti, 0, fran.splice(fn, 1)[0]); rita(); };
      document.getElementById('angra').onclick = () => { pool = pool.concat(svar); svar = []; rita(); };
      kontr.onclick = () => {
        const ratt = svar.join('|') === sk.ord.join('|');
        if (ratt) poang++;
        svarEl.classList.add(ratt ? 'ratt' : 'fel');
        svarEl.querySelectorAll('button').forEach(b => b.disabled = true);
        yta.querySelector('.ovkort .rad').hidden = true;
        document.getElementById('svar').innerHTML = `<p><strong>${ratt ? L.ratt : T2.rattSvar}</strong>${ratt ? '' : ` <span lang="en">${sk.ord.map(esc).join(' › ')}</span>`}</p>
          <div class="rad"><button class="knapp" id="nasta">${L.nasta} →</button></div>`;
        const n = document.getElementById('nasta'); n.focus();
        n.onclick = () => { i++; i < skalor.length ? visa() : resultat(T3.gradera, poang, skalor.length, gradera); };
      };
    }
    visa();
  }

  // Minimala par: vilket ord hör du? Nivå 1 enstaka ord, nivå 2 ordet i en mening.
  function miniparStart() {
    valj(T2.valjNiva, [T3.minipar1, T3.minipar2].map(esc), i => {
      const niva = i + 1;
      const ov = { namn: T3.minipar + ' · ' + T2.niva + ' ' + niva, fragor: () => blanda(window.MINIPAR || []).slice(0, 10).map(([a, ea, b, eb, men]) => {
        const malA = Math.random() < .5, mal = malA ? a : b;
        const alt = blanda([{ text: ea + ' ' + a, ratt: malA, lang: 'en' }, { text: eb + ' ' + b, ratt: !malA, lang: 'en' }]);
        const sagt = niva === 1 ? mal : men.replace('___', mal);
        return { q: niva === 1 ? T3.horOrd : T3.horMening, tal: sagt, talLang: 'en-GB', alt, efter: niva === 2 ? sagt : '' };
      }) };
      starta(ov);
    });
  }

  const TEXTOVN = [
    { id: 'bygg', namn: T2.bygg, text: T2.byggText, ok: () => !!window.MENINGAR, starta: byggStart },
    { id: 'las', namn: T2.las, text: T2.lasText, ok: () => (window.LASTEXTER || []).length > 0, starta: () => textStart('las') },
    { id: 'hortext', namn: T2.hor, text: T2.horText, ok: () => (window.HORTEXTER || []).length > 0, starta: () => textStart('hor') },
    { id: 'tavla', namn: 'Säg det med ord', text: SV ? 'Dra ord till en rad och bygg det du vill säga. Datorn kan läsa upp det.' : 'Bygg det du vill säga på engelska med färdiga ord. Datorn kan läsa upp det.',
      ok: () => !!window.ORDTAVLA, starta: tavla },
  ];
  const ORDOVN = [
    { id: 'memory', namn: T3.memory, text: T3.memoryText, ok: () => ORD.length >= 6, starta: memory },
    { id: 'motsats', namn: T3.motsats, text: T3.motsatsText, ok: () => (window.MOTSATSORD || []).length >= 4, starta: () => starta({ namn: T3.motsats, fragor: motsatsFragor }) },
    { id: 'gradera', namn: T3.gradera, text: T3.graderaText, ok: () => (window.GRADERA || []).length > 0, starta: gradera },
  ];
  const LJUDOVN = [
    { id: 'minipar', namn: T3.minipar, text: T3.miniparText, ok: () => (window.MINIPAR || []).length > 0, starta: miniparStart },
  ];
  function motsatsFragor() {
    const M = window.MOTSATSORD;
    return blanda(M).slice(0, 10).map(([a, b, sv]) => {
      const vand = Math.random() < .5, fran = vand ? b : a, till = vand ? a : b;
      const andra = blanda(M.filter(x => x[0] !== a).flatMap(x => [x[0], x[1]])).slice(0, 3);
      return { q: T3.motsatsFraga, stor: fran, storLang: 'en', liten: vand ? '' : '🇸🇪 ' + sv,
        alt: blanda([till].concat(andra)).map(x => ({ text: x, ratt: x === till, lang: 'en' })) };
    });
  }

  const lista = document.getElementById('ovlistor'), yta = document.getElementById('ovning');
  if (!lista) return;
  const kort = o => `<li><button data-id="${o.id}"${o.ok() ? '' : ' disabled'}><b>${esc(o.namn)}</b><span>${esc(o.ok() ? o.text : L.behover)}</span></button></li>`;
  // Tio övningar med nivå 1–3 (ovn10.js)
  const FLER = window.SK_FLER ? window.SK_FLER({ esc, blanda, tala, SV, SPR, L, T2, yta, lista, valj, resultat, starta, tillbaka,
    setDra: f => { draFlytta = f; }, resultatHar }) : { ord: [], text: [], lyssna: [] };
  const fyll = (id, ovn) => { const el = document.getElementById(id); if (el) el.innerHTML = ovn.map(kort).join(''); };
  const ALLA = OVNINGAR.concat(ORDOVN, TEXTOVN, LJUDOVN, FLER.ord, FLER.text, FLER.lyssna);
  const omrade = document.body.dataset.omrade;
  if (omrade) {
    // En sida per område (svenska delen): bara de övningar som hör till området
    fyll('ovningar2', omrade.split(',').map(id => ALLA.find(x => x.id === id)).filter(Boolean));
  } else {
    fyll('ovningar', (SV ? [] : OVNINGAR.concat(ORDOVN)).concat(FLER.ord));
    fyll('ovningar2', TEXTOVN.concat(FLER.text));
    fyll('ovningar3', (SV ? [] : LJUDOVN).concat(FLER.lyssna));
  }
  draSlapp(yta);
  // Alltid synlig väg tillbaka till listan medan en övning pågår
  const ovtopp = document.createElement('p');
  ovtopp.className = 'ovtopp'; ovtopp.hidden = true;
  ovtopp.innerHTML = `<button class="tillbakalank" type="button">← ${L.tillbaka}</button>`;
  yta.before(ovtopp);
  ovtopp.querySelector('button').onclick = () => tillbaka();
  lista.addEventListener('click', ev => {
    const b = ev.target.closest('button[data-id]');
    if (!b || b.disabled) return;
    if (!(history.state && history.state.ovning)) history.pushState({ ovning: b.dataset.id }, '');
    ovtopp.hidden = false;
    window.scrollTo(0, ovtopp.offsetTop - 20);
    const o = OVNINGAR.find(x => x.id === b.dataset.id);
    if (o) starta(o); else ALLA.find(x => x.id === b.dataset.id).starta();
  });
  // Webbläsarens bakåtknapp (och bakåt-svep på mobilen) stänger övningen i stället för att lämna sidan
  function stang() { if (window.stoppaLjud) window.stoppaLjud(); else if (window.speechSynthesis) speechSynthesis.cancel(); yta.innerHTML = ''; ovtopp.hidden = true; lista.hidden = false; lista.querySelector('button').focus(); }
  function tillbaka() { if (history.state && history.state.ovning) history.back(); else stang(); }
  window.addEventListener('popstate', () => { if (lista.hidden) stang(); });

  function starta(ov) {
    if (window.stoppaLjud) window.stoppaLjud();
    const fr = ov.fragor();
    let i = 0, poang = 0;
    lista.hidden = true;
    function visa() {
      const f = fr[i];
      yta.innerHTML = `<div class="ovkort"><p class="ovnr">${esc(ov.namn)} · ${L.fraga} ${i + 1} ${L.av} ${fr.length}</p>
        <p class="ovq">${esc(f.q)}</p>
        ${f.stor ? `<p class="stor"${f.storLang ? ` lang="${f.storLang}"` : ''}>${esc(f.stor)}</p>` : ''}
        ${f.liten ? `<p class="liten">${esc(f.liten)}</p>` : ''}
        ${f.ljud || f.tal ? `<p><button class="knapp" id="spelaigen">${L.spela}</button></p>` : ''}
        <div class="alt">${f.alt.map((a, k) => `<button data-k="${k}"${a.lang ? ` lang="${a.lang}"` : ''}>${a.flagga ? `<img class="flagga" src="${upp}flaggor/${a.flagga}.svg" alt=""> ` : ''}${esc(a.text)}</button>`).join('')}</div>
        <div class="svar" id="svar"></div></div>`;
      if (f.tal) {
        const sb = document.getElementById('spelaigen');
        const sag = () => {
          if (!window.speechSynthesis) return;
          speechSynthesis.cancel();
          const r = speechSynthesis.getVoices(), re = new RegExp('^' + f.talLang.replace('-', '[-_]'), 'i');
          const rost = r.find(x => re.test(x.lang)) || r.find(x => /^en/i.test(x.lang));
          const u = new SpeechSynthesisUtterance(f.tal); u.lang = rost ? rost.lang : f.talLang; if (rost) u.voice = rost; u.rate = 0.85;
          speechSynthesis.speak(u);
        };
        sb.onclick = sag; sag();
      }
      if (f.ljud) {
        const sb = document.getElementById('spelaigen');
        sb.onclick = () => window.spelaLjud(f.ljud, sb);
        window.spelaLjud(f.ljud, sb);
      }
      yta.querySelectorAll('.alt button').forEach(b => b.onclick = () => {
        const a = f.alt[+b.dataset.k];
        yta.querySelectorAll('.alt button').forEach(x => { x.disabled = true; if (f.alt[+x.dataset.k].ratt) x.classList.add('ratt'); });
        if (a.ratt) poang++; else b.classList.add('fel');
        if (a.vid) a.vid(a.ratt);
        const facit = f.alt.find(x => x.ratt).text;
        document.getElementById('svar').innerHTML = `<p><strong>${a.ratt ? L.ratt : L.fel + ' ' + esc(facit) + '.'}</strong></p>${f.efter ? `<p class="efter" lang="en">${esc(f.efter)}</p>` : ''}<button class="knapp" id="nasta">${L.nasta} →</button>`;
        const n = document.getElementById('nasta'); n.focus();
        n.onclick = () => { i++; i < fr.length ? visa() : slut(); };
      });
      yta.querySelector('.alt button').focus();
    }
    function slut() {
      const stj = '★'.repeat(Math.round(poang / fr.length * 5)) + '☆'.repeat(5 - Math.round(poang / fr.length * 5));
      yta.innerHTML = `<div class="ovkort"><p class="ovnr">${esc(ov.namn)}</p><p class="stor" aria-hidden="true">${stj}</p><p>${L.resultat(poang, fr.length)}</p>
        <div class="rad"><button class="knapp" id="igen">${L.igen}</button><button class="knapp ljus" id="tillbaka">${L.tillbaka}</button></div></div>`;
      document.getElementById('igen').onclick = () => starta(ov);
      document.getElementById('tillbaka').onclick = tillbaka;
      document.getElementById('igen').focus();
    }
    visa();
  }
})();
