// Språkkompassen: grammatiksidor. Uppläsning av exempel (brittisk röst) och en kort övning med fyra alternativ.
(function () {
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const blanda = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  function tala(text) {
    if (!window.speechSynthesis) return;
    speechSynthesis.cancel();
    const r = speechSynthesis.getVoices();
    const v = r.find(x => /^en[-_]GB/i.test(x.lang)) || r.find(x => /^en/i.test(x.lang));
    const u = new SpeechSynthesisUtterance(text); u.lang = v ? v.lang : 'en-GB'; if (v) u.voice = v; u.rate = 0.9;
    speechSynthesis.speak(u);
  }
  if (window.speechSynthesis) speechSynthesis.getVoices();
  document.addEventListener('click', ev => { const b = ev.target.closest('.lyssna-en'); if (b) tala(b.dataset.text); });

  const yta = document.getElementById('gramova');
  if (!yta) return;
  const fragor = JSON.parse(yta.dataset.ov);
  const [, resultat, gorOm, ratt, fel] = JSON.parse(yta.dataset.h);
  function starta() {
    let poang = 0, klara = 0;
    yta.innerHTML = fragor.map(([q, alt], k) => {
      const delar = q.split('___');
      return `<div class="textfraga"><p class="ovq" lang="en">${k + 1}. ${esc(delar[0])}<span class="lucka" id="lucka${k}">___</span>${esc(delar[1] || '')}</p>
        <div class="alt">${blanda(alt.map((a, n) => ({ a, r: n === 0 }))).map(x => `<button lang="en" data-r="${x.r ? 1 : 0}">${esc(x.a)}</button>`).join('')}</div>
        <p class="svarrad" id="svar${k}" aria-live="polite"></p></div>`;
    }).join('') + '<div class="svar" id="gramresultat"></div>';
    yta.querySelectorAll('.textfraga').forEach((f, k) => f.querySelectorAll('button').forEach(b => b.onclick = () => {
      const r = b.dataset.r === '1';
      f.querySelectorAll('button').forEach(x => { x.disabled = true; if (x.dataset.r === '1') x.classList.add('ratt'); });
      if (!r) b.classList.add('fel'); else poang++;
      const lucka = document.getElementById('lucka' + k); lucka.textContent = fragor[k][1][0]; lucka.classList.add(r ? 'ok' : 'nej');
      document.getElementById('svar' + k).innerHTML = r ? `<strong>${ratt}</strong>` : `<strong>${fel}</strong> <span lang="en">${esc(fragor[k][1][0])}</span>`;
      if (++klara === fragor.length) {
        const s = Math.round(poang / klara * 5);
        document.getElementById('gramresultat').innerHTML = `<p class="stor" aria-hidden="true">${'★'.repeat(s)}${'☆'.repeat(5 - s)}</p><p><strong>${resultat.replace('{r}', poang).replace('{n}', klara)}</strong></p><button class="knapp" id="gorom">${gorOm}</button>`;
        document.getElementById('gorom').onclick = () => { starta(); yta.scrollIntoView({ behavior: 'smooth' }); };
      }
    }));
  }
  starta();
})();
