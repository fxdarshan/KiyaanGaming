// Contact page: pre-select the game from the address (contact.html?game=slug)
// and explain that the preview form is not connected yet.
(function () {
  var form = document.getElementById('enquiry-form');
  if (!form) return;

  var game = new URLSearchParams(window.location.search).get('game');
  var gameField = document.getElementById('game');
  var interest = document.getElementById('interest');
  if (game && gameField) {
    for (var i = 0; i < gameField.options.length; i++) {
      if (gameField.options[i].value === game) {
        gameField.value = game;
        if (interest) interest.value = 'game';
        break;
      }
    }
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    var status = document.getElementById('form-status');
    if (status) {
      status.hidden = false;
      status.focus();
    }
  });
})();

// Game page: load the playable demo into its frame only when a Play demo button is pressed.
(function () {
  var frame = document.querySelector('.demo-frame');
  if (!frame) return;
  function start() {
    if (frame.querySelector('iframe')) return;
    var game = document.createElement('iframe');
    game.src = frame.getAttribute('data-src');
    game.title = frame.getAttribute('data-title');
    game.allow = 'autoplay; fullscreen';
    frame.appendChild(game);
    frame.classList.add('playing');
    game.focus();
  }
  var buttons = document.querySelectorAll('[data-demo-start]');
  for (var i = 0; i < buttons.length; i++) buttons[i].addEventListener('click', start);
})();

var REDUCED = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var ROOT = document.documentElement;

// Loading screen. First visit: the bar follows the pictures and fonts as they download, then the logo
// appears and the page fades in. Later pages (same visit) show the logo briefly.
(function () {
  var loader = document.querySelector('.loader');
  if (!loader) { ROOT.classList.add('loaded'); return; }
  var quick = ROOT.classList.contains('quick') || REDUCED;
  var fill = loader.querySelector('.loader-bar');
  var pct = loader.querySelector('.loader-pct');
  var shown = 0, target = 0, done = false;
  function finish() {
    if (done) return; done = true;
    try { sessionStorage.setItem('kg-loaded', '1'); } catch (e) {}
    if (quick) { setTimeout(function () { ROOT.classList.add('loaded'); }, 350); return; }
    loader.classList.add('reveal-logo');
    setTimeout(function () { ROOT.classList.add('loaded'); }, 900);
  }
  if (quick) {
    if (document.readyState === 'complete') finish(); else window.addEventListener('load', finish);
    setTimeout(finish, 2500);
    return;
  }
  // Count the pictures that load straight away (not the lazy ones further down the page).
  var imgs = Array.prototype.filter.call(document.images, function (im) { return im.loading !== 'lazy' && !loader.contains(im); });
  var total = imgs.length + 1, got = 0;
  function tick() { got++; target = Math.min(100, Math.round(got / total * 100)); }
  imgs.forEach(function (im) {
    if (im.complete) tick(); else { im.addEventListener('load', tick); im.addEventListener('error', tick); }
  });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(tick); else tick();
  (function step() {
    if (shown < target) shown = Math.min(target, shown + Math.max(1, Math.round((target - shown) / 6)));
    loader.style.setProperty('--p', shown + '%');
    if (pct) pct.textContent = shown + '%';
    if (shown >= 100) { setTimeout(finish, 250); return; }
    requestAnimationFrame(step);
  })();
  window.addEventListener('load', function () { target = 100; });
  setTimeout(function () { target = 100; }, 5000);
})();

// Moving to another page of the site: the logo screen fades in first, then the next page opens.
(function () {
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if (a.target && a.target !== '_self') return;
    var url = new URL(a.href, location.href);
    if (url.origin !== location.origin || /^(mailto|tel):/.test(a.href)) return;
    if (url.pathname === location.pathname && url.search === location.search) return;
    if (!/\.html$|\/$/.test(url.pathname)) return;
    e.preventDefault();
    ROOT.classList.add('leaving');
    setTimeout(function () { location.href = a.href; }, REDUCED ? 0 : 260);
  });
  window.addEventListener('pageshow', function (e) { if (e.persisted) { ROOT.classList.remove('leaving'); ROOT.classList.add('loaded'); } });
})();

