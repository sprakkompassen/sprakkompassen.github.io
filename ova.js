// Språkkompassen: övningar med orden i ordbanken (flerval, 10 frågor per omgång).
(function () {
  const ORD = window.ORD || [];
  const en = document.body.dataset.lang === 'en';
  const upp = document.body.dataset.upp || '';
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
    bygg: 'Bygg meningar', byggText: 'Sätt de engelska orden i rätt ordning.',
    las: 'Läsförståelse', lasText: 'Läs en kort text och svara på fyra frågor.',
    hor: 'Hörförståelse', horText: 'Lyssna på en text och svara på fyra frågor.',
    niva: 'Nivå', valjNiva: 'Välj nivå', valjText: 'Välj en text',
    nivaNamn: ['', 'Nivå 1 – korta meningar', 'Nivå 2 – längre meningar', 'Nivå 3 – utmanande meningar'],
    oversatt: 'Bygg meningen på engelska:', kontrollera: 'Kontrollera', angra: 'Börja om', mening: 'Mening',
    lyssna: '▶ Lyssna', langsamt: '🐢 Långsamt', datorrost: 'Datorröst', visaText: 'Visa texten', klar: 'Klart!',
    rattSvar: 'Rätt svar:', fragor: 'Frågor'
  };
  const LARARE = window.LARARE || { uk: 'UK', us: 'US' };
  const flagg = v => `<img class="flagga" src="${upp}flaggor/${v}.svg" alt="">`;
  // Engelsk talsyntes, brittisk röst i första hand
  function tala(text, fart) {
    if (!window.speechSynthesis) return;
    speechSynthesis.cancel();
    const r = speechSynthesis.getVoices();
    const v = r.find(x => /^en[-_]GB/i.test(x.lang)) || r.find(x => /^en/i.test(x.lang));
    (text.match(/[^.!?]+[.!?"]*/g) || [text]).forEach(del => {
      const u = new SpeechSynthesisUtterance(del.trim()); u.lang = v ? v.lang : 'en-GB'; if (v) u.voice = v; u.rate = fart || 0.9;
      speechSynthesis.speak(u);
    });
  }
  if (window.speechSynthesis) speechSynthesis.getVoices();

  function valj(rubrik, alternativ, vid) {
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
      let pool = blanda(ord.map((o, k) => ({ o, k })));
      if (pool.every((p, k) => p.k === k) && ord.length > 1) pool.reverse();
      let svar = [];
      yta.innerHTML = `<div class="ovkort"><p class="ovnr">${esc(namn)} · ${T2.mening} ${i + 1} ${L.av} ${fr.length}</p>
        <p class="ovq">${T2.oversatt}</p><p class="stor mening-sv" lang="sv">${esc(sv)}</p>
        <div class="byggsvar" id="byggsvar" lang="en" aria-label="Ditt svar"></div>
        <div class="byggpool" id="byggpool" lang="en"></div>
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
      document.getElementById('angra').onclick = () => { pool = pool.concat(svar); svar = []; rita(); };
      kontr.onclick = () => {
        const ratt = svar.map(p => p.o).join(' ') === eng;
        if (ratt) poang++;
        svarEl.classList.add(ratt ? 'ratt' : 'fel');
        svarEl.querySelectorAll('button').forEach(b => b.disabled = true);
        document.querySelector('.ovkort .rad').hidden = true;
        document.getElementById('svar').innerHTML = `<p><strong>${ratt ? L.ratt : T2.rattSvar}</strong>${ratt ? '' : ` <span lang="en">${esc(eng)}</span>`}</p>
          <div class="rad"><button class="knapp ljus" id="lyssnam">${T2.lyssna}</button><button class="knapp" id="nasta">${L.nasta} →</button></div>`;
        document.getElementById('lyssnam').onclick = () => tala(eng);
        const n = document.getElementById('nasta'); n.focus();
        n.onclick = () => { i++; i < fr.length ? visa() : resultat(namn, poang, fr.length, () => byggOmgang(niva)); };
      };
    }
    lista.hidden = true;
    visa();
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
    const texter = typ === 'las' ? (window.LASTEXTER || []) : (window.HORTEXTER || []);
    valj(T2.valjText, texter.map(t => `<span class="nivatagg">${T2.niva} ${t.niva}</span> <span lang="en">${esc(t.titel)}</span>`), i => textOvning(typ, texter[i]));
  }
  function textOvning(typ, t) {
    const namn = (typ === 'las' ? T2.las : T2.hor) + ' · ' + t.titel;
    let poang = 0, besvarade = 0;
    const lyssna = typ === 'hor' ? `<div class="rad lyssnarad">
        ${['uk', 'us'].filter(v => t.a && t.a[v]).map(v => `<button class="ljud ${v}" data-src="${upp}${t.a[v]}">${flagg(v)} ${esc(LARARE[v])}</button>`).join('')}
        ${t.a && (t.a.uk || t.a.us) ? '' : `<button class="knapp" id="tts">${T2.lyssna}</button><button class="knapp ljus" id="tts-l">${T2.langsamt}</button><span class="liten">${flagg('uk')} ${T2.datorrost}</span>`}
      </div>` : '';
    const textHtml = `<div class="lastext" lang="en" id="lastext"${typ === 'hor' ? ' hidden' : ''}><h3>${esc(t.titel)}</h3><p>${esc(t.text)}</p></div>`;
    yta.innerHTML = `<div class="ovkort bred"><p class="ovnr">${esc(namn)} · ${T2.niva} ${t.niva}</p>${lyssna}${textHtml}
      <h3 class="fragrubrik">${T2.fragor}</h3>
      ${t.fragor.map(([q, alt], k) => {
        const blandat = blanda(alt.map((a, n) => ({ a, ratt: n === 0 })));
        return `<div class="textfraga" data-k="${k}"><p class="ovq" lang="en">${k + 1}. ${esc(q)}</p><div class="alt">${blandat.map(x =>
          `<button lang="en" data-r="${x.ratt ? 1 : 0}">${esc(x.a)}</button>`).join('')}</div></div>`;
      }).join('')}
      <div class="svar" id="svar"></div></div>`;
    if (typ === 'hor') {
      const b1 = document.getElementById('tts'), b2 = document.getElementById('tts-l');
      if (b1) { b1.onclick = () => tala(t.text, 0.9); b2.onclick = () => tala(t.text, 0.65); }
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

  const TEXTOVN = [
    { id: 'bygg', namn: T2.bygg, text: T2.byggText, ok: () => !!window.MENINGAR, starta: byggStart },
    { id: 'las', namn: T2.las, text: T2.lasText, ok: () => (window.LASTEXTER || []).length > 0, starta: () => textStart('las') },
    { id: 'hortext', namn: T2.hor, text: T2.horText, ok: () => (window.HORTEXTER || []).length > 0, starta: () => textStart('hor') },
  ];

  const lista = document.getElementById('ovlistor'), yta = document.getElementById('ovning');
  if (!lista) return;
  const kort = o => `<li><button data-id="${o.id}"${o.ok() ? '' : ' disabled'}><b>${esc(o.namn)}</b><span>${esc(o.ok() ? o.text : L.behover)}</span></button></li>`;
  document.getElementById('ovningar').innerHTML = OVNINGAR.map(kort).join('');
  document.getElementById('ovningar2').innerHTML = TEXTOVN.map(kort).join('');
  lista.addEventListener('click', ev => {
    const b = ev.target.closest('button[data-id]');
    if (!b || b.disabled) return;
    const o = OVNINGAR.find(x => x.id === b.dataset.id);
    if (o) starta(o); else TEXTOVN.find(x => x.id === b.dataset.id).starta();
  });
  function tillbaka() { if (window.speechSynthesis) speechSynthesis.cancel(); yta.innerHTML = ''; lista.hidden = false; lista.querySelector('button').focus(); }

  function starta(ov) {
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
        const facit = f.alt.find(x => x.ratt).text;
        document.getElementById('svar').innerHTML = `<p><strong>${a.ratt ? L.ratt : L.fel + ' ' + esc(facit) + '.'}</strong></p><button class="knapp" id="nasta">${L.nasta} →</button>`;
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
