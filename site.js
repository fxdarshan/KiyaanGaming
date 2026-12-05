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

// Header: on phones the menu opens from the menu button and closes with Escape.
(function () {
  var btn = document.querySelector('.menu-toggle');
  var menu = document.getElementById('site-menu');
  if (!btn || !menu) return;
  function set(open) {
    btn.setAttribute('aria-expanded', String(open));
    menu.classList.toggle('open', open);
  }
  btn.addEventListener('click', function () { set(btn.getAttribute('aria-expanded') !== 'true'); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') set(false); });
})();

var REDUCED = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

// Banner slideshow (home and games pages). Changes every 10 seconds. A new slide opens as a growing
// circle from the side it comes from. Pauses while pointed at or focused, while the tab is hidden, or
// with the pause button. Starts paused for reduced motion.
(function () {
  var stage = document.querySelector('.stage');
  if (!stage) return;
  var slides = stage.querySelectorAll('.slide');
  var dots = stage.querySelectorAll('.stage-nav .dot');
  var pauseBtn = stage.querySelector('.stage-pause');
  var interval = Number(stage.getAttribute('data-interval')) || 10000;
  var current = 0, timer = null, hovering = false, busy = false;
  var stopped = REDUCED;
  var PAUSE = pauseBtn ? pauseBtn.innerHTML : '';
  var PLAY = '<svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12" fill="currentColor"><path d="M3 1.6v8.8L10.4 6z"/></svg>';
  if (slides.length < 2) return;
  var circles = window.CSS && CSS.supports && CSS.supports('clip-path', 'circle(10% at 0 0)');

  function mark(n) {
    for (var i = 0; i < dots.length; i++) {
      if (i === n) dots[i].setAttribute('aria-current', 'true'); else dots[i].removeAttribute('aria-current');
    }
  }
  function show(n, from) {
    n = (n + slides.length) % slides.length;
    if (n === current || busy) return;
    var old = slides[current], next = slides[n];
    current = n; mark(n);
    if (REDUCED || !circles) {
      old.classList.remove('is-active'); next.classList.add('is-active');
      return;
    }
    busy = true;
    var x = from === 'left' ? '0%' : '100%';
    next.style.transition = 'none';
    next.style.clipPath = 'circle(0% at ' + x + ' 50%)';
    next.classList.add('is-entering');
    next.getBoundingClientRect();
    next.style.transition = 'clip-path 0.9s cubic-bezier(.6, 0, .2, 1)';
    next.style.clipPath = 'circle(150% at ' + x + ' 50%)';
    var done = false;
    function finish() {
      if (done) return; done = true;
      old.classList.remove('is-active');
      next.classList.add('is-active'); next.classList.remove('is-entering');
      next.style.transition = ''; next.style.clipPath = '';
      busy = false;
    }
    next.addEventListener('transitionend', finish, { once: true });
    setTimeout(finish, 1100);
  }
  function schedule() {
    clearTimeout(timer);
    if (!stopped && !hovering && !document.hidden) timer = setTimeout(function () { show(current + 1, 'right'); schedule(); }, interval);
  }
  function setStopped(v) {
    stopped = v;
    if (pauseBtn) {
      pauseBtn.innerHTML = v ? PLAY : PAUSE;
      pauseBtn.setAttribute('aria-label', v ? 'Play slideshow' : 'Pause slideshow');
    }
    schedule();
  }
  for (var i = 0; i < dots.length; i++) {
    (function (n) { dots[n].addEventListener('click', function () { show(n, n < current ? 'left' : 'right'); schedule(); }); })(i);
  }
  stage.querySelector('.stage-arrow.prev').addEventListener('click', function () { show(current - 1, 'left'); schedule(); });
  stage.querySelector('.stage-arrow.next').addEventListener('click', function () { show(current + 1, 'right'); schedule(); });
  if (pauseBtn) pauseBtn.addEventListener('click', function () { setStopped(!stopped); });
  stage.addEventListener('mouseenter', function () { hovering = true; schedule(); });
  stage.addEventListener('mouseleave', function () { hovering = false; schedule(); });
  stage.addEventListener('focusin', function () { hovering = true; schedule(); });
  stage.addEventListener('focusout', function () { hovering = false; schedule(); });
  stage.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft') { show(current - 1, 'left'); schedule(); }
    if (e.key === 'ArrowRight') { show(current + 1, 'right'); schedule(); }
  });
  document.addEventListener('visibilitychange', schedule);
  var x0 = null;
  stage.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  stage.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 40) { show(current + (dx < 0 ? 1 : -1), dx < 0 ? 'right' : 'left'); schedule(); }
  });
  setStopped(stopped);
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
      // A row that scrolls sideways (phones) shows all its tiles together.
      var group = en.target.parentElement && en.target.parentElement.classList.contains('release-row')
        ? en.target.parentElement.children : [en.target];
      for (var k = 0; k < group.length; k++) { group[k].classList.add('in'); io.unobserve(group[k]); }
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  for (var j = 0; j < items.length; j++) io.observe(items[j]);
})();

