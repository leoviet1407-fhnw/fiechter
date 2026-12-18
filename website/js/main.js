// Mobile menu toggle (icons from Hugeicons swap via aria-expanded in CSS)
(function () {
  var btn = document.querySelector('.menu-toggle');
  var nav = document.getElementById('nav');
  if (!btn || !nav) return;
  btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.setAttribute('aria-label', open ? 'Menü schliessen' : 'Menü öffnen');
  });
})();

// Appointment form (mockup): opens the visitor's e-mail program with the request filled in.
// Replace with a real form handler (e.g. a WordPress form plugin) when going live.
(function () {
  var form = document.getElementById('booking');
  if (!form) return;
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = new FormData(form);
    var body = [
      'Name: ' + (d.get('name') || ''),
      'Telefon: ' + (d.get('phone') || ''),
      'E-Mail: ' + (d.get('email') || ''),
      'Thema: ' + (d.get('topic') || ''),
      'Wunschdatum: ' + (d.get('date') || ''),
      '',
      d.get('message') || ''
    ].join('\n');
    window.location.href = 'mailto:info@fiechter.ch?subject=' +
      encodeURIComponent('Terminanfrage: ' + (d.get('topic') || 'Beratung')) +
      '&body=' + encodeURIComponent(body);
  });
})();

// Home film: pause/play button; respects "reduce motion" (shows the poster frame instead).
(function () {
  var v = document.getElementById('hero-video');
  var b = document.querySelector('.video-toggle');
  if (!v || !b) return;
  function sync() {
    b.classList.toggle('paused', v.paused);
    b.setAttribute('aria-label', v.paused ? 'Video abspielen' : 'Video pausieren');
  }
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    v.removeAttribute('autoplay');
    v.pause();
  }
  b.addEventListener('click', function () { if (v.paused) { v.play(); } else { v.pause(); } });
  v.addEventListener('play', sync);
  v.addEventListener('pause', sync);
  sync();
})();
