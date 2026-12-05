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

// Home: banner slideshow. Changes every 10 seconds; pauses while the pointer or keyboard focus is on it,
// while the tab is hidden, or when the pause button is pressed. Starts paused for reduced motion.
(function () {
  var box = document.querySelector('.hero-slides');
  if (!box) return;
  var slides = box.querySelectorAll('.slide');
  var dots = document.querySelectorAll('.hero-nav .dot');
  var pauseBtn = document.querySelector('.hero-pause');
  var interval = Number(box.getAttribute('data-interval')) || 10000;
  var current = 0, timer = null, hovering = false;
  var stopped = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var PAUSE = pauseBtn ? pauseBtn.innerHTML : '';
  var PLAY = '<svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12" fill="currentColor"><path d="M3 1.6v8.8L10.4 6z"/></svg>';
  if (slides.length < 2) { if (pauseBtn) pauseBtn.hidden = true; return; }

  function show(n) {
    current = (n + slides.length) % slides.length;
    for (var i = 0; i < slides.length; i++) {
      slides[i].classList.toggle('is-active', i === current);
      if (dots[i]) {
        if (i === current) dots[i].setAttribute('aria-current', 'true'); else dots[i].removeAttribute('aria-current');
      }
    }
  }
  function schedule() {
    clearTimeout(timer);
    if (!stopped && !hovering && !document.hidden) timer = setTimeout(function () { show(current + 1); schedule(); }, interval);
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
    (function (n) { dots[n].addEventListener('click', function () { show(n); schedule(); }); })(i);
  }
  if (pauseBtn) pauseBtn.addEventListener('click', function () { setStopped(!stopped); });
  box.addEventListener('mouseenter', function () { hovering = true; schedule(); });
  box.addEventListener('mouseleave', function () { hovering = false; schedule(); });
  box.addEventListener('focusin', function () { hovering = true; schedule(); });
  box.addEventListener('focusout', function () { hovering = false; schedule(); });
  document.addEventListener('visibilitychange', schedule);

  // Swipe on touch screens.
  var x0 = null;
  box.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  box.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 40) { show(current + (dx < 0 ? 1 : -1)); schedule(); }
  });

  setStopped(stopped);
})();

// Preview styles: the style bar switches the whole site between the ten looks and remembers the choice.
// (Remove with the style bar once a style is chosen.)
(function () {
  var bar = document.querySelector('.style-bar');
  if (!bar) return;
  var select = bar.querySelector('.sb-select');
  var keys = [];
  for (var i = 0; i < select.options.length; i++) keys.push(select.options[i].value);
  function apply(key) {
    if (keys.indexOf(key) < 0) key = 'original';
    document.documentElement.setAttribute('data-theme', key);
    select.value = key;
    try { localStorage.setItem('kg-style', key); } catch (e) {}
    var fonts = window.KG_FONTS || {};
    var link = document.getElementById('theme-font');
    if (fonts[key]) {
      if (!link) { link = document.createElement('link'); link.rel = 'stylesheet'; link.id = 'theme-font'; document.head.appendChild(link); }
      if (link.getAttribute('href') !== fonts[key]) link.href = fonts[key];
    }
    if (window.history && history.replaceState && /[?&]style=/.test(location.search)) {
      history.replaceState(null, '', location.pathname + location.hash);
    }
  }
  select.value = document.documentElement.getAttribute('data-theme') || 'original';
  select.addEventListener('change', function () { apply(select.value); });
  var steps = bar.querySelectorAll('.sb-step');
  for (var s = 0; s < steps.length; s++) {
    steps[s].addEventListener('click', function () {
      var n = keys.indexOf(select.value) + Number(this.getAttribute('data-step'));
      apply(keys[(n + keys.length) % keys.length]);
    });
  }
})();

// Neon Glass home: the tabs filter the games list.
(function () {
  var box = document.querySelector('.home-variant[data-home="neon"]');
  if (!box) return;
  var tabs = box.querySelectorAll('.ng-tab');
  var rows = box.querySelectorAll('.ng-row');
  for (var i = 0; i < tabs.length; i++) {
    tabs[i].addEventListener('click', function () {
      var which = this.getAttribute('data-tab');
      for (var t = 0; t < tabs.length; t++) tabs[t].setAttribute('aria-pressed', tabs[t] === this ? 'true' : 'false');
      for (var r = 0; r < rows.length; r++) {
        var live = rows[r].getAttribute('data-live') === 'yes';
        rows[r].hidden = !(which === 'all' || (which === 'live' ? live : !live));
      }
    });
  }
})();
