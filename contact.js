/* Autenflo contact form.
   Mode "endpoint": POST the form with fetch and show success only on a 2xx response; otherwise show a visible error.
   Mode "app": opens a prefilled WhatsApp message or email in the visitor's own app. It never shows a "submitted" message. */
(function () {
  var f = document.getElementById('demo-form');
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
      btn.disabled = true; say('Sending your request...', 'info');
      fetch(f.getAttribute('data-endpoint'), { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } })
        .then(function (r) {
          if (r.status >= 200 && r.status < 300) { f.reset(); say('Thank you. Your request was received and we will reply to the email address you gave.', 'ok'); }
          else say('Your request could not be sent (error ' + r.status + '). Please try again, or write to ' + f.getAttribute('data-mail') + ' or message us on WhatsApp.', 'err');
        })
        .catch(function () { say('Your request could not be sent. Check your connection and try again, or write to ' + f.getAttribute('data-mail') + ' or message us on WhatsApp.', 'err'); })
        .then(function () { btn.disabled = false; });
    });
    return;
  }

  function text() {
    return ['Hello Autenflo, I would like to book a demo.', '', 'Name: ' + val('name'), 'Work email: ' + val('email'), 'Company: ' + val('company'),
            'Industry: ' + val('industry'), 'Product interest: ' + val('product')].concat(val('message') ? ['Message: ' + val('message')] : []).join('\n');
  }
  function open(url) { var a = document.createElement('a'); a.href = url; a.target = '_blank'; a.rel = 'noopener'; document.body.appendChild(a); a.click(); a.remove(); }
  function go(kind) {
    if (isBot()) return;
    if (!f.reportValidity()) return;
    if (kind === 'mail') {
      location.href = 'mailto:' + f.getAttribute('data-mail') + '?subject=' + encodeURIComponent('Autenflo demo request') + '&body=' + encodeURIComponent(text());
      say('Your email app should now open with your details filled in. Nothing has been sent yet: press send in your email app. If nothing opened, write to ' + f.getAttribute('data-mail') + '.', 'info');
    } else {
      if (window.gtag) gtag('event', 'whatsapp_click', { page_path: location.pathname, link_text: 'demo form' });
      open('https://wa.me/' + f.getAttribute('data-wa') + '?text=' + encodeURIComponent(text()));
      say('WhatsApp should now open with your details filled in. Nothing has been sent yet: press send in WhatsApp. If nothing opened, use the WhatsApp number on this page.', 'info');
    }
  }
  f.addEventListener('submit', function (e) { e.preventDefault(); go('wa'); });
  var m = f.querySelector('[data-app=mail]');
  if (m) m.addEventListener('click', function () { go('mail'); });
})();
