/* autenflo previews.js: generic client-side dashboard engine.
   Renders an interactive demo from per-product JSON. No network calls, no storage, no dependencies.
   Mount: <div class="pv" data-preview="slug"> + <script type="application/json" id="pv-data-slug">.
   Components: kpi, kanban, table, stepper, schedule (list|columns|day), bars, checklist, cards, note. */
(function () {
  'use strict';
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  function clone(o) { return JSON.parse(JSON.stringify(o)); }
  function fmt(v, prefix) {
    if (typeof v !== 'number') return String(v);
    return (prefix || '') + v.toLocaleString('en-US');
  }
  function match(rec, where) {
    if (!where) return true;
    for (var k in where) if (rec[k] !== where[k]) return false;
    return true;
  }
  var TONES = { blue: 1, mint: 1, lav: 1, peach: 1, butter: 1 };

  function Preview(root, cfg) {
    this.root = root;
    this.cfg = cfg;
    this.reset();
  }

  Preview.prototype.reset = function () {
    this.state = {};
    this.comps = {};
    var self = this;
    this.cfg.tabs.forEach(function (t) {
      t.rows.forEach(function (row) {
        row.forEach(function (c) { if (c.id) self.comps[c.id] = clone(c); });
      });
    });
    this.tab = this.tab || this.cfg.tabs[0].id;
    this.filters = {};
    this.drawer = null;
    this.msg = '';
    this.render();
  };

  /* ---------- records and actions ---------- */
  Preview.prototype.records = function (c) {
    if (c.groups) return c.groups.reduce(function (a, g) { return a.concat(g.items); }, []);
    return c.cards || c.rows || c.items || [];
  };
  Preview.prototype.find = function (compId, recId) {
    var c = this.comps[compId], r = this.records(c), i;
    for (i = 0; i < r.length; i++) if (r[i].id === recId) return r[i];
    return null;
  };
  Preview.prototype.flowOf = function (c) {
    if (c.type === 'kanban') return { field: c.field || 'stage', flow: c.flow || c.stages };
    if (c.advance) return c.advance;
    return null;
  };
  Preview.prototype.advance = function (compId, recId) {
    var c = this.comps[compId], rec = this.find(compId, recId), f = this.flowOf(c);
    if (!rec || !f) return;
    var i = f.flow.indexOf(rec[f.field]);
    if (i < 0 || i >= f.flow.length - 1) return;
    rec[f.field] = f.flow[i + 1];
    if (rec.detail && rec.detail.timeline) {
      rec.detail.timeline.unshift({ t: 'Just now', x: (rec.title || rec.name || rec.dealer || rec.id) + ' moved to ' + rec[f.field] + ' (simulated).' });
    }
    this.msg = 'Simulated: ' + (rec.title || rec.name || rec.dealer || rec.id) + ' is now "' + rec[f.field] + '". Nothing was sent or saved.';
    this.render();
  };
  Preview.prototype.toggle = function (compId, recId) {
    var rec = this.find(compId, recId);
    if (!rec) return;
    rec.done = !rec.done;
    this.msg = 'Simulated: "' + rec.label + '" marked ' + (rec.done ? 'done' : 'not done') + '. Nothing was saved.';
    this.render();
  };
  Preview.prototype.stepDone = function (compId) {
    var c = this.comps[compId], i, s = c.steps;
    for (i = 0; i < s.length; i++) {
      if (s[i].state !== 'done') {
        s[i].state = 'done';
        if (s[i].pay) s[i].pay.status = 'Paid';
        this.msg = 'Simulated: milestone "' + s[i].label + '" marked done.';
        break;
      }
    }
    this.render();
  };

  /* ---------- bindings (KPI numbers follow the live state) ---------- */
  Preview.prototype.bind = function (b) {
    var c = this.comps[b.comp], self = this, n = 0;
    if (!c) return 0;
    this.records(c).forEach(function (r) {
      if (!match(r, b.where)) return;
      if (b.not && match(r, b.not)) return;
      if (b.sum) n += Number(r[b.sum]) || 0; else n += 1;
    });
    return n;
  };

  /* ---------- rendering ---------- */
  Preview.prototype.render = function () {
    var self = this, root = this.root, cfg = this.cfg;
    var focusId = document.activeElement && root.contains(document.activeElement) ? document.activeElement.getAttribute('data-fid') : null;
    root.textContent = '';
    root.className = 'pv pvt-' + (cfg.theme || 'plain');

    var top = el('div', 'pv-top');
    var ttl = el('div', 'pv-ttl');
    ttl.appendChild(el('strong', null, cfg.title));
    ttl.appendChild(el('span', 'pv-lbl', 'Illustrative sample data'));
    top.appendChild(ttl);
    var rs = el('button', 'pv-reset', 'Reset demo');
    rs.type = 'button';
    rs.setAttribute('data-fid', 'reset');
    rs.addEventListener('click', function () { self.tab = self.cfg.tabs[0].id; self.reset(); });
    top.appendChild(rs);
    root.appendChild(top);

    var tabs = el('div', 'pv-tabs');
    tabs.setAttribute('role', 'tablist');
    cfg.tabs.forEach(function (t, i) {
      var b = el('button', 'pv-tab' + (t.id === self.tab ? ' on' : ''), t.label);
      b.type = 'button';
      b.id = root.id + '-tab-' + t.id;
      b.setAttribute('role', 'tab');
      b.setAttribute('aria-selected', t.id === self.tab ? 'true' : 'false');
      b.setAttribute('aria-controls', root.id + '-panel');
      b.setAttribute('data-fid', 'tab-' + t.id);
      b.tabIndex = t.id === self.tab ? 0 : -1;
      b.addEventListener('click', function () { self.tab = t.id; self.msg = ''; self.render(); });
      b.addEventListener('keydown', function (e) {
        var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (!d) return;
        e.preventDefault();
        self.tab = cfg.tabs[(i + d + cfg.tabs.length) % cfg.tabs.length].id;
        self.render();
        var nb = root.querySelector('.pv-tab.on'); if (nb) nb.focus();
      });
      tabs.appendChild(b);
    });
    root.appendChild(tabs);

    var panel = el('div', 'pv-panel');
    panel.id = root.id + '-panel';
    panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', root.id + '-tab-' + this.tab);
    var tab = cfg.tabs.filter(function (t) { return t.id === self.tab; })[0];
    tab.rows.forEach(function (row) {
      var r = el('div', 'pv-row pv-c' + row.length);
      if (tab.split && row.length === 2) r.className += ' pv-split-' + tab.split;
      row.forEach(function (c) { r.appendChild(self.comp(self.comps[c.id] || c)); });
      panel.appendChild(r);
    });
    root.appendChild(panel);

    var live = el('p', 'pv-msg', this.msg || 'Select a card, row or item to open its details. Every action here is simulated.');
    live.setAttribute('role', 'status');
    live.setAttribute('aria-live', 'polite');
    root.appendChild(live);

    if (this.drawer) root.appendChild(this.drawerEl());
    if (focusId) {
      var f = root.querySelector('[data-fid="' + focusId + '"]');
      if (f && !f.disabled) f.focus();
    }
    if (this.drawer) {
      var ae = document.activeElement, dr = root.querySelector('.pv-drawer');
      if (dr && (!ae || !dr.contains(ae))) dr.focus();
    }
  };

  Preview.prototype.box = function (c) {
    var b = el('section', 'pv-box pv-t-' + c.type);
    if (c.title) b.appendChild(el('h3', 'pv-h', c.title));
    if (c.sub) b.appendChild(el('p', 'pv-sub', c.sub));
    return b;
  };

  Preview.prototype.comp = function (c) {
    var f = this['c_' + c.type];
    return f ? f.call(this, c) : el('div');
  };

  Preview.prototype.c_kpi = function (c) {
    var self = this, w = el('div', 'pv-kpi');
    c.items.forEach(function (k, i) {
      var v = k.bind ? self.bind(k.bind) : k.value;
      var d = el('div', 'pv-k pv-k' + (i % 5));
      d.appendChild(el('span', 'pv-kl', k.label));
      d.appendChild(el('strong', 'pv-kv', fmt(v, k.prefix)));
      if (k.hint) d.appendChild(el('span', 'pv-kh', k.hint));
      w.appendChild(d);
    });
    return w;
  };

  Preview.prototype.openRec = function (compId, recId) {
    this.drawer = { comp: compId, rec: recId };
    this.render();
    var d = this.root.querySelector('.pv-drawer'); if (d) d.focus();
  };

  Preview.prototype.recButton = function (c, r, cls) {
    var self = this, b = el('button', cls);
    b.type = 'button';
    b.setAttribute('data-fid', 'rec-' + c.id + '-' + r.id);
    b.addEventListener('click', function () { self.openRec(c.id, r.id); });
    return b;
  };

  Preview.prototype.badge = function (text, tones) {
    var t = tones && tones[text];
    return el('span', 'pv-badge' + (t && TONES[t] ? ' pv-' + t : ''), text);
  };

  Preview.prototype.c_kanban = function (c) {
    var self = this, b = this.box(c), board = el('div', 'pv-board');
    var field = c.field || 'stage';
    c.stages.forEach(function (s) {
      var col = el('div', 'pv-col');
      var cards = c.cards.filter(function (x) { return x[field] === s; });
      var h = el('div', 'pv-colh');
      h.appendChild(el('span', null, s));
      h.appendChild(el('b', null, String(cards.length)));
      col.appendChild(h);
      cards.forEach(function (x) {
        var k = self.recButton(c, x, 'pv-card');
        k.appendChild(el('strong', null, x.title));
        if (x.sub) k.appendChild(el('span', null, x.sub));
        if (x.meta) k.appendChild(el('em', null, x.meta));
        col.appendChild(k);
      });
      if (!cards.length) col.appendChild(el('p', 'pv-empty', 'Nothing here'));
      board.appendChild(col);
    });
    b.appendChild(board);
    return b;
  };

  Preview.prototype.c_table = function (c) {
    var self = this, b = this.box(c);
    var fs = this.filters[c.id] = this.filters[c.id] || {};
    if (c.filters && c.filters.length) {
      var bar = el('div', 'pv-filters');
      c.filters.forEach(function (f) {
        var lab = el('label', 'pv-fl');
        lab.appendChild(el('span', null, f.label));
        var sel = el('select');
        sel.setAttribute('data-fid', 'f-' + c.id + '-' + f.key);
        var seen = ['All'];
        c.rows.forEach(function (r) { if (seen.indexOf(r[f.key]) < 0) seen.push(r[f.key]); });
        seen.forEach(function (v) {
          var o = el('option', null, v); o.value = v;
          if ((fs[f.key] || 'All') === v) o.selected = true;
          sel.appendChild(o);
        });
        sel.addEventListener('change', function () { fs[f.key] = sel.value; self.render(); });
        lab.appendChild(sel);
        bar.appendChild(lab);
      });
      b.appendChild(bar);
    }
    var rows = c.rows.filter(function (r) {
      for (var k in fs) if (fs[k] && fs[k] !== 'All' && r[k] !== fs[k]) return false;
      return true;
    });
    var wrap = el('div', 'pv-tw'), t = el('table', 'pv-tbl');
    var cap = el('caption', 'pv-cap', rows.length + ' of ' + c.rows.length + ' shown');
    t.appendChild(cap);
    var hr = el('tr');
    c.columns.forEach(function (col) { var th = el('th', null, col.label); th.scope = 'col'; hr.appendChild(th); });
    var th = el('thead'); th.appendChild(hr); t.appendChild(th);
    var tb = el('tbody');
    rows.forEach(function (r) {
      var tr = el('tr');
      c.columns.forEach(function (col, i) {
        var td = el('td');
        var v = r[col.key];
        var content = col.badge ? self.badge(v, col.tones) : document.createTextNode(col.money ? fmt(Number(v), '$') : String(v));
        if (i === 0) {
          var btn = self.recButton(c, r, 'pv-rowbtn');
          btn.appendChild(content);
          td.appendChild(btn);
        } else td.appendChild(content);
        tr.appendChild(td);
      });
      tb.appendChild(tr);
    });
    if (!rows.length) { var e = el('tr'), ed = el('td', 'pv-empty', 'No rows match these filters'); ed.colSpan = c.columns.length; e.appendChild(ed); tb.appendChild(e); }
    t.appendChild(tb); wrap.appendChild(t); b.appendChild(wrap);
    return b;
  };

  Preview.prototype.c_cards = function (c) {
    var self = this, b = this.box(c);
    var fs = this.filters[c.id] = this.filters[c.id] || {};
    var cur = fs.status || 'All';
    var bar = el('div', 'pv-chips');
    ['All'].concat(c.statuses).forEach(function (s) {
      var n = s === 'All' ? c.items.length : c.items.filter(function (x) { return x.status === s; }).length;
      var ch = el('button', 'pv-chip' + (cur === s ? ' on' : ''), s + ' ' + n);
      ch.type = 'button';
      ch.setAttribute('aria-pressed', cur === s ? 'true' : 'false');
      ch.setAttribute('data-fid', 'chip-' + c.id + '-' + s);
      ch.addEventListener('click', function () { fs.status = s; self.render(); });
      bar.appendChild(ch);
    });
    b.appendChild(bar);
    var g = el('div', 'pv-cards');
    c.items.filter(function (x) { return cur === 'All' || x.status === cur; }).forEach(function (x) {
      var k = self.recButton(c, x, 'pv-unit');
      k.appendChild(self.badge(x.status, c.tones));
      k.appendChild(el('strong', null, x.title));
      k.appendChild(el('span', null, x.sub));
      if (x.meta) k.appendChild(el('em', null, x.meta));
      g.appendChild(k);
    });
    b.appendChild(g);
    return b;
  };

  Preview.prototype.c_schedule = function (c) {
    var self = this, b = this.box(c), w = el('div', 'pv-sch pv-sch-' + (c.layout || 'list'));
    c.groups.forEach(function (g) {
      var col = el('div', 'pv-sg');
      if (g.title) {
        var h = el('div', 'pv-sgh'); h.appendChild(el('strong', null, g.title));
        if (g.sub) h.appendChild(el('span', null, g.sub));
        col.appendChild(h);
      }
      g.items.forEach(function (x) {
        var k = self.recButton({ id: c.id }, x, 'pv-slot');
        k.appendChild(el('time', null, x.time));
        var m = el('span', 'pv-sm'); m.appendChild(el('strong', null, x.title)); if (x.sub) m.appendChild(el('span', null, x.sub));
        k.appendChild(m);
        if (x.status) k.appendChild(self.badge(x.status, c.tones));
        col.appendChild(k);
      });
      w.appendChild(col);
    });
    b.appendChild(w);
    return b;
  };

  Preview.prototype.c_bars = function (c) {
    var b = this.box(c), max = 0, w = el('div', 'pv-bars');
    var self = this;
    c.items.forEach(function (x) { if (x.bind) x.value = self.bind(x.bind); });
    var vals = c.items.map(function (x) { return x.value; });
    vals.forEach(function (v) { if (v > max) max = v; });
    c.items.forEach(function (x, i) {
      var r = el('div', 'pv-bar');
      r.appendChild(el('span', 'pv-bl', x.label));
      var tr = el('div', 'pv-bt'), fill = el('i', 'pv-bf pv-bf' + (i % 4));
      fill.style.width = Math.max(4, Math.round(x.value / max * 100)) + '%';
      tr.appendChild(fill);
      r.appendChild(tr);
      r.appendChild(el('b', 'pv-bv', fmt(x.value, c.prefix)));
      w.appendChild(r);
    });
    b.appendChild(w);
    return b;
  };

  Preview.prototype.c_checklist = function (c) {
    var self = this, b = this.box(c), done = c.items.filter(function (x) { return x.done; }).length;
    b.appendChild(el('p', 'pv-prog', done + ' of ' + c.items.length + ' done'));
    var ul = el('ul', 'pv-check');
    c.items.forEach(function (x) {
      var li = el('li', x.done ? 'on' : '');
      var tx = el('span', 'pv-ct'); tx.appendChild(el('strong', null, x.label)); if (x.sub) tx.appendChild(el('span', null, x.sub));
      li.appendChild(tx);
      var bt = el('button', 'pv-act', x.done ? 'Undo' : (c.actionLabel || 'Mark done'));
      bt.type = 'button';
      bt.setAttribute('data-fid', 'chk-' + c.id + '-' + x.id);
      bt.setAttribute('aria-label', (x.done ? 'Undo: ' : (c.actionLabel || 'Mark done') + ': ') + x.label);
      bt.addEventListener('click', function () { self.toggle(c.id, x.id); });
      li.appendChild(bt);
      ul.appendChild(li);
    });
    b.appendChild(ul);
    return b;
  };

  Preview.prototype.c_stepper = function (c) {
    var self = this, b = this.box(c), ol = el('ol', 'pv-steps'), cur = -1, i;
    for (i = 0; i < c.steps.length; i++) if (c.steps[i].state !== 'done') { cur = i; break; }
    c.steps.forEach(function (s, i) {
      var li = el('li', 'pv-st ' + (s.state === 'done' ? 'done' : i === cur ? 'now' : 'todo'));
      li.appendChild(el('span', 'pv-dot', s.state === 'done' ? '\u2713' : String(i + 1)));
      var m = el('span', 'pv-sm'); m.appendChild(el('strong', null, s.label)); if (s.sub) m.appendChild(el('span', null, s.sub));
      li.appendChild(m);
      if (s.pay) {
        var p = el('span', 'pv-pay');
        p.appendChild(el('b', null, fmt(s.pay.amount, '$')));
        p.appendChild(self.badge(s.pay.status, { Paid: 'mint', Due: 'butter', Scheduled: 'blue' }));
        li.appendChild(p);
      }
      ol.appendChild(li);
    });
    b.appendChild(ol);
    var bt = el('button', 'pv-act pv-act-main', c.actionLabel || 'Mark done');
    bt.type = 'button'; bt.setAttribute('data-fid', 'step-' + c.id);
    if (cur < 0) { bt.disabled = true; bt.textContent = 'All milestones done'; }
    bt.addEventListener('click', function () { self.stepDone(c.id); });
    b.appendChild(bt);
    return b;
  };

  Preview.prototype.c_note = function (c) {
    var b = el('aside', 'pv-note pv-t-note' + (c.tone && TONES[c.tone] ? ' pv-' + c.tone : ''));
    if (c.title) b.appendChild(el('strong', null, c.title + ' '));
    b.appendChild(document.createTextNode(c.text));
    return b;
  };

  /* ---------- detail drawer ---------- */
  Preview.prototype.drawerEl = function () {
    var self = this, d = this.drawer, c = this.comps[d.comp], r = this.find(d.comp, d.rec);
    var det = (r && r.detail) || {}, wrap = el('div', 'pv-scrim');
    wrap.addEventListener('click', function (e) { if (e.target === wrap) self.closeDrawer(); });
    var p = el('aside', 'pv-drawer');
    p.tabIndex = -1;
    p.setAttribute('role', 'dialog');
    p.setAttribute('aria-modal', 'true');
    p.setAttribute('aria-label', 'Details: ' + (det.title || r.title || r.id));
    p.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { self.closeDrawer(); return; }
      if (e.key !== 'Tab') return;
      var f = p.querySelectorAll('button:not([disabled])');
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && (document.activeElement === first || document.activeElement === p)) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    var h = el('div', 'pv-dh');
    var hh = el('div'); hh.appendChild(el('strong', null, det.title || r.title || r.id)); if (det.sub) hh.appendChild(el('span', null, det.sub));
    h.appendChild(hh);
    var x = el('button', 'pv-x', 'Close'); x.type = 'button'; x.setAttribute('data-fid', 'close');
    x.addEventListener('click', function () { self.closeDrawer(); });
    h.appendChild(x);
    p.appendChild(h);
    if (det.fields) {
      var dl = el('dl', 'pv-df');
      det.fields.forEach(function (f) { dl.appendChild(el('dt', null, f[0])); dl.appendChild(el('dd', null, f[1])); });
      p.appendChild(dl);
    }
    if (det.timeline) {
      p.appendChild(el('h4', 'pv-dt', det.timelineTitle || 'Timeline'));
      var ol = el('ol', 'pv-tl');
      det.timeline.forEach(function (t) {
        var li = el('li'); li.appendChild(el('time', null, t.t)); li.appendChild(el('span', null, t.x)); ol.appendChild(li);
      });
      p.appendChild(ol);
    }
    if (det.note) p.appendChild(el('p', 'pv-dn', det.note));
    var f = this.flowOf(c);
    if (f) {
      var i = f.flow.indexOf(r[f.field]);
      var cur = el('p', 'pv-dn'); cur.appendChild(el('b', null, (f.label || 'Status') + ': ')); cur.appendChild(document.createTextNode(r[f.field]));
      p.appendChild(cur);
      var bt = el('button', 'pv-act pv-act-main', i < 0 ? (c.holdLabel || 'Handled outside this flow') : i >= f.flow.length - 1 ? 'Final stage reached' : (c.advanceLabel || 'Move to next stage'));
      bt.type = 'button'; bt.setAttribute('data-fid', 'adv');
      if (i < 0 || i >= f.flow.length - 1) bt.disabled = true;
      bt.addEventListener('click', function () { self.advance(d.comp, d.rec); });
      p.appendChild(bt);
    }
    wrap.appendChild(p);
    return wrap;
  };
  Preview.prototype.closeDrawer = function () {
    var d = this.drawer;
    this.drawer = null;
    this.render();
    if (d) {
      var b = this.root.querySelector('[data-fid="rec-' + d.comp + '-' + d.rec + '"]');
      if (b) b.focus();
    }
  };

  /* ---------- boot ---------- */
  function mount(root) {
    if (!root || root.pvInstance) return root && root.pvInstance;
    var slug = root.getAttribute('data-preview'), s = document.getElementById('pv-data-' + slug);
    if (!s) return null;
    try {
      root.id = root.id || 'pv-' + slug;
      root.pvInstance = new Preview(root, JSON.parse(s.textContent));
    } catch (err) {
      root.textContent = 'The demo could not be loaded.';
    }
    return root.pvInstance;
  }
  /* A mount marked data-lazy is skipped at load; the page calls AutenfloPreviews.mount(root) when it is shown. */
  window.AutenfloPreviews = { mount: mount };
  function boot() {
    Array.prototype.forEach.call(document.querySelectorAll('.pv[data-preview]:not([data-lazy])'), mount);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
