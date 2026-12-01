/* Autenflo site-wide experience layer. Progressive enhancement only: all content stays in the HTML.
   Scroll reveal, reading progress, one-at-a-time steps, tabbed scenarios, tap-to-open cards, a quiet demo bar.
   No network calls, no storage, honours prefers-reduced-motion. */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var path = location.pathname;
  var isBlogPost = /^\/blog\/.+/.test(path);

  /* ---- reading progress bar ---- */
  var bar = document.createElement('div'); bar.className = 'ux-prog'; bar.setAttribute('aria-hidden', 'true');
  document.body.appendChild(bar);
  var tick = false;
  function prog() {
    tick = false;
    var h = document.documentElement.scrollHeight - innerHeight;
    bar.style.width = (h > 0 ? Math.min(100, scrollY / h * 100) : 0) + '%';
    if (demoBar) demoBar.classList.toggle('show', scrollY > 700 && !barClosed && !nearEnd());
  }
  function nearEnd() { return document.documentElement.scrollHeight - scrollY - innerHeight < 500; }
  addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(prog); } }, { passive: true });

  /* ---- scroll reveal with a small stagger ---- */
  if (!reduce && 'IntersectionObserver' in window) {
    var sel = '.sec .glass, .sec .pd-c, .sec .chip, .sec .tr, .sec .sc, .sec .st, .nd, .cc, .bc, .in-proc, .pd-s, .fi';
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: .08 });
    $$(sel).forEach(function (el) {
      if (el.closest('.df, .dr, .hm-panel, .hv, .fb, details')) return;
      var i = [].indexOf.call(el.parentNode.children, el);
      el.style.transitionDelay = Math.min(i, 5) * 70 + 'ms';
      el.classList.add('rv'); io.observe(el);
    });
  }

  /* ---- workflow steps: open one at a time ---- */
  $$('.pd-flow').forEach(function (ol) {
    var items = $$(':scope > li', ol); if (items.length < 2) return;
    ol.classList.add('ux-on');
    function open(li) {
      items.forEach(function (x) {
        var on = x === li; x.classList.toggle('on', on);
        var h = $('h3', x); if (h) h.setAttribute('aria-expanded', on ? 'true' : 'false');
      });
    }
    items.forEach(function (li) {
      var h = $('h3', li); if (!h) return;
      h.setAttribute('role', 'button'); h.tabIndex = 0;
      h.addEventListener('click', function () { open(li); });
      h.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(li); } });
    });
    open(items[0]);
    var nx = document.createElement('button'); nx.type = 'button'; nx.className = 'ux-next'; nx.textContent = 'Next step';
    nx.addEventListener('click', function () {
      var k = items.findIndex(function (x) { return x.classList.contains('on'); }); open(items[(k + 1) % items.length]);
    });
    ol.parentNode.insertBefore(nx, ol.nextSibling);
  });

  /* ---- tabs: scenarios, processes, use cases ---- */
  $$('.pd-scen, .in-procs').forEach(function (box) {
    var kids = $$(':scope > *', box); if (kids.length < 2) return;
    var list = document.createElement('div'); list.className = 'ux-tabs'; list.setAttribute('role', 'tablist');
    var tabs = kids.map(function (k, i) {
      var h = $('h3', k), b = document.createElement('button');
      b.type = 'button'; b.className = 'ux-tab'; b.setAttribute('role', 'tab'); b.textContent = h ? h.textContent : 'Option ' + (i + 1);
      list.appendChild(b); return b;
    });
    function pick(i, focus) {
      kids.forEach(function (k, n) { k.hidden = n !== i; });
      tabs.forEach(function (t, n) { t.setAttribute('aria-selected', n === i ? 'true' : 'false'); t.tabIndex = n === i ? 0 : -1; });
      if (focus) tabs[i].focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { pick(i); });
      t.addEventListener('keydown', function (e) {
        var n = tabs.length;
        if (e.key === 'ArrowRight') { e.preventDefault(); pick((i + 1) % n, true); }
        else if (e.key === 'ArrowLeft') { e.preventDefault(); pick((i + n - 1) % n, true); }
      });
    });
    box.classList.add('ux-tabbed');
    box.parentNode.insertBefore(list, box);
    pick(0);
  });

  /* ---- cards: two lines first, tap to read the rest ---- */
  $$('.pd-prob .pd-p, .pd-caps .pd-p, .so-grid .pd-p, .so-grid .pd-c, .pd-who .pd-c').forEach(function (c) {
    var p = $('p', c), h = $('h3', c); if (!p || !h) return;
    c.classList.add('ux-x'); c.setAttribute('aria-expanded', 'false');
    h.setAttribute('role', 'button'); h.tabIndex = 0;
    function t() { var o = !c.classList.contains('open'); c.classList.toggle('open', o); h.setAttribute('aria-expanded', o ? 'true' : 'false'); }
    h.addEventListener('click', t);
    h.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); t(); } });
  });

  /* ---- quiet demo bar, after a good scroll; not on contact or the demos themselves ---- */
  var demoBar = null, barClosed = false;
  if (!/^\/contact\//.test(path) && !/^\/assets\//.test(path)) {
    demoBar = document.createElement('div'); demoBar.className = 'ux-bar'; demoBar.setAttribute('role', 'region'); demoBar.setAttribute('aria-label', 'Book a demo');
    demoBar.innerHTML = '<a class="btn sm" href="/contact/#demo">Book a Demo</a><button type="button" aria-label="Dismiss">×</button>';
    $('button', demoBar).addEventListener('click', function () { barClosed = true; demoBar.classList.remove('show'); });
    document.body.appendChild(demoBar);
  }
  prog();
})();
