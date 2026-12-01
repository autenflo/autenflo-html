/* Autenflo training enquiry form (Hinglish page).
   Mode "endpoint": POST with fetch and show success only on a 2xx response; otherwise show a visible error.
   Mode "app": opens a prefilled WhatsApp message or email in the visitor's own app. It never shows a "submitted" message. Same rules as the Contact form. */
(function () {
  var f = document.getElementById('training-form');
  if (!f) return;
  var mode = f.getAttribute('data-mode'), st = f.querySelector('.ct-status');
  function say(msg, kind) { st.hidden = false; st.className = 'ct-status ' + kind; st.textContent = msg; }
  function val(n) { var el = f.elements[n]; return el ? (el.value || '').trim() : ''; }
  function isBot() { return !!val('bot-field'); }

  if (mode === 'endpoint') {
    var btn = f.querySelector('button[type=submit]');
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      if (isBot()) return;
      btn.disabled = true; say('Aapki request bheji ja rahi hai...', 'info');
      fetch(f.getAttribute('data-endpoint'), { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } })
        .then(function (r) {
          if (r.status >= 200 && r.status < 300) { f.reset(); say('Shukriya. Aapki request mil gayi hai. Hum diye gaye phone number par sampark karenge.', 'ok'); }
          else say('Request nahi bheji ja saki (error ' + r.status + '). Dobara try karein, ya ' + f.getAttribute('data-mail') + ' par likhein, ya WhatsApp par message karein.', 'err');
        })
        .catch(function () { say('Request nahi bheji ja saki. Internet check karke dobara try karein, ya ' + f.getAttribute('data-mail') + ' par likhein, ya WhatsApp par message karein.', 'err'); })
        .then(function () { btn.disabled = false; });
    });
    return;
  }

  function text() {
    return ['Namaste autenflo, mujhe AI Training ke baare me baat karni hai.', '', 'Naam: ' + val('name'), 'Institution ka naam aur type: ' + val('institution'),
            'Phone: ' + val('phone')].concat(val('count') ? ['Students ya staff ki sankhya: ' + val('count')] : []).join('\n');
  }
  function open(url) { var a = document.createElement('a'); a.href = url; a.target = '_blank'; a.rel = 'noopener'; document.body.appendChild(a); a.click(); a.remove(); }
  function go(kind) {
    if (isBot()) return;
    if (!f.reportValidity()) return;
    if (kind === 'mail') {
      location.href = 'mailto:' + f.getAttribute('data-mail') + '?subject=' + encodeURIComponent('AI Training enquiry') + '&body=' + encodeURIComponent(text());
      say('Aapka email app aapki details ke saath khulna chahiye. Abhi tak kuch bheja nahi gaya hai: email app me send dabayein. Agar kuch nahi khula, to ' + f.getAttribute('data-mail') + ' par likhein.', 'info');
    } else {
      if (window.gtag) gtag('event', 'whatsapp_click', { page_path: location.pathname, link_text: 'training form' });
      open('https://wa.me/' + f.getAttribute('data-wa') + '?text=' + encodeURIComponent(text()));
      say('WhatsApp aapki details ke saath khulna chahiye. Abhi tak kuch bheja nahi gaya hai: WhatsApp me send dabayein. Agar kuch nahi khula, to is page par diya WhatsApp number use karein.', 'info');
    }
  }
  f.addEventListener('submit', function (e) { e.preventDefault(); go('wa'); });
  var m = f.querySelector('[data-app=mail]');
  if (m) m.addEventListener('click', function () { go('mail'); });
})();
