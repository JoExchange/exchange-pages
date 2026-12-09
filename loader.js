/*!
 * The Exchange Noosa — hosted content loader.
 * Paste into a GHL Custom HTML/JS element:
 *   <div data-xp-page="privacy"></div>
 *   <script src="https://YOUR-USERNAME.github.io/exchange-pages/loader.js" defer></script>
 * The page name matches a file in /pages (privacy, work-exchange-terms, ...).
 */
(function () {
  var me = document.currentScript || document.querySelector('script[src*="exchange-pages/loader.js"]');
  var base = me ? me.src.replace(/loader\.js(\?.*)?$/, '') : '';
  var bust = '?v=' + Math.floor(Date.now() / 60000); // refresh at most once a minute

  function once(id, make) { if (!document.getElementById(id)) document.head.appendChild(make()); }
  once('xp-fonts', function () {
    var l = document.createElement('link'); l.id = 'xp-fonts'; l.rel = 'stylesheet';
    l.href = 'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600;700&family=Playfair+Display:wght@500;600&display=swap';
    return l;
  });
  once('xp-styles', function () {
    var l = document.createElement('link'); l.id = 'xp-styles'; l.rel = 'stylesheet';
    l.href = base + 'styles.css' + bust; return l;
  });

  function load(el) {
    var page = (el.getAttribute('data-xp-page') || '').replace(/[^a-z0-9-]/gi, '');
    if (!page || el.getAttribute('data-xp-loaded')) return;
    el.setAttribute('data-xp-loaded', '1');
    el.classList.add('xp');
    fetch(base + 'pages/' + page + '.html' + bust, { cache: 'no-cache' })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); })
      .then(function (html) {
        el.innerHTML = html;
        if (location.hash) { var t = document.getElementById(location.hash.slice(1)); if (t) t.scrollIntoView(); }
      })
      .catch(function () {
        el.innerHTML = '<p class="xp-fallback">This page didn\'t load. Please refresh, or email ' +
          '<a href="mailto:hello@theexchangenoosa.com.au">hello@theexchangenoosa.com.au</a> and we\'ll send it to you.</p>';
      });
  }
  function run() { Array.prototype.forEach.call(document.querySelectorAll('[data-xp-page]'), load); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
