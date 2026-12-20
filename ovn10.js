// Språkkompassen: tio övningar med nivå 1–3, i både svenska och engelska delen (2026-12-20).
// Laddas före ova.js. ova.js anropar window.SK_FLER(api) och lägger övningarna i sina listor.
// Innehållet finns i window.UPP (från _kalla/uppgifter.py). Nivå 1 har mest stöd, nivå 3 är en utmaning.
window.SK_FLER = function (A) {
  const U = window.UPP;
  if (!U) return { ord: [], text: [], lyssna: [] };
  const { esc, blanda, tala, SV, SPR } = A;
  const $ = id => document.getElementById(id);
  const T = SV ? {
    bild: 'Bild och ord', ok: 'Kontrollera', nasta: 'Nästa', ratt: 'Rätt!', av: 'av', uppgift: 'Uppgift', sant: 'Sant', falskt: 'Falskt',
    tryck: 'Tryck', forst: (a, b) => `Tryck först på ${a} och sedan på ${b}.`, pa: a => `Tryck på ${a}.`,
    hor: '🔊 Lyssna igen', visaT: '📝 Visa texten', dolj: 'Dölj texten', lasupp: '🔊 Läs upp', stort: '⛶ Visa stort', kopiera: '📋 Kopiera', kopierad: 'Kopierat!',
    stang: 'Stäng', borjaom: 'Börja om', rattsvar: 'Rätt svar:', inte: 'Det passar inte riktigt. Försök igen!', du: 'Du', valjText: 'Välj en text',
    valjDialog: 'Välj ett samtal', valjTema: 'Välj en bild att skriva om', las: '📖 Läs', lyssna: '🎧 Lyssna', bra: 'Bra jobbat! Du har skrivit en hel berättelse. ⭐'
  } : {
    bild: 'Picture and word', ok: 'Check', nasta: 'Next', ratt: 'Correct!', av: 'of', uppgift: 'Task', sant: 'True', falskt: 'False',
    tryck: 'Press', forst: (a, b) => `First press ${a}, then press ${b}.`, pa: a => `Press ${a}.`,
    hor: '🔊 Listen again', visaT: '📝 Show the text', dolj: 'Hide the text', lasupp: '🔊 Read aloud', stort: '⛶ Show large', kopiera: '📋 Copy', kopierad: 'Copied!',
    stang: 'Close', borjaom: 'Start over', rattsvar: 'Correct answer:', inte: 'That does not quite fit. Try again!', du: 'You', valjText: 'Choose a text',
    valjDialog: 'Choose a conversation', valjTema: 'Choose a picture to write about', las: '📖 Read', lyssna: '🎧 Listen', bra: 'Well done! You have written a whole story. ⭐'
  };
  // Svenska instruktioner i båda delarna (sajtens gränssnitt är på svenska)
  const I = {
    nivaer: ['Nivå 1 – lättast, med bildstöd', 'Nivå 2 – lite svårare', 'Nivå 3 – utmaning'],
    valjNiva: 'Välj nivå', tryckVal: 'Dra ett ord till rätt plats. Du kan också trycka på ordet och sedan på platsen.',
    sant: 'Läs eller lyssna. Är påståendet sant eller falskt?'
  };
  const bricka = (t, n, cls) => `<button class="bricka${cls ? ' ' + cls : ''}" data-n="${n}" lang="${SPR}">${esc(t)}</button>`;
  const knapp = (id, t, ljus) => `<button class="knapp${ljus ? ' ljus' : ''}" id="${id}">${t}</button>`;
  const norm = s => s.toLowerCase().replace(/[.!?,]/g, '').replace(/\s+/g, ' ').trim();
  function nivaVal(start) { A.valj(I.valjNiva, I.nivaer.map(esc), i => start(i + 1)); }

  // Kör flera uppgifter i rad och visa resultatet till sist
  function serie(namn, uppg, kor, igen) {
    let i = 0, p = 0, n = 0;
    A.lista.hidden = true;
    (function nasta() {
      if (i >= uppg.length) return A.resultat(namn, p, n, igen);
      kor(uppg[i], `${namn} · ${T.uppgift} ${i + 1} ${T.av} ${uppg.length}`, (pp, nn) => { p += pp; n += nn; i++; nasta(); });
    })();
  }
  function nastaKnapp(svarEl, html, klar) {
    svarEl.innerHTML = `${html}<div class="rad">${knapp('nasta10', T.nasta + ' →')}</div>`;
    const b = $('nasta10'); b.focus(); b.onclick = klar;
  }

  // ---------- Placera ord i fack (bild och ord, lucktext, ordkarta) ----------
  // mal: [{fore, kap, ratt:[ord], klass}], ord: alla brickor (även extra), slut: html efter sista facket
  function placera({ rubrik, fraga, topp, mal, ord, slut, layout, klar, fel }) {
    const fack = mal.map(() => []);
    let pool = blanda(ord), vald = null;
    A.yta.innerHTML = `<div class="ovkort bred"><p class="ovnr">${esc(rubrik)}</p><p class="ovq">${fraga}</p>${topp || ''}
      <div class="placera ${layout}" lang="${SPR}" id="placera"></div>
      <div class="byggpool" data-zon="pool" id="pool10"></div><p class="liten drahjalp">${I.tryckVal}</p>
      <div class="rad" id="rad10">${knapp('kontr10', T.ok)}${knapp('om10', T.borjaom, 1)}</div><div class="svar" id="svar10"></div></div>`;
    const yta = $('placera'), poolEl = $('pool10'), kontr = $('kontr10');
    const lista = z => z === 'pool' ? pool : fack[+z.slice(1)];
    function lagg(fz, fn, tz, ti) {
      if (fz === tz && fz !== 'pool' && lista(fz).length === 1) return;
      const fran = lista(fz), till = lista(tz), [x] = fran.splice(fn, 1);
      till.splice(ti === undefined ? till.length : ti, 0, x);
      if (tz !== 'pool') { const k = mal[+tz.slice(1)].kap; while (till.length > k) pool.push(till.splice(till.indexOf(x) === 0 ? 1 : 0, 1)[0]); }
      vald = null; rita();
    }
    function rita() {
      yta.innerHTML = mal.map((m, i) => `${m.fore || ''}<span class="fack${m.klass ? ' ' + m.klass : ''}" data-zon="f${i}" tabindex="0" role="button" aria-label="Plats ${i + 1}">${fack[i].map((o, n) => bricka(o, n)).join('') || '<span class="tomt">…</span>'}</span>${m.efter || ''}`).join('') + (slut || '');
      poolEl.innerHTML = pool.map((o, n) => bricka(o, n, n === vald ? 'vald' : '')).join('');
      kontr.disabled = fack.some((f, i) => f.length < mal[i].kap);
      poolEl.querySelectorAll('.bricka').forEach(b => b.onclick = () => {
        const n = +b.dataset.n;
        if (mal.length === 1) return lagg('pool', n, 'f0');
        vald = vald === n ? null : n; rita();
        if (vald !== null) yta.querySelector('.fack').focus();
      });
      yta.querySelectorAll('.fack').forEach(f => {
        f.querySelectorAll('.bricka').forEach(b => b.onclick = ev => { ev.stopPropagation(); lagg(f.dataset.zon, +b.dataset.n, 'pool'); });
        const sätt = () => { if (vald !== null) lagg('pool', vald, f.dataset.zon); };
        f.onclick = sätt;
        f.onkeydown = ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); sätt(); } };
      });
    }
    A.setDra(lagg);
    rita();
    $('om10').onclick = () => { fack.forEach(f => { pool.push(...f); f.length = 0; }); vald = null; rita(); };
    kontr.onclick = () => {
      let p = 0;
      yta.querySelectorAll('.fack').forEach((f, i) => {
        const ok = fack[i].slice().sort().join('|') === mal[i].ratt.slice().sort().join('|');
        if (ok) p++; else if (fel) fel(mal[i], fack[i]);
        f.classList.add(ok ? 'ratt' : 'fel');
        if (!ok) f.insertAdjacentHTML('beforeend', `<small class="facit">${mal[i].ratt.map(esc).join(', ')}</small>`);
      });
      yta.querySelectorAll('button').forEach(b => b.disabled = true);
      poolEl.hidden = true; $('rad10').hidden = true; A.setDra(null);
      yta.querySelectorAll('.fack').forEach(f => { f.onclick = null; f.removeAttribute('tabindex'); });
      nastaKnapp($('svar10'), `<p><strong>${p === mal.length ? T.ratt : `${p} ${T.av} ${mal.length} ${SV ? 'rätt' : 'right'}.`}</strong></p>`, () => klar(p, mal.length));
    };
  }

  // 1 Bild och ord
  function bildOchOrd(niva) {
    const antal = [0, 4, 6, 6][niva], rundor = 3, alla = U.bild[niva];
    const uppg = Array.from({ length: rundor }, () => blanda(alla).slice(0, antal + (niva === 3 ? 2 : 0)));
    serie(T.bild, uppg, (val, rubrik, klar) => {
      const par = val.slice(0, antal);
      placera({ rubrik, fraga: SV ? 'Dra rätt ord till varje bild.' : 'Dra rätt engelska ord till varje bild.', layout: 'bild',
        mal: par.map(([e, o]) => ({ fore: `<span class="bildkort"><span class="bildemo" aria-hidden="true">${e}</span>`, efter: '</span>', kap: 1, ratt: [o] })),
        ord: val.map(([, o]) => o), klar, fel: m => ordburkFel(m.ratt[0]) });
    }, () => bildOchOrd(niva));
  }

  // 2 Lucktext
  function lucktext(niva) {
    serie(SV ? 'Lucktext' : 'Lucktext på engelska', blanda(U.lucka[niva]), (t, rubrik, klar) => {
      const delar = t.text.split(/\[([^\]]+)\]/);
      const mal = [], ord = [];
      for (let i = 1; i < delar.length; i += 2) { mal.push({ fore: esc(delar[i - 1]), kap: 1, ratt: [delar[i]], klass: 'lucka' }); ord.push(delar[i]); }
      placera({ rubrik, fraga: 'Dra orden till rätt lucka i texten.' + (t.extra ? ' Några ord blir över.' : ''), layout: 'lucktext',
        topp: t.e ? `<p class="stor" aria-hidden="true">${t.e}</p>` : '', mal, ord: ord.concat(t.extra || []), slut: esc(delar[delar.length - 1]), klar });
    }, () => lucktext(niva));
  }

  // 6 Ordkarta
  function ordkarta(niva) {
    serie('Ordkarta', blanda(U.ordkarta[niva]), (t, rubrik, klar) => {
      placera({ rubrik, fraga: `Tema: <b lang="${SPR}">${esc(t.tema)}</b>. Dra varje ord till rätt grupp.`, layout: 'grupper',
        mal: t.grupper.map(([g, ord]) => ({ fore: `<span class="gruppkort"><b lang="${SPR}">${esc(g)}</b>`, efter: '</span>', kap: ord.length, ratt: ord })),
        ord: t.grupper.flatMap(([, o]) => o), klar });
    }, () => ordkarta(niva));
  }

  // ---------- Ordna: dra delarna i rätt ordning (sätt i ordning, bygg en fråga) ----------
  function ordna({ rubrik, fraga, topp, delar, block, klar }) {
    let pool = blanda(delar.map((o, k) => ({ o, k })));
    if (pool.every((p, k) => p.k === k)) pool.reverse();
    let svar = [];
    A.yta.innerHTML = `<div class="ovkort bred"><p class="ovnr">${esc(rubrik)}</p><p class="ovq">${fraga}</p>${topp || ''}
      <div class="byggsvar${block ? ' block' : ''}" data-zon="svar" id="svar11" lang="${SPR}"></div>
      <div class="byggpool${block ? ' block' : ''}" data-zon="pool" id="pool11" lang="${SPR}"></div><p class="liten drahjalp">${I.tryckVal.split('.')[0]}. Du kan dra för att byta plats.</p>
      <div class="rad" id="rad11">${knapp('kontr11', T.ok)}${knapp('om11', T.borjaom, 1)}</div><div class="svar" id="svarr11"></div></div>`;
    const svarEl = $('svar11'), poolEl = $('pool11'), kontr = $('kontr11');
    function rita() {
      svarEl.innerHTML = svar.map((p, n) => (block ? `<span class="nr" aria-hidden="true">${n + 1}</span>` : '') + bricka(p.o, n)).join('') || '<span class="tomt">…</span>';
      poolEl.innerHTML = pool.map((p, n) => bricka(p.o, n)).join('');
      kontr.disabled = pool.length > 0;
      svarEl.querySelectorAll('.bricka').forEach(b => b.onclick = () => { pool.push(svar.splice(+b.dataset.n, 1)[0]); rita(); });
      poolEl.querySelectorAll('.bricka').forEach(b => b.onclick = () => { svar.push(pool.splice(+b.dataset.n, 1)[0]); rita(); (poolEl.querySelector('.bricka') || kontr).focus(); });
    }
    A.setDra((fz, fn, tz, ti) => { const f = fz === 'svar' ? svar : pool, t = tz === 'svar' ? svar : pool; t.splice(ti, 0, f.splice(fn, 1)[0]); rita(); });
    rita();
    $('om11').onclick = () => { pool = pool.concat(svar); svar = []; rita(); };
    kontr.onclick = () => {
      const ok = svar.every((p, k) => p.o === delar[k]);
      svarEl.classList.add(ok ? 'ratt' : 'fel');
      svarEl.querySelectorAll('button').forEach(b => b.disabled = true);
      $('rad11').hidden = true; A.setDra(null);
      nastaKnapp($('svarr11'), `<p><strong>${ok ? T.ratt : T.rattsvar}</strong></p>${ok ? '' : `<ol class="facitlista" lang="${SPR}">${delar.map(d => `<li>${esc(d)}</li>`).join('')}</ol>`}`, () => klar(ok ? 1 : 0, 1));
    };
  }

  // 4 Sätt i ordning
  function ordning(niva) {
    serie('Sätt i ordning', blanda(U.ordning[niva]), (t, rubrik, klar) => ordna({ rubrik: rubrik + ' · ' + t.namn,
      fraga: 'Vad händer först, sedan och sist? Dra stegen i rätt ordning.', delar: t.steg, block: true, klar }), () => ordning(niva));
  }

  // 9 Ställ en fråga
  function stallFraga(niva) {
    const namn = 'Ställ en fråga';
    if (niva < 3) {
      const ordlista = U.frageord[niva];
      return A.starta({ namn, fragor: () => blanda(U.fraga[niva]).slice(0, 8).map(([svar, fraga, ord]) => {
        const andra = blanda(ordlista.filter(x => x !== ord)).slice(0, 3);
        return { q: 'Vilket frågeord passar? Titta på svaret.', stor: '___ ' + fraga.slice(ord.length).trim(), storLang: SPR, liten: '💬 ' + svar,
          alt: blanda([ord].concat(andra)).map(x => ({ text: x, ratt: x === ord, lang: SPR })) };
      }) });
    }
    serie(namn, blanda(U.fraga[3]).slice(0, 5), ([svar, fraga], rubrik, klar) => ordna({ rubrik,
      fraga: 'Här är svaret. Bygg frågan som passar.', topp: `<p class="stor svarbubbla" lang="${SPR}">💬 ${esc(svar)}</p>`, delar: fraga.split(' '), klar }), () => stallFraga(3));
  }

  // 3 Sant eller falskt
  function textMedSant() {
    const t = [];
    (window.LASTEXTER || []).forEach(x => U.sant[x.id] && t.push(Object.assign({ typ: 'las' }, x)));
    (window.HORTEXTER || []).forEach(x => U.sant[x.id] && t.push(Object.assign({ typ: 'hor' }, x)));
    return t.sort((a, b) => a.niva - b.niva);
  }
  function santFalskt() {
    const texter = textMedSant();
    A.valj(T.valjText, texter.map(t => `<span class="nivatagg">Nivå ${t.niva}</span> ${t.typ === 'las' ? T.las : T.lyssna} · <span lang="${SPR}">${esc(t.titel)}</span>`), i => {
      const t = texter[i], pst = blanda(U.sant[t.id]);
      let svarat = 0, p = 0;
      const ljud = t.typ === 'hor' ? (t.a && Object.keys(t.a).length
        ? Object.keys(t.a).map(v => `<button class="ljud ${v}" data-src="${document.body.dataset.upp || ''}${t.a[v]}">▶ ${SV ? 'Lyssna' : (window.LARARE || {})[v] || 'Listen'}</button>`).join('')
        : knapp('tts12', SV ? '▶ Lyssna' : '▶ Listen') + knapp('ttsl12', SV ? '🐢 Långsamt' : '🐢 Slowly', 1)) + knapp('visa12', T.visaT, 1) : '';
      A.yta.innerHTML = `<div class="ovkort bred"><p class="ovnr">Sant eller falskt · ${esc(t.titel)} · Nivå ${t.niva}</p><p class="ovq">${I.sant}</p>
        ${ljud ? `<div class="rad lyssnarad">${ljud}</div>` : ''}
        <div class="lastext" lang="${SPR}" id="text12"${t.typ === 'hor' ? ' hidden' : ''}><h3>${esc(t.titel)}</h3><p>${esc(t.text)}</p></div>
        <ul class="sflista">${pst.map(([s], k) => `<li data-k="${k}"><span lang="${SPR}">${esc(s)}</span><span class="sfknappar"><button data-v="1">✔ ${T.sant}</button><button data-v="0">✘ ${T.falskt}</button></span></li>`).join('')}</ul>
        <div class="svar" id="svar12"></div></div>`;
      A.lista.hidden = true;
      const b1 = $('tts12'); if (b1) { b1.onclick = () => tala(t.text, 0.9); $('ttsl12').onclick = () => tala(t.text, 0.65); }
      const vt = $('visa12'); if (vt) vt.onclick = () => { const x = $('text12'); x.hidden = !x.hidden; vt.textContent = x.hidden ? T.visaT : T.dolj; };
      A.yta.querySelectorAll('.sflista li').forEach(li => li.querySelectorAll('button').forEach(b => b.onclick = () => {
        const facit = pst[+li.dataset.k][1], ok = (b.dataset.v === '1') === facit;
        li.querySelectorAll('button').forEach(x => { x.disabled = true; if ((x.dataset.v === '1') === facit) x.classList.add('ratt'); });
        if (!ok) b.classList.add('fel'); else p++;
        if (++svarat === pst.length) A.resultatHar($('svar12'), p, pst.length, santFalskt);
      }));
      (A.yta.querySelector('.lyssnarad button') || A.yta.querySelector('.sflista button')).focus();
    });
  }

  // 5 Lyssna och gör
  function lyssnaGor(niva) {
    const saker = U.saker, antal = [0, 6, 8, 9][niva];
    const uppg = Array.from({ length: 6 }, () => {
      if (niva === 2) {
        const [e, text] = blanda(U.beskriv)[0];
        return { mal: [e], text, rutor: blanda([saker.find(s => s[0] === e)].concat(blanda(saker.filter(s => s[0] !== e)).slice(0, antal - 1))) };
      }
      const val = blanda(saker).slice(0, antal), mal = val.slice(0, niva === 3 ? 2 : 1);
      return { mal: mal.map(s => s[0]), text: niva === 3 ? T.forst(mal[0][1], mal[1][1]) : T.pa(mal[0][1]), rutor: blanda(val) };
    });
    serie('Lyssna och gör', uppg, (u, rubrik, klar) => {
      let steg = 0, fel = 0;
      A.yta.innerHTML = `<div class="ovkort bred"><p class="ovnr">${esc(rubrik)}</p><p class="ovq">Lyssna och gör det som rösten säger.</p>
        <div class="rad">${knapp('hor13', T.hor)}${knapp('visa13', T.visaT, 1)}</div><p class="stor instr" id="text13" lang="${SPR}" hidden>${esc(u.text)}</p>
        <ul class="lgrid">${u.rutor.map(([e, namn]) => `<li><button data-e="${e}" aria-label="${esc(namn)}">${e}</button></li>`).join('')}</ul><div class="svar" id="svar13"></div></div>`;
      const sag = () => tala(u.text, 0.85);
      $('hor13').onclick = sag; sag();
      $('visa13').onclick = () => { $('text13').hidden = false; $('visa13').remove(); };
      A.yta.querySelectorAll('.lgrid button').forEach(b => b.onclick = () => {
        if (b.dataset.e === u.mal[steg]) {
          b.classList.add('ratt'); b.disabled = true; steg++;
          if (steg === u.mal.length) {
            A.yta.querySelectorAll('.lgrid button').forEach(x => x.disabled = true);
            $('text13').hidden = false;
            nastaKnapp($('svar13'), `<p><strong>${fel ? (SV ? 'Klart!' : 'Done!') : T.ratt}</strong></p>`, () => klar(fel ? 0 : 1, 1));
          }
        } else { fel++; b.classList.add('fel'); setTimeout(() => b.classList.remove('fel'), 700); }
      });
    }, () => lyssnaGor(niva));
  }

  // 10 Dialog: välj nästa replik
  function dialog(niva) {
    const d = U.dialog[niva];
    A.valj(T.valjDialog, d.map(x => `<span aria-hidden="true">${x.e}</span> <span lang="${SPR}">${esc(x.namn)}</span>`), i => {
      const dl = d[i];
      let rad = 0, p = 0, n = 0;
      A.lista.hidden = true;
      A.yta.innerHTML = `<div class="ovkort bred"><p class="ovnr">Dialog · ${esc(dl.namn)} · Nivå ${niva}</p><p class="ovq">Läs eller lyssna. Välj det som passar bäst att svara.</p>
        <ol class="chatt" id="chatt" lang="${SPR}"></ol><div class="alt valj" id="val14"></div><div class="svar" id="svar14"></div></div>`;
      const chatt = $('chatt'), val = $('val14');
      const bubbla = (vem, text) => {
        chatt.insertAdjacentHTML('beforeend', `<li class="${vem === 'A' ? 'a' : 'du'}">${vem === 'A' ? `<button class="lyssna-en" aria-label="Lyssna">▶</button>` : ''}<span>${esc(text)}</span></li>`);
        const b = chatt.lastElementChild.querySelector('button'); if (b) b.onclick = () => tala(text, 0.9);
      };
      (function nasta() {
        while (rad < dl.rader.length && dl.rader[rad].length === 2 && dl.rader[rad][0] === 'A') { bubbla('A', dl.rader[rad][1]); tala(dl.rader[rad][1], 0.9); rad++; }
        if (rad >= dl.rader.length) { val.innerHTML = ''; return A.resultatHar($('svar14'), p, n, () => dialog(niva)); }
        const alt = dl.rader[rad], ratt = alt[0];
        let forsta = true; n++;
        val.innerHTML = blanda(alt).map(a => `<button lang="${SPR}">${esc(a)}</button>`).join('');
        val.querySelectorAll('button').forEach(b => b.onclick = () => {
          if (b.textContent === ratt) { if (forsta) p++; bubbla('du', ratt); rad++; $('svar14').innerHTML = ''; nasta(); }
          else { forsta = false; b.classList.add('fel'); b.disabled = true; $('svar14').innerHTML = `<p>${T.inte}</p>`; }
        });
        val.querySelector('button').focus();
      })();
    });
  }

  // 7 Meningsstartare: skriv en berättelse med början, mitt och slut (inga rätt eller fel)
  function startare(niva) {
    const S = U.startare;
    A.valj(T.valjTema, S.teman.map(([e, namn]) => `<span aria-hidden="true">${e}</span> <span lang="${SPR}">${esc(namn)}</span>`), ti => {
      const [e, namn, ordbank] = S.teman[ti];
      const pools = S[niva];
      A.lista.hidden = true;
      A.yta.innerHTML = `<div class="ovkort bred"><p class="ovnr">Meningsstartare · Nivå ${niva}</p>
        <p class="stor" aria-hidden="true">${e}</p><h3 lang="${SPR}">${esc(namn)}</h3>
        <p class="ovq">Skriv en kort berättelse i tre delar. Dra en meningsstartare till rutan, eller tryck på den, och skriv fortsättningen.</p>
        ${niva < 3 ? `<div class="ordbank10"><span class="liten">Ord du kan använda:</span> ${ordbank.map(o => `<button class="ordchip" lang="${SPR}">${esc(o)}</button>`).join('')}</div>` : ''}
        ${S.delar.map((d, i) => `<section class="startdel"><h3>${i + 1}. ${esc(d)}</h3><div class="byggpool" data-zon="p${i}">${pools[i].map((s, n) => bricka(s + ' …', n)).join('')}</div>
          <div data-zon="t${i}" class="skrivzon"><label class="dold" for="st${i}">${esc(d)}</label><textarea id="st${i}" rows="${niva === 1 ? 2 : 3}" lang="${SPR}"></textarea></div></section>`).join('')}
        <div class="rad">${knapp('las15', T.lasupp)}${knapp('stor15', T.stort, 1)}${knapp('kop15', T.kopiera, 1)}</div><div class="svar" id="svar15" aria-live="polite"></div>
        <div class="rad"><button class="knapp ljus" id="tillbaka15">← ${A.L.tillbaka}</button></div></div>
        <div id="storvy" class="storvy" hidden role="dialog" aria-modal="true"><p id="stortext" lang="${SPR}"></p><button class="knapp" id="stang15">${T.stang}</button></div>`;
      const ta = i => $('st' + i);
      let senast = 0;
      const satt = (i, text) => { const t = ta(i); t.value = text + ' ' + t.value.replace(/^\s+/, ''); t.focus(); t.setSelectionRange(t.value.length, t.value.length); kollaKlar(); };
      S.delar.forEach((d, i) => {
        A.yta.querySelectorAll(`[data-zon="p${i}"] .bricka`).forEach(b => b.onclick = () => satt(i, pools[i][+b.dataset.n]));
        ta(i).addEventListener('focus', () => senast = i);
        ta(i).addEventListener('input', kollaKlar);
      });
      A.setDra((fz, fn, tz) => { if (fz[0] === 'p' && tz[0] === 't') satt(+tz.slice(1), pools[+fz.slice(1)][fn]); });
      A.yta.querySelectorAll('.ordchip').forEach(b => b.onclick = () => {
        const t = ta(senast), pos = t.selectionStart ?? t.value.length, fore = t.value.slice(0, pos);
        const ins = (fore && !/\s$/.test(fore) ? ' ' : '') + b.textContent + ' ';
        t.value = fore + ins + t.value.slice(pos); t.focus(); t.setSelectionRange(pos + ins.length, pos + ins.length); kollaKlar();
      });
      const allt = () => S.delar.map((d, i) => ta(i).value.trim()).filter(Boolean).join('\n');
      function kollaKlar() { $('svar15').innerHTML = S.delar.every((d, i) => ta(i).value.trim().split(/\s+/).length >= 3) ? `<p><strong>${T.bra}</strong></p>` : ''; }
      $('las15').onclick = () => { const t = allt(); if (t) tala(t.replace(/\n/g, ' '), 0.9); };
      $('stor15').onclick = () => { const t = allt(); if (!t) return; $('stortext').textContent = t; $('storvy').hidden = false; $('stang15').focus(); };
      $('stang15').onclick = () => { $('storvy').hidden = true; };
      $('kop15').onclick = () => { const t = allt(); if (t && navigator.clipboard) navigator.clipboard.writeText(t).then(() => { $('kop15').textContent = T.kopierad; setTimeout(() => $('kop15').textContent = T.kopiera, 1500); }); };
      $('tillbaka15').onclick = A.tillbaka;
      ta(0).focus();
    });
  }

  // 8 Ordburk: ord du har svårt för kommer tillbaka oftare. Sparas bara i webbläsaren.
  const BURK = 'sk-ordburk-' + SPR;
  const allaOrd = () => [1, 2, 3].flatMap(n => U.bild[n].map(([e, o]) => ({ e, o, n })));
  const lasBurk = () => { try { return JSON.parse(localStorage.getItem(BURK)) || {}; } catch (e) { return {}; } };
  const sparaBurk = b => { try { localStorage.setItem(BURK, JSON.stringify(b)); } catch (e) {} };
  function ordburkFel(ord) { const b = lasBurk(); b[ord] = 0; sparaBurk(b); }
  function ordburk() {
    const b = lasBurk(), ord = allaOrd();
    const lada = o => b[o.o] === undefined ? 1 : b[o.o];
    const kan = ord.filter(o => lada(o) >= 3).length, svara = ord.filter(o => lada(o) === 0).length;
    A.lista.hidden = true;
    A.yta.innerHTML = `<div class="ovkort"><p class="ovnr">Ordburk</p><p class="stor" aria-hidden="true">🫙</p>
      <p>Orden du har svårt för kommer tillbaka oftare. När du har svarat rätt tre gånger i rad hamnar ordet bland de ord du kan.</p>
      <p class="burkstatus"><span>🔴 Svåra ord: <b>${svara}</b></span> <span>🟡 Övar på: <b>${ord.length - kan - svara}</b></span> <span>🟢 Kan: <b>${kan}</b></span></p>
      <div class="alt valj"><button id="burk1">Välj rätt ord <small>(lättare)</small></button><button id="burk2">Skriv ordet <small>(svårare)</small></button></div>
      <div class="rad"><button class="knapp ljus" id="burknoll">Töm burken och börja om</button><button class="knapp ljus" id="tillbaka16">← ${A.L.tillbaka}</button></div></div>`;
    const valjOrd = () => blanda(ord).sort((x, y) => lada(x) - lada(y)).slice(0, 10);
    const svar = (o, ok) => { const bb = lasBurk(); const l = bb[o.o] === undefined ? 1 : bb[o.o]; bb[o.o] = ok ? Math.min(3, l + 1) : 0; sparaBurk(bb); };
    $('burk1').onclick = () => {
      const valda = valjOrd();
      A.starta({ namn: 'Ordburk', fragor: () => valda.map(o => ({ q: SV ? 'Vilket ord passar bilden?' : 'Vilket engelskt ord passar bilden?', stor: o.e,
        alt: blanda([o].concat(blanda(ord.filter(x => x.o !== o.o && x.n === o.n)).slice(0, 3))).map(x => ({ text: x.o, ratt: x.o === o.o, lang: SPR, vid: ok => svar(o, ok) })) })) });
    };
    $('burk2').onclick = () => serie('Ordburk', valjOrd(), (o, rubrik, klar) => {
      A.yta.innerHTML = `<div class="ovkort"><p class="ovnr">${esc(rubrik)}</p><p class="ovq">Skriv ordet${SV ? '' : ' på engelska'}.</p><p class="stor" aria-hidden="true">${o.e}</p>
        <div class="rad"><label class="dold" for="skriv16">Ordet</label><input id="skriv16" class="skrivord" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" lang="${SPR}">
        ${knapp('kontr16', T.ok)}${knapp('tips16', '💡 Tips', 1)}</div><div class="svar" id="svar16"></div></div>`;
      const inp = $('skriv16'); inp.focus();
      $('tips16').onclick = () => { tala(o.o, 0.8); $('svar16').innerHTML = `<p class="liten">${SV ? 'Ordet börjar på' : 'The word starts with'} <b lang="${SPR}">${esc(o.o.replace(/^(en|ett|a|an) /, '')[0])}</b> ${SV ? 'och har' : 'and has'} ${o.o.replace(/^(en|ett|a|an) /, '').length} ${SV ? 'bokstäver' : 'letters'}.</p>`; };
      const kolla = () => {
        const v = norm(inp.value), ratt = norm(o.o), utan = ratt.replace(/^(en|ett|a|an) /, '');
        if (!v) return;
        const ok = v === ratt || v === utan;
        svar(o, ok); inp.disabled = true; $('kontr16').disabled = true; $('tips16').disabled = true;
        nastaKnapp($('svar16'), `<p><strong>${ok ? T.ratt : T.rattsvar}</strong> <span lang="${SPR}">${esc(o.o)}</span></p>`, () => klar(ok ? 1 : 0, 1));
      };
      $('kontr16').onclick = kolla;
      inp.addEventListener('keydown', ev => { if (ev.key === 'Enter') kolla(); });
    }, ordburk);
    $('burknoll').onclick = () => { sparaBurk({}); ordburk(); };
    $('tillbaka16').onclick = A.tillbaka;
    $('burk1').focus();
  }

  const nyNiva = (id, namn, text, f) => ({ id, namn, text, ok: () => true, starta: () => nivaVal(f) });
  return {
    ord: [
      nyNiva('bild10', 'Bild och ord', 'Dra rätt ord till varje bild.', bildOchOrd),
      nyNiva('ordkarta', 'Ordkarta', 'Sortera orden i grupper som hör ihop.', ordkarta),
      nyNiva('lucka', 'Lucktext', 'Dra orden till rätt lucka i en text.', lucktext),
      { id: 'ordburk', namn: 'Ordburk', text: 'Ord du har svårt för kommer tillbaka tills du kan dem.', ok: () => true, starta: ordburk },
    ],
    text: [
      { id: 'sant', namn: 'Sant eller falskt', text: 'Läs eller lyssna på en text och avgör om påståendena stämmer.', ok: () => textMedSant().length > 0, starta: santFalskt },
      nyNiva('ordning', 'Sätt i ordning', 'Dra stegen i en berättelse eller instruktion i rätt ordning.', ordning),
      nyNiva('startare', 'Meningsstartare', 'Skriv en egen berättelse med början, mitt och slut.', startare),
      nyNiva('fraga', 'Ställ en fråga', 'Här är svaret – vilken är frågan?', stallFraga),
      nyNiva('dialog', 'Dialog', 'Välj vad du ska svara i ett vardagssamtal.', dialog),
    ],
    lyssna: [nyNiva('lyssnagor', 'Lyssna och gör', 'Lyssna på en instruktion och tryck på rätt bild.', lyssnaGor)],
  };
};
