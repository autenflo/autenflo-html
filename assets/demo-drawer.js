/* Autenflo demo drawer: opens a product's interactive demo in a side panel from any [data-demo] link.
   Also lazy-mounts inline demo frames (.df). Same-origin iframes only; no network calls, no storage. */
(function () {
  'use strict';
  var DEMOS = [{"slug": "enroll", "name": "Enroll", "logo": "/assets/logos/enroll.webp", "mark": "/assets/logos/enroll-mark.webp", "w": 552, "industry": "Education & Training", "url": "/products/enroll/", "views": [["dash", "Dashboard"], ["adm", "Admissions"], ["stu", "Students"], ["fee", "Fee follow-up"]]}, {"slug": "supply", "name": "Supply", "logo": "/assets/logos/supply.webp", "mark": "/assets/logos/supply-mark.webp", "w": 629, "industry": "Wholesale & Distribution", "url": "/products/supply/", "views": [["dash", "Dashboard"], ["ord", "Orders"], ["dea", "Dealers"], ["dis", "Dispatch"]]}, {"slug": "estate", "name": "Estate", "logo": "/assets/logos/estate.webp", "mark": "/assets/logos/estate-mark.webp", "w": 606, "industry": "Real Estate", "url": "/products/estate/", "views": [["dash", "Dashboard"], ["lea", "Leads"], ["inv", "Inventory"], ["boo", "Bookings"]]}, {"slug": "care", "name": "Care", "logo": "/assets/logos/care.webp", "mark": "/assets/logos/care-mark.webp", "w": 483, "industry": "Healthcare", "url": "/products/care/", "views": [["dash", "Dashboard"], ["app", "Appointments"], ["pat", "Patients"], ["rec", "Missed visits"]]}, {"slug": "cargo", "name": "Cargo", "logo": "/assets/logos/cargo.webp", "mark": "/assets/logos/cargo-mark.webp", "w": 560, "industry": "Export & International Trade", "url": "/products/cargo/", "views": [["dash", "Dashboard"], ["enq", "Buyer enquiries"], ["shp", "Shipments"], ["doc", "Documents"]]}, {"slug": "fleet", "name": "Fleet", "logo": "/assets/logos/fleet.webp", "mark": "/assets/logos/fleet-mark.webp", "w": 488, "industry": "Logistics & Transportation", "url": "/products/fleet/", "views": [["dash", "Dashboard"], ["boo", "Bookings"], ["trp", "Trips"], ["bil", "Billing"]]}, {"slug": "works", "name": "Works", "logo": "/assets/logos/works.webp", "mark": "/assets/logos/works-mark.webp", "w": 578, "industry": "Manufacturing", "url": "/products/works/", "views": [["dash", "Dashboard"], ["wo", "Work orders"], ["mat", "Materials"], ["qc", "Quality"]]}, {"slug": "talent", "name": "Talent", "logo": "/assets/logos/talent.webp", "mark": "/assets/logos/talent-mark.webp", "w": 573, "industry": "Recruitment & Staffing", "url": "/products/talent/", "views": [["dash", "Dashboard"], ["vac", "Vacancies"], ["can", "Candidates"], ["pla", "Placements"]]}];
  var BY = {};
  DEMOS.forEach(function (d) { BY[d.slug] = d; });
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var built = false, root, panel, body, ttl, sub, full, page, note, closeBtn, sw = {}, frames = {}, cur = null, opener = null;

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  function img(cls, url, alt, w, h) {
    var n = el('img', cls);
    n.width = w; n.height = h; n.alt = alt; n.src = url;
    return n;
  }
  function src(slug, view) { return '/assets/demos/' + slug + '.html' + (view ? '#' + view : ''); }

  function build() {
    if (built) return;
    built = true;
    root = el('div', 'dd'); root.id = 'dd'; root.hidden = true;
    var ov = el('div', 'dd-ov'); ov.addEventListener('click', close);
    panel = el('aside', 'dd-p');
    panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-modal', 'true'); panel.setAttribute('aria-labelledby', 'dd-ti'); panel.tabIndex = -1;

    var head = el('header', 'dd-h'), hl = el('div', 'dd-hl');
    ttl = el('h2'); ttl.id = 'dd-ti';
    hl.appendChild(ttl);
    var ac = el('div', 'dd-ac');
    var rs = el('button', 'dd-b', 'Reset'); rs.type = 'button'; rs.addEventListener('click', reset);
    full = el('a', 'dd-b dd-fs', 'Full screen'); full.target = '_blank'; full.rel = 'noopener';
    closeBtn = el('button', 'dd-b dd-x', '\u00d7'); closeBtn.type = 'button'; closeBtn.setAttribute('aria-label', 'Close demo'); closeBtn.addEventListener('click', close);
    ac.appendChild(rs); ac.appendChild(full); ac.appendChild(closeBtn);
    head.appendChild(hl); head.appendChild(ac);

    var nav = el('nav', 'dd-sw'); nav.setAttribute('aria-label', 'Switch product');
    DEMOS.forEach(function (d) {
      var b = el('button'); b.type = 'button'; b.setAttribute('aria-pressed', 'false');
      b.appendChild(img('plm', d.mark, '', 96, 96));
      b.appendChild(document.createTextNode(d.name));
      b.addEventListener('click', function () { show(d.slug); });
      sw[d.slug] = b; nav.appendChild(b);
    });

    body = el('div', 'dd-body');
    var foot = el('footer', 'dd-ft');
    note = el('span', 'dd-n', 'Sample data only. Nothing here is sent, saved or connected.');
    var fr = el('div', 'dd-fr');
    page = el('a', 'ul');
    var book = el('a', 'btn', 'Book a Demo'); book.href = '/contact/#demo';
    fr.appendChild(page); fr.appendChild(book);
    foot.appendChild(note); foot.appendChild(fr);

    panel.appendChild(head); panel.appendChild(nav); panel.appendChild(body); panel.appendChild(foot);
    root.appendChild(ov); root.appendChild(panel);
    document.body.appendChild(root);
    document.addEventListener('keydown', onKey);
    document.addEventListener('focusin', function (e) {
      if (!root.hidden && !panel.contains(e.target)) closeBtn.focus();
    });
  }

  function onLoad(e) {
    var f = e.target;
    f._ready = true;
    f.classList.remove('wait');
    try { f.contentDocument.addEventListener('keydown', onKey); } catch (x) { /* cross-origin: ignore */ }
  }

  function goView(f, slug, view) {
    try {
      var w = f.contentWindow;
      if (f._ready && w && typeof w.go === 'function' && w.D && w.D.views[view]) { w.go(view); return; }
    } catch (x) { /* fall through */ }
    f._ready = false;
    f.src = src(slug, view);
  }

  function show(slug, view) {
    var d = BY[slug];
    cur = slug;
    ttl.textContent = '';
    ttl.appendChild(img('plg plg-sm', d.logo, d.name, d.w, 160));
    ttl.appendChild(document.createTextNode(' '));
    var s = el('small', null, 'for ' + d.industry);
    ttl.appendChild(s);
    Object.keys(frames).forEach(function (k) { frames[k].hidden = k !== slug; });
    var f = frames[slug];
    if (!f) {
      f = el('iframe', 'dd-f wait');
      f.title = d.name + ' interactive demo';
      f.addEventListener('load', onLoad);
      f.src = src(slug, view);
      body.appendChild(f);
      frames[slug] = f;
    } else if (view) {
      goView(f, slug, view);
    }
    Object.keys(sw).forEach(function (k) { sw[k].setAttribute('aria-pressed', k === slug ? 'true' : 'false'); });
    var sb = sw[slug], nv = sb.parentNode;
    nv.scrollLeft = sb.offsetLeft - (nv.clientWidth - sb.offsetWidth) / 2;
    full.href = src(slug, view);
    page.href = d.url;
    page.textContent = 'Read about ' + d.name;
    try { history.replaceState(null, '', '#demo-' + slug); } catch (x) { /* ignore */ }
  }

  function reset() {
    if (!cur || !frames[cur]) return;
    var slug = cur;
    frames[slug].parentNode.removeChild(frames[slug]);
    delete frames[slug];
    show(slug);
  }

  function open(slug, view, from) {
    if (!BY[slug]) return;
    build();
    opener = from || document.activeElement;
    show(slug, view);
    if (root.hidden) {
      root.hidden = false;
      document.documentElement.classList.add('dd-lock');
      void root.offsetWidth;
      root.classList.add('on');
      setTimeout(function () { closeBtn.focus(); }, reduce ? 0 : 80);
      try { if (window.gtag) window.gtag('event', 'demo_open', { demo_product: slug }); } catch (x) { /* ignore */ }
    }
  }

  function close() {
    if (!built || root.hidden) return;
    root.classList.remove('on');
    document.documentElement.classList.remove('dd-lock');
    var done = function () { root.hidden = true; };
    if (reduce) done(); else setTimeout(done, 290);
    try { history.replaceState(null, '', location.pathname + location.search); } catch (x) { /* ignore */ }
    if (opener && opener.focus) { try { opener.focus(); } catch (x) { /* ignore */ } }
  }

  function onKey(e) {
    if (!built || root.hidden) return;
    if (e.key === 'Escape') { e.preventDefault(); close(); return; }
    if (e.key !== 'Tab') return;
    var list = [].slice.call(panel.querySelectorAll('button, a[href], iframe')).filter(function (n) { return !n.hidden && n.offsetParent !== null; });
    if (!list.length) return;
    var first = list[0], last = list[list.length - 1], a = document.activeElement;
    if (e.shiftKey && a === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && a === last) { e.preventDefault(); first.focus(); }
  }

  /* ---- inline frames: load on demand, reset button ---- */
  function mount(df) {
    if (!df) return;
    var f = df.querySelector('iframe');
    if (f && !f.getAttribute('src') && f.getAttribute('data-src')) f.setAttribute('src', f.getAttribute('data-src'));
  }
  function resetInline(df) {
    var f = df && df.querySelector('iframe');
    if (!f) return;
    try { f.contentWindow.location.reload(); } catch (x) { f.setAttribute('src', f.getAttribute('src')); }
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('[data-demo]') : null;
    if (t) {
      if (e.defaultPrevented || e.button > 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      open(t.getAttribute('data-demo'), t.getAttribute('data-view'), t);
      return;
    }
    var r = e.target.closest ? e.target.closest('[data-df-reset]') : null;
    if (r) resetInline(r.closest('.df'));
  });

  function fromHash() {
    var m = /^#demo-([a-z]+)$/.exec(location.hash);
    if (m && BY[m[1]]) open(m[1]);
  }
  window.addEventListener('hashchange', function () {
    var m = /^#demo-([a-z]+)$/.exec(location.hash);
    if (m && BY[m[1]] && (!built || root.hidden || cur !== m[1])) open(m[1]);
  });
  fromHash();

  window.AutenfloDemos = { open: open, close: close, mount: mount };
})();
