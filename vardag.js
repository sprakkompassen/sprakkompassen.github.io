// Språkkompassen: vardagsengelska. Dialog med uppläsning (brittisk röst), fraser och övningar en i taget.
(function () {
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const blanda = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const tal = window.speechSynthesis;
  function roster() {
    const r = tal ? tal.getVoices() : [];
    const gb = r.filter(x => /^en[-_]GB/i.test(x.lang));
    const alla = gb.length ? gb : r.filter(x => /^en/i.test(x.lang));
    return alla;
  }
  function yttrande(text, rost) {
    const u = new SpeechSynthesisUtterance(text);
    const v = rost || roster()[0];
    u.lang = v ? v.lang : 'en-GB'; if (v) u.voice = v; u.rate = 0.9;
    return u;
  }
  function tala(text) { if (!tal) return; tal.cancel(); tal.speak(yttrande(text)); }
  if (tal) tal.getVoices();
  document.addEventListener('click', ev => { const b = ev.target.closest('.lyssna-en'); if (b) tala(b.dataset.text); });

  // Hela dialogen: två röster om datorn har fler än en
  const dialog = document.getElementById('dialog');
  if (dialog) {
    document.getElementById('spelaalla').onclick = () => {
      if (!tal) return;
      tal.cancel();
      const r = roster();
      const repliker = [...dialog.querySelectorAll('.replik')];
      repliker.forEach((li, i) => {
        const u = yttrande(li.querySelector('.lyssna-en').dataset.text, r[li.classList.contains('t1') && r.length > 1 ? 1 : 0]);
        u.onstart = () => { repliker.forEach(x => x.classList.remove('talar')); li.classList.add('talar'); };
        u.onend = () => { if (i === repliker.length - 1) li.classList.remove('talar'); };
        tal.speak(u);
      });
    };
    document.getElementById('stoppa').onclick = () => { if (tal) tal.cancel(); dialog.querySelectorAll('.talar').forEach(x => x.classList.remove('talar')); };
    document.getElementById('visasv').onchange = ev => dialog.classList.toggle('utan-sv', !ev.target.checked);
  }

  // Övningar
  const yta = document.getElementById('vardagova');
  if (!yta) return;
  const fragor = JSON.parse(yta.dataset.ov);
  const H = JSON.parse(yta.dataset.h);
  function starta() {
    let i = 0, poang = 0;
    const ordning = fragor;
    function visa() {
      const f = ordning[i];
      const alt = blanda(f.alt.map((a, n) => ({ a, r: n === 0 })));
      const lang = f.altlang ? ` lang="${f.altlang}"` : '';
      yta.innerHTML = `<p class="ovnr">${H[5]} ${i + 1} ${H[6]} ${ordning.length}</p>
        ${f.q ? `<p class="ovq"${f.qlang ? ` lang="${f.qlang}"` : ''}>${esc(f.q).replace('___', '<span class="lucka">___</span>')}</p>` : ''}
        ${f.bild ? `<div class="ovbild-ruta">${f.bild}</div>` : ''}
        ${f.emoji ? `<p class="stor emojibild" aria-hidden="true">${f.emoji}</p>` : ''}
        ${f.ljud ? `<p><button class="knapp" id="lyssnaigen">${H[14]}</button></p>` : ''}
        <div class="alt">${alt.map((a, k) => `<button data-k="${k}"${lang}>${esc(a.a)}</button>`).join('')}</div>
        <div class="svar" id="svar" aria-live="polite"></div>`;
      if (f.ljud) { document.getElementById('lyssnaigen').onclick = () => tala(f.ljud); tala(f.ljud); }
      yta.querySelectorAll('.alt button').forEach(b => b.onclick = () => {
        const val = alt[+b.dataset.k];
        yta.querySelectorAll('.alt button').forEach(x => { x.disabled = true; if (alt[+x.dataset.k].r) x.classList.add('ratt'); });
        if (val.r) poang++; else b.classList.add('fel');
        const lucka = yta.querySelector('.lucka');
        if (lucka) { lucka.textContent = f.alt[0]; lucka.classList.add(val.r ? 'ok' : 'nej'); }
        document.getElementById('svar').innerHTML = `<p><strong>${val.r ? H[7] : H[8]}</strong>${val.r ? '' : ` <span${lang}>${esc(f.alt[0])}</span>`}</p>
          <button class="knapp" id="nasta">${H[9]} →</button>`;
        const n = document.getElementById('nasta'); n.focus();
        n.onclick = () => { i++; i < ordning.length ? visa() : slut(); };
      });
    }
    function slut() {
      const s = Math.round(poang / ordning.length * 5);
      const nasta = document.querySelector('.bladdra a:last-child');
      yta.innerHTML = `<p class="stor" aria-hidden="true">${'★'.repeat(s)}${'☆'.repeat(5 - s)}</p><p><strong>${H[10].replace('{r}', poang).replace('{n}', ordning.length)}</strong></p>
        <div class="rad"><button class="knapp" id="gorom">${H[11]}</button>${nasta && !nasta.textContent.startsWith('←') ? `<a class="knapp ljus" href="${nasta.getAttribute('href')}">${H[15]} →</a>` : ''}</div>`;
      document.getElementById('gorom').onclick = starta;
      document.getElementById('gorom').focus();
    }
    visa();
  }
  starta();
})();
