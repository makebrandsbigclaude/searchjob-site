// Fills config values into the page and runs the small shared behaviours.
(() => {
  const S = window.SITE || {};
  const ph = v => (!v || /^\[.*\]$/.test(v)) ? `<span class="placeholder">${v || '[not set]'}</span>` : v;
  document.querySelectorAll('[data-cfg]').forEach(el => { const k = el.dataset.cfg; el.innerHTML = ph(S[k]); });
  document.querySelectorAll('[data-cfg-text]').forEach(el => { const v = S[el.dataset.cfgText]; if (v && !/^\[/.test(v)) el.textContent = v; });
  document.querySelectorAll('a[data-mail]').forEach(a => { const e = S.contactEmail || ''; if (e && !/^\[/.test(e)) { a.href = 'mailto:' + e; a.textContent = e; } else a.innerHTML = ph(e); });
  document.title = document.title.replace('{brand}', (S.brand && !/^\[/.test(S.brand)) ? S.brand : 'Pilot');
  const b = document.querySelector('.burger'), l = document.querySelector('.links');
  if (b && l) b.onclick = () => { const o = l.classList.toggle('open'); b.setAttribute('aria-expanded', o); };
  const path = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.links a').forEach(a => { if (a.getAttribute('href') === path) a.setAttribute('aria-current', 'page'); });
  document.querySelectorAll('[data-aud]').forEach(el => { const m = Object.fromEntries(el.dataset.aud.split('|').map(x => x.split(/:(.*)/s).slice(0,2))); if (m[S.audience]) el.textContent = m[S.audience]; });
  document.querySelectorAll('[data-calendly]').forEach(a => { if (S.calendlyUrl) { a.href = S.calendlyUrl; a.target = '_blank'; a.rel = 'noopener'; a.hidden = false; } });
  // pilot places, only when real
})();
