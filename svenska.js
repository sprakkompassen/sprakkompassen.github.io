// Språkkompassen – Dagens känsla, Skrivstudio och Min inspelning. Allt stannar på elevens dator.
(function () {
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const el = (tag, cls, txt) => { const x = document.createElement(tag); if (cls) x.className = cls; if (txt != null) x.textContent = txt; return x; };

  // ---------- Dagens känsla ----------
  const kanslor = $('.kanslor');
  if (kanslor) {
    let vald = null;
    const visa = $('#visakansla'), text = $('#kanslatext'), storvy = $('#storvy');
    $$('.kansla').forEach(b => b.addEventListener('click', () => {
      $$('.kansla').forEach(x => { x.classList.remove('vald'); x.setAttribute('aria-pressed', 'false'); });
      b.classList.add('vald'); b.setAttribute('aria-pressed', 'true'); vald = b; visa.disabled = false;
    }));
    $$('.behov').forEach(b => { b.classList.add('fras'); b.setAttribute('aria-pressed', 'false');
      b.addEventListener('click', () => { const p = b.classList.toggle('vald'); b.setAttribute('aria-pressed', p); }); });
    visa.addEventListener('click', () => {
      if (!vald) return;
      $('#storemoji').textContent = vald.dataset.emoji;
      const rader = [vald.dataset.namn];
      $$('.behov.vald').forEach(b => rader.push(b.textContent));
      if (text.value.trim()) rader.push(text.value.trim());
      $('#stortext').textContent = rader.join('\n');
      storvy.hidden = false; $('#stang').focus();
    });
    const stang = () => { storvy.hidden = true; visa.focus(); };
    $('#stang').addEventListener('click', stang);
    document.addEventListener('keydown', ev => { if (ev.key === 'Escape' && !storvy.hidden) stang(); });
    $('#rensakansla').addEventListener('click', () => {
      vald = null; visa.disabled = true; text.value = '';
      $$('.kansla, .behov').forEach(x => { x.classList.remove('vald'); x.setAttribute('aria-pressed', 'false'); });
    });
  }

  // ---------- Skrivstudio ----------
  const ruta = $('#uppgift');
  if (ruta) {
    const en = ruta.dataset.en === '1';
    const T = en ? { alla: '← All tasks', las: '🔊 Read aloud', klar: 'Done ⭐', rensa: 'Clear', ord: 'Words you can use', start: 'Sentence starters',
                     antal: n => n + (n === 1 ? ' word' : ' words'), stj: n => n ? '⭐ ' + n + ' finished task' + (n === 1 ? '' : 's') : '', ny: 'Well done! ⭐', saker: 'Are you sure you want to clear the text?', skriv: 'Write here …' }
                 : { alla: '← Alla uppgifter', las: '🔊 Läs upp', klar: 'Klar ⭐', rensa: 'Rensa', ord: 'Ord du kan använda', start: 'Meningsstartare',
                     antal: n => n + ' ord', stj: n => n ? '⭐ ' + n + (n === 1 ? ' klar uppgift' : ' klara uppgifter') : '', ny: 'Bra jobbat! ⭐', saker: 'Vill du verkligen rensa texten?', skriv: 'Skriv här …' };
    const uppg = JSON.parse(ruta.dataset.uppgifter);
    const lista = $('#uppgifter');
    const NYCKEL = 'sk-skrivstudio';
    const las = () => { try { return JSON.parse(localStorage.getItem(NYCKEL)) || { text: {}, klar: {} }; } catch (e) { return { text: {}, klar: {} }; } };
    const spara = d => { try { localStorage.setItem(NYCKEL, JSON.stringify(d)); } catch (e) {} };
    const visaStjarnor = () => {
      const d = las(); const n = Object.keys(d.klar).length;
      $('#stjarnor').textContent = T.stj(n);
      $$('.stjarna').forEach(s => { s.textContent = d.klar[s.dataset.id] ? '⭐' : ''; });
    };
    const tal = window.speechSynthesis;
    const svRost = () => {
      if (!tal) return null;
      const r = tal.getVoices().filter(v => /^sv/i.test(v.lang));
      return r.find(v => /sofie|hedvig|alva|klara|google svenska/i.test(v.name)) || r[0] || null;
    };
    if (tal) tal.getVoices();

    const oppna = u => {
      lista.hidden = true; $('#stjarnor').hidden = true; ruta.innerHTML = '';
      const kort = el('section', 'ovkort bred skrivkort'); kort.lang = 'sv';
      const tillbaka = el('button', 'knapp ljus', T.alla); tillbaka.lang = en ? 'en' : 'sv';
      tillbaka.addEventListener('click', stang);
      const h = el('h2'); h.append(el('span', 'lekemo', u.emoji), ' ', u.namn);
      kort.append(tillbaka, h, el('p', 'uppgifttext', u.text));
      if (u.citat) kort.append(el('blockquote', 'citat', u.citat));
      else if (u.id === 'bild') kort.append(el('p', 'bildemoji', '☀️🌊🏖️⛱️🐚'));
      const txt = el('textarea'); txt.rows = 7; txt.placeholder = T.skriv; txt.setAttribute('aria-label', u.namn);
      const sätt = s => {
        const a = txt.selectionStart, b = txt.selectionEnd, v = txt.value;
        const fore = v.slice(0, a), mell = fore && !/\s$/.test(fore) ? ' ' : '';
        const ny = s.replace(/ …$/, ' ');
        txt.value = fore + mell + ny + v.slice(b);
        const pos = (fore + mell + ny).length; txt.focus(); txt.setSelectionRange(pos, pos); txt.dispatchEvent(new Event('input'));
      };
      const grupp = (rubrik, ord, cls) => {
        const d = el('div', 'stod'); d.append(el('h3', null, rubrik)); d.firstChild.lang = en ? 'en' : 'sv';
        const ul = el('ul', 'fraser ' + cls);
        ord.forEach(o => { const li = el('li'), b = el('button', 'fras', o); b.addEventListener('click', () => sätt(o)); li.append(b); ul.append(li); });
        d.append(ul); return d;
      };
      kort.append(grupp(T.ord, u.ord, 'ordchips'), grupp(T.start, u.start, 'startare'), txt);
      const raknare = el('p', 'liten', ''); raknare.setAttribute('aria-live', 'polite');
      const rad = el('div', 'rad');
      const bLas = el('button', 'knapp', T.las), bKlar = el('button', 'knapp stor-knapp', T.klar), bRensa = el('button', 'knapp ljus', T.rensa);
      [bLas, bKlar, bRensa].forEach(b => { b.lang = en ? 'en' : 'sv'; rad.append(b); });
      const svar = el('p', 'skrivsvar', ''); svar.setAttribute('aria-live', 'polite');
      kort.append(raknare, rad, svar);
      ruta.append(kort);

      const d0 = las(); txt.value = d0.text[u.id] || '';
      const uppdatera = () => {
        const n = (txt.value.match(/[\p{L}\p{N}]+/gu) || []).length;
        raknare.textContent = T.antal(n);
        const d = las(); if (txt.value) d.text[u.id] = txt.value; else delete d.text[u.id]; spara(d);
      };
      txt.addEventListener('input', uppdatera); uppdatera();
      if (!tal) bLas.hidden = true;
      bLas.addEventListener('click', () => {
        if (!txt.value.trim()) return;
        tal.cancel(); const yt = new SpeechSynthesisUtterance(txt.value); yt.lang = 'sv-SE';
        const v = svRost(); if (v) yt.voice = v; yt.rate = 0.95; tal.speak(yt);
      });
      bKlar.addEventListener('click', () => {
        if (!txt.value.trim()) { txt.focus(); return; }
        const d = las(); d.klar[u.id] = 1; spara(d); svar.textContent = T.ny; visaStjarnor();
      });
      bRensa.addEventListener('click', () => {
        if (txt.value && !confirm(T.saker)) return;
        txt.value = ''; uppdatera(); svar.textContent = ''; txt.focus();
      });
      h.tabIndex = -1; h.focus();
    };
    const stang = () => {
      if (tal) tal.cancel();
      ruta.innerHTML = ''; lista.hidden = false; $('#stjarnor').hidden = false; visaStjarnor();
      const f = $('.uppgiftval'); if (f) f.focus();
    };
    $$('.uppgiftval').forEach(b => b.addEventListener('click', () => oppna(uppg.find(u => u.id === b.dataset.id))));
    visaStjarnor();
  }

  // ---------- Min inspelning ----------
  const ins = $('.inspelning');
  if (ins) {
    const L = JSON.parse(ins.dataset.t);
    const spela = $('#spelain'), stopp = $('#stoppain'), status = $('#inspelstatus'), lista = $('#inspelningar');
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia || !window.MediaRecorder) {
      spela.disabled = true; status.textContent = L[5];
    }
    let rec = null, strom = null, bitar = [], nr = 0;
    spela.addEventListener('click', async () => {
      try { strom = await navigator.mediaDevices.getUserMedia({ audio: true }); }
      catch (e) { status.textContent = L[6]; return; }
      bitar = []; rec = new MediaRecorder(strom);
      rec.ondataavailable = ev => { if (ev.data && ev.data.size) bitar.push(ev.data); };
      rec.onstop = () => {
        strom.getTracks().forEach(tr => tr.stop());
        const blob = new Blob(bitar, { type: rec.mimeType || 'audio/webm' });
        const url = URL.createObjectURL(blob);
        const rad = el('div', 'inspelad'); nr += 1;
        const etikett = el('span', 'liten', '#' + nr);
        const ljud = el('audio'); ljud.controls = true; ljud.src = url;
        const tabort = el('button', 'knapp ljus', L[2]);
        tabort.addEventListener('click', () => { URL.revokeObjectURL(url); rad.remove(); spela.focus(); });
        rad.append(etikett, ljud, tabort); lista.prepend(rad);
        status.textContent = ''; spela.hidden = false; stopp.hidden = true; spela.focus();
      };
      rec.start(); status.textContent = L[7]; spela.hidden = true; stopp.hidden = false; stopp.focus();
    });
    stopp.addEventListener('click', () => { if (rec && rec.state !== 'inactive') rec.stop(); });
  }
})();