// Header: turns solid once the page scrolls. The Menu button opens the navigation panel.
(function () {
  var header = document.querySelector('.site-header');
  if (!header) return;
  function onScroll() { header.classList.toggle('solid', window.scrollY > 24 || !document.body.classList.contains('home')); }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });
  var btn = header.querySelector('.menu-btn'), panel = document.getElementById('site-menu');
  if (!btn || !panel) return;
  var label = btn.querySelector('.menu-label');
  function set(open) {
    btn.setAttribute('aria-expanded', String(open));
    panel.hidden = !open;
    if (label) label.textContent = open ? 'Close' : 'Menu';
    header.classList.toggle('menu-open', open);
    if (open) { header.classList.add('solid'); var first = panel.querySelector('a'); if (first) first.focus(); }
    else onScroll();
  }
  btn.addEventListener('click', function () { set(panel.hidden); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) { set(false); btn.focus(); } });
  document.addEventListener('click', function (e) { if (!panel.hidden && !header.contains(e.target)) set(false); });
})();

// Home: the "Now playable" card steps through the demos (by itself every 6 seconds, or with the arrows).
(function () {
  var card = document.querySelector('.now-card');
  if (!card) return;
  var items = card.querySelectorAll('.now-item'), count = card.querySelector('.now-count');
  var n = 0, timer = null;
  function show(k) {
    n = (k + items.length) % items.length;
    for (var i = 0; i < items.length; i++) items[i].hidden = i !== n;
    if (count) count.textContent = (n + 1) + ' / ' + items.length;
  }
  function auto() { clearInterval(timer); if (!REDUCED) timer = setInterval(function () { show(n + 1); }, 6000); }
  card.querySelectorAll('[data-now]').forEach(function (b) {
    b.addEventListener('click', function () { show(n + Number(b.getAttribute('data-now'))); auto(); });
  });
  card.addEventListener('mouseenter', function () { clearInterval(timer); });
  card.addEventListener('mouseleave', auto);
  auto();
})();

// Home: the arrows beside "Latest updates" scroll the row of cards.
(function () {
  var row = document.querySelector('.ucard-row');
  if (!row) return;
  document.querySelectorAll('[data-row]').forEach(function (b) {
    b.addEventListener('click', function () {
      var card = row.querySelector('.ucard');
      var step = card ? card.getBoundingClientRect().width + 16 : 300;
      row.scrollBy({ left: Number(b.getAttribute('data-row')) * step, behavior: REDUCED ? 'auto' : 'smooth' });
    });
  });
})();

// Sections fade up as they come into view.
(function () {
  var items = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window)) {
    for (var i = 0; i < items.length; i++) items[i].classList.add('in');
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      // A row that scrolls sideways shows all its cards together.
      var parent = en.target.parentElement;
      var group = parent && parent.classList.contains('ucard-row') ? parent.children : [en.target];
      for (var k = 0; k < group.length; k++) { group[k].classList.add('in'); io.unobserve(group[k]); }
    });
  }, { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
  for (var j = 0; j < items.length; j++) io.observe(items[j]);
})();

// Games page: filter by theme and status, and search by name.
(function () {
  var theme = document.getElementById('f-theme'), status = document.getElementById('f-status'), search = document.getElementById('f-search');
  var grid = document.querySelector('.card-grid.lobby');
  if (!grid || !theme || !status || !search) return;
  var empty = document.querySelector('.empty');
  var cards = grid.querySelectorAll('.gcard');
  function apply() {
    var t = theme.value, s = status.value, q = search.value.trim().toLowerCase(), shown = 0, filtering = !!(t || s || q);
    for (var i = 0; i < cards.length; i++) {
      var c = cards[i];
      var ok = (!t || c.getAttribute('data-theme') === t) && (!s || c.getAttribute('data-status') === s) && (!q || c.getAttribute('data-name').indexOf(q) !== -1);
      c.hidden = !ok;
      c.classList.toggle('big', i === 0 && !filtering);
      if (ok) { shown++; c.classList.add('in'); }
    }
    if (empty) empty.hidden = shown > 0;
  }
  [theme, status].forEach(function (el) { el.addEventListener('change', apply); });
  search.addEventListener('input', apply);
})();
