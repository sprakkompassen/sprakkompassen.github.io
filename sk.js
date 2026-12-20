// Språkkompassen: gemensamt. Uppspelning av lärarnas inspelningar (US/UK) och filter i ordbanken.
(function () {
  // Meny-knappen på mobil
  const mk = document.querySelector('.menyknapp'), meny = document.getElementById('meny');
  if (mk && meny) {
    mk.addEventListener('click', () => {
      const opp = mk.getAttribute('aria-expanded') !== 'true';
      mk.setAttribute('aria-expanded', opp); meny.classList.toggle('oppen', opp);
    });
    document.addEventListener('keydown', ev => { if (ev.key === 'Escape' && meny.classList.contains('oppen')) { mk.click(); mk.focus(); } });
  }
  // En enda ljudspelare för hela sidan. Startas alltid av ett klick, så det fungerar i Safari och på Chromebook.
  const spelare = new Audio();
  spelare.preload = 'none';
  let aktiv = null;
  function klar() { if (aktiv) aktiv.classList.remove('spelar'); aktiv = null; }
  spelare.addEventListener('ended', klar);
  spelare.addEventListener('pause', klar);
  spelare.addEventListener('error', () => {
    // Filen gick inte att spela (t.ex. saknas): gör knappen grå.
    if (aktiv) { aktiv.disabled = true; aktiv.title = document.body.dataset.lang === 'en' ? 'Recording coming' : 'Inspelning kommer'; }
    klar();
  });
  // Stoppa allt ljud: inspelningar och uppläsning (talsyntes).
  window.stoppaLjud = function () {
    spelare.pause();
    document.querySelectorAll('audio').forEach(a => a.pause());
    if (window.speechSynthesis) speechSynthesis.cancel();
  };
  // Bara en röst åt gången: när uppläsning startar stannar inspelningen, och tvärtom.
  if (window.speechSynthesis) {
    const tala = speechSynthesis.speak.bind(speechSynthesis);
    speechSynthesis.speak = function (u) { spelare.pause(); document.querySelectorAll('audio').forEach(a => a.pause()); return tala(u); };
  }
  // När man lämnar sidan (länk, bakåt, stänger fliken) tystnar allt.
  window.addEventListener('pagehide', window.stoppaLjud);
  window.addEventListener('beforeunload', window.stoppaLjud);
  document.addEventListener('click', ev => {
    const a = ev.target.closest('a[href]');
    if (a && !a.getAttribute('href').startsWith('#')) window.stoppaLjud();
  }, true);
  window.spelaLjud = function (src, knapp) {
    if (aktiv === knapp && !spelare.paused) { spelare.pause(); return; }
    spelare.pause();
    if (window.speechSynthesis) speechSynthesis.cancel();
    klar();
    aktiv = knapp || null;
    if (aktiv) aktiv.classList.add('spelar');
    spelare.src = src;
    spelare.currentTime = 0;
    const p = spelare.play();
    if (p && p.catch) p.catch(() => {});
  };
  document.addEventListener('click', ev => {
    const b = ev.target.closest('button.ljud[data-src]');
    if (!b || b.disabled) return;
    window.spelaLjud(b.dataset.src, b);
  });

  // Exempelmeningar: läses upp med brittisk röst
  document.addEventListener('click', ev => {
    const b = ev.target.closest('.tala-en');
    if (!b || !window.speechSynthesis) return;
    speechSynthesis.cancel();
    const r = speechSynthesis.getVoices();
    const v = r.find(x => /^en[-_]GB/i.test(x.lang)) || r.find(x => /^en/i.test(x.lang));
    const u = new SpeechSynthesisUtterance(b.dataset.text); u.lang = v ? v.lang : 'en-GB'; if (v) u.voice = v; u.rate = 0.9;
    speechSynthesis.speak(u);
  });
  if (window.speechSynthesis) speechSynthesis.getVoices();

  // Ordbanken: filter och sökning
  const sok = document.getElementById('sokord');
  if (!sok) return;
  // Hur bra kan jag ordet? (1–4, sparas bara i webbläsaren)
  const NYCKEL = 'sk-ordniva';
  const lasNiva = () => { try { return JSON.parse(localStorage.getItem(NYCKEL)) || {}; } catch (e) { return {}; } };
  const en = document.body.dataset.lang === 'en';
  const baraTrana = document.getElementById('baratrana');
  function ritaNiva() {
    const n = lasNiva(), antal = [0, 0, 0, 0, 0];
    document.querySelectorAll('.ordkort').forEach(k => {
      const v = n[k.id] || 0; antal[v]++;
      k.dataset.niva = v;
      k.querySelectorAll('.nivaval button').forEach(b => { const p = +b.dataset.n === v; b.classList.toggle('on', p); b.setAttribute('aria-pressed', p); });
    });
    const s = document.getElementById('nivasumma');
    if (s) s.textContent = (en ? 'My words: ' : 'Mina ord: ') + `✅ ${antal[4]} · 🤔 ${antal[3]} · 👂 ${antal[2]} · ❔ ${antal[1]} · ` + (en ? 'not marked ' : 'inte markerade ') + antal[0];
  }
  document.addEventListener('click', ev => {
    const b = ev.target.closest('.nivaval button');
    if (!b) return;
    const id = b.closest('.ordkort').id, n = lasNiva(), v = +b.dataset.n;
    if (n[id] === v) delete n[id]; else n[id] = v;
    try { localStorage.setItem(NYCKEL, JSON.stringify(n)); } catch (e) {}
    ritaNiva(); if (baraTrana && baraTrana.checked) visa();
  });
  ritaNiva();
  if (baraTrana) baraTrana.addEventListener('change', () => visa());
  let typ = '';
  const norm = s => s.toLowerCase().normalize('NFC').trim();
  function visa() {
    const q = norm(sok.value);
    let antal = 0;
    document.querySelectorAll('.grupp').forEach(g => {
      let synliga = 0;
      g.querySelectorAll('.ordkort').forEach(k => {
        const ok = (!typ || k.dataset.typ === typ) && (!q || k.dataset.sok.includes(q)) && !(baraTrana && baraTrana.checked && k.dataset.niva === '4');
        k.hidden = !ok; if (ok) synliga++;
      });
      g.hidden = !synliga; antal += synliga;
    });
    document.getElementById('inga').hidden = antal > 0;
  }
  sok.addEventListener('input', visa);
  document.querySelectorAll('.filter button').forEach(b => b.addEventListener('click', () => {
    document.querySelectorAll('.filter button').forEach(x => x.classList.toggle('on', x === b));
    typ = b.dataset.typ; visa();
  }));
})();
