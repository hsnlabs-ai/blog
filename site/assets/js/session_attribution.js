(function () {
  var ATTR_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'li_fat_id', 'fbclid'];
  var SESSION_TTL_MS = 30 * 60 * 1000;
  var FIRST_PARTY_HOSTS = { 'hsnlabs.ai': 1, 'www.hsnlabs.ai': 1, 'localhost': 1, '127.0.0.1': 1 };

  function normPath(raw) {
    if (!raw) return '/blog/';
    var p = String(raw).split('#')[0].split('?')[0].toLowerCase().replace(/\/+/g, '/');
    if (p.charAt(0) !== '/') p = '/' + p;
    if (p.slice(-11) === '/index.html') p = p.slice(0, -10) || '/';
    else if (p === '/index.html') p = '/';
    if (p.slice(-1) !== '/' && !/\.(html|xml|json|pdf|txt)$/i.test(p)) p += '/';
    return p;
  }

  function cleanRef(raw) {
    if (!raw) return '';
    try {
      var u = new URL(String(raw));
      var h = (u.hostname || '').toLowerCase();
      if (FIRST_PARTY_HOSTS[h]) return '';
      return (u.protocol.toLowerCase() + '//' + u.host.toLowerCase() + u.pathname.toLowerCase().replace(/\/+/g, '/')).slice(0, 300);
    } catch (_) {
      return String(raw).split('#')[0].split('?')[0].slice(0, 300);
    }
  }

  function loadSession() {
    var now = Date.now();
    var sess = null;
    try { sess = JSON.parse(localStorage.getItem('__hsnWebSession') || 'null'); } catch (_) {}
    if (!sess || !sess.ts || (now - sess.ts) > SESSION_TTL_MS) {
      var ss = {};
      try { ss = JSON.parse(sessionStorage.getItem('__hsnAttr') || '{}'); } catch (_) {}
      sess = {
        ts: now,
        landing_page: ss.landing_page || normPath(window.location.pathname),
        initial_referrer: ss.initial_referrer || cleanRef(document.referrer)
      };
      ATTR_KEYS.forEach(function (k) { if (ss[k]) sess[k] = ss[k]; });
    } else {
      sess.ts = now;
    }
    try {
      var qs = new URLSearchParams(window.location.search);
      ATTR_KEYS.forEach(function (k) {
        var v = qs.get(k);
        if (v) sess[k] = v;
      });
    } catch (_) {}
    try { localStorage.setItem('__hsnWebSession', JSON.stringify(sess)); } catch (_) {}
    try { sessionStorage.setItem('__hsnAttr', JSON.stringify(sess)); } catch (_) {}
    return sess;
  }

  loadSession();

  if (!window.__hsnFunnelAdvanceBound) {
    window.__hsnFunnelAdvanceBound = true;
    document.addEventListener('click', function (event) {
      var link = event.target && event.target.closest ? event.target.closest('a[href]') : null;
      if (!link || link.hasAttribute('data-canvas-cta')) return;
      var href = String(link.getAttribute('href') || '');
      if (href.indexOf('luma.com') !== -1) {
        if (typeof window.gtag === 'function') {
          window.gtag('event', 'webinar_cta_click', {
            target_url: href,
            source_page: normPath(window.location.pathname),
            transport_type: 'beacon'
          });
        }
        return;
      }
      if (href.indexOf('/assessment') === -1 && href.indexOf('/canvas') === -1) return;
      if (typeof window.gtag === 'function') {
        window.gtag('event', 'funnel_advance', {
          target_step: href.indexOf('/canvas') !== -1 ? 'canvas' : 'assessment',
          source_page: normPath(window.location.pathname),
          transport_type: 'beacon'
        });
      }
    });
  }
})();
