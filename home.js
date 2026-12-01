/* Autenflo homepage: scroll reveal, hero board, product showcase tabs. No network calls, no storage. */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---- hero: pick an industry, tap each gap to close it ---- */
  var heroEl = $('#heroData'), DATA = [];
  try { DATA = heroEl ? JSON.parse(heroEl.textContent) : []; } catch (e) { DATA = []; }
  var rowsEl = $('#hbRows'), cntEl = $('#hbCount'), winEl = $('#hbWin'), footEl = $('#hbFoot'), titleEl = $('#hbTitle'), boardEl = $('#heroBoard'), swapEl = $('#swapW');
  var heroIdx = 0, heroTimer = null, userPicked = false;
  function esc(t) { var d = document.createElement('div'); d.textContent = t; return d.innerHTML; }
  function openCount() { return $$('.tk.gap', rowsEl).length; }
  function setCount() {
    var n = openCount(); cntEl.textContent = n;
    cntEl.classList.remove('pop'); void cntEl.offsetWidth; cntEl.classList.add('pop');
    if (n === 0) {
      var d = DATA[heroIdx];
      boardEl.classList.add('won'); titleEl.textContent = 'Every gap has an owner';
      $('#hbMsg').textContent = 'All gaps closed.';
      var a = $('#hbDemo'); a.textContent = 'Open the ' + d.name + ' demo'; a.setAttribute('href', d.url); a.setAttribute('data-demo', d.slug);
      footEl.hidden = true; winEl.hidden = false;
    }
  }
  function closeRow(row, d) {
    if (!row.classList.contains('gap')) return;
    var it = d.items[+row.getAttribute('data-k')];
    row.classList.remove('gap'); row.classList.add('done');
    $('span', row).textContent = it[3];
    var b = $('i', row); b.textContent = 'Owned'; b.classList.remove('bad');
    row.setAttribute('aria-label', it[1] + '. Closed: ' + it[3]);
    setCount();
  }
  function showIndustry(i, byUser) {
    var d = DATA[i]; if (!d) return;
    heroIdx = i; if (byUser) userPicked = true;
    $$('.hp-c').forEach(function (c, k) { c.setAttribute('aria-pressed', k === i ? 'true' : 'false'); });
    boardEl.classList.remove('won'); titleEl.textContent = 'What slipped today'; winEl.hidden = true; footEl.hidden = false;
    rowsEl.innerHTML = d.items.map(function (it, k) {
      return '<button type="button" class="tk gap" data-k="' + k + '" style="animation-delay:' + (reduce ? 0 : k * 90) + 'ms"><time>' + esc(it[0]) + '</time><span>' + esc(it[1]) + '</span><i class="ok bad">' + esc(it[2]) + '</i></button>';
    }).join('');
    cntEl.textContent = d.items.length;
    if (swapEl) {
      if (reduce) { swapEl.textContent = d.noun; }
      else { swapEl.classList.add('out'); setTimeout(function () { swapEl.textContent = d.noun; swapEl.classList.remove('out'); }, 220); }
    }
  }
  if (rowsEl && DATA.length) {
    rowsEl.addEventListener('click', function (e) {
      var r = e.target.closest ? e.target.closest('.tk') : null; if (!r) return;
      userPicked = true; closeRow(r, DATA[heroIdx]);
    });
    $$('.hp-c').forEach(function (c) { c.addEventListener('click', function () { showIndustry(+c.getAttribute('data-i'), true); }); });
    showIndustry(0, false);
    /* gentle auto-rotate until the visitor touches anything; never with reduced motion */
    if (!reduce) {
      heroTimer = setInterval(function () {
        if (userPicked || document.hidden) return;
        showIndustry((heroIdx + 1) % DATA.length, false);
      }, 6500);
      /* the first gap closes by itself once, so the board shows what it does */
      setTimeout(function () { if (!userPicked) { var r = $('.tk.gap', rowsEl); if (r) closeRow(r, DATA[heroIdx]); } }, 1800);
    }
  }

  /* ---- need cards: tap to flip the gap into the fix ---- */
  $$('.nd').forEach(function (card) {
    var btn = $('.nd-b', card); if (!btn) return;
    btn.addEventListener('click', function () {
      var fix = card.getAttribute('data-state') !== 'fix';
      card.setAttribute('data-state', fix ? 'fix' : 'gap');
      btn.setAttribute('aria-pressed', fix ? 'true' : 'false');
      btn.textContent = fix ? 'Show the gap again' : 'Fix it with ' + btn.getAttribute('data-n');
    });
  });

  /* ---- memory vs system switch ---- */
  var vs = $('.vs-t'), vsBtns = $$('.vs-sw button');
  function vsMode(m) {
    if (!vs) return; vs.setAttribute('data-mode', m);
    vsBtns.forEach(function (b) { var on = b.getAttribute('data-m') === m; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
  }
  vsBtns.forEach(function (b) { b.addEventListener('click', function () { vsMode(b.getAttribute('data-m')); }); });
  if (vs && !reduce && 'IntersectionObserver' in window) {
    var vsDone = false, vio = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting && !vsDone) { vsDone = true; setTimeout(function () { if (vs.getAttribute('data-mode') === 'l' && !vs._touched) vsMode('g'); }, 2600); vio.disconnect(); } });
    }, { threshold: .6 });
    vio.observe(vs);
    vsBtns.forEach(function (b) { b.addEventListener('click', function () { vs._touched = true; }); });
  }

  /* ---- how it works: steps light up in turn, click to pick ---- */
  var stRow = $('.st-row'), sts = $$('.st'), stI = 0, stTimer = null, stTouched = false;
  function stPick(i) {
    stI = i;
    sts.forEach(function (s, k) { var on = k === i; s.classList.toggle('on', on); s.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    var bar = $('.st-bar i', stRow); if (bar) bar.style.width = ((i + 1) / sts.length * 100) + '%';
  }
  if (stRow && sts.length) {
    stPick(0);
    sts.forEach(function (s, k) { s.addEventListener('click', function () { stTouched = true; stPick(k); }); });
    if (!reduce && 'IntersectionObserver' in window) {
      var sio = new IntersectionObserver(function (en) {
        en.forEach(function (x) {
          if (x.isIntersecting && !stTimer && !stTouched) { stTimer = setInterval(function () { if (stTouched) { clearInterval(stTimer); return; } stPick((stI + 1) % sts.length); }, 2400); }
          else if (!x.isIntersecting && stTimer) { clearInterval(stTimer); stTimer = null; }
        });
      }, { threshold: .5 });
      sio.observe(stRow);
    }
  }

  /* ---- product showcase tabs: panels mount their dashboard the first time they are shown ---- */
  var tabs = $$('.hm-tab');
  function pick(i, focus) {
    tabs.forEach(function (t, k) {
      var on = k === i, panel = document.getElementById(t.getAttribute('aria-controls'));
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      if (panel) panel.hidden = !on;
      if (on && panel && window.AutenfloDemos) window.AutenfloDemos.mount($('.df', panel));
    });
    if (focus) tabs[i].focus();
  }
  if (tabs.length) {
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { pick(i); });
      t.addEventListener('keydown', function (e) {
        var k = e.key, n = tabs.length;
        if (k === 'ArrowRight' || k === 'ArrowDown') { e.preventDefault(); pick((i + 1) % n, true); }
        else if (k === 'ArrowLeft' || k === 'ArrowUp') { e.preventDefault(); pick((i + n - 1) % n, true); }
        else if (k === 'Home') { e.preventDefault(); pick(0, true); }
        else if (k === 'End') { e.preventDefault(); pick(n - 1, true); }
      });
    });
    pick(0);
  }
})();
