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