// Game tiles: tilt toward the pointer; on the home page the background glow takes the tile's colour.
(function () {
  var tiles = document.querySelectorAll('.tile');
  var releases = document.querySelector('.releases');
  var fine = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  for (var i = 0; i < tiles.length; i++) {
    (function (t) {
      function glow() { if (releases && releases.contains(t)) releases.style.setProperty('--glow', t.style.getPropertyValue('--glow')); }
      t.addEventListener('mouseenter', glow);
      t.addEventListener('focus', glow);
      if (!fine || REDUCED) return;
      t.addEventListener('mousemove', function (e) {
        var r = t.getBoundingClientRect();
        var px = (e.clientX - r.left) / r.width - 0.5, py = (e.clientY - r.top) / r.height - 0.5;
        t.style.setProperty('--ry', (px * 10).toFixed(2) + 'deg');
        t.style.setProperty('--rx', (-py * 10).toFixed(2) + 'deg');
      });
      t.addEventListener('mouseleave', function () { t.style.setProperty('--rx', '0deg'); t.style.setProperty('--ry', '0deg'); });
    })(tiles[i]);
  }
})();

// Home: "More than games" tabs (arrow keys move between tabs).
(function () {
  var list = document.querySelector('.tabs[role="tablist"]');
  if (!list) return;
  var tabs = list.querySelectorAll('[role="tab"]');
  function select(n, focus) {
    for (var i = 0; i < tabs.length; i++) {
      var on = i === n;
      tabs[i].setAttribute('aria-selected', String(on));
      tabs[i].tabIndex = on ? 0 : -1;
      document.getElementById(tabs[i].getAttribute('aria-controls')).hidden = !on;
    }
    if (focus) tabs[n].focus();
  }
  for (var i = 0; i < tabs.length; i++) {
    (function (n) {
      tabs[n].addEventListener('click', function () { select(n); });
      tabs[n].addEventListener('keydown', function (e) {
        if (e.key === 'ArrowRight') select((n + 1) % tabs.length, true);
        if (e.key === 'ArrowLeft') select((n - 1 + tabs.length) % tabs.length, true);
      });
    })(i);
  }
})();

// Games page: find a game by name, and sort the list.
(function () {
  var grid = document.querySelector('.lobby .lobby-grid');
  var find = document.getElementById('find-game');
  var sort = document.getElementById('sort-games');
  if (!grid || !find || !sort) return;
  var empty = document.querySelector('.lobby-empty');
  var items = Array.prototype.slice.call(grid.children);
  function apply() {
    var q = find.value.trim().toLowerCase(), shown = 0;
    var by = sort.value;
    items.slice().sort(function (a, b) {
      if (by === 'name') return a.getAttribute('data-name').localeCompare(b.getAttribute('data-name'));
      if (by === 'demo' && a.getAttribute('data-demo') !== b.getAttribute('data-demo')) return b.getAttribute('data-demo') - a.getAttribute('data-demo');
      return a.getAttribute('data-order') - b.getAttribute('data-order');
    }).forEach(function (el) {
      var match = !q || el.getAttribute('data-name').indexOf(q) !== -1;
      el.hidden = !match;
      if (match) { shown++; el.classList.add('in'); }
      grid.appendChild(el);
    });
    if (empty) empty.hidden = shown > 0;
  }
  find.addEventListener('input', apply);
  sort.addEventListener('change', apply);
})();
