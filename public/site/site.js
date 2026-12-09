// Role: the front door's one enhancement (stage H step H10): choose whose day to follow, and mark the hour you
// are reading in the day strip. Without JavaScript every family's day shows, one after another, and the chooser's
// links jump to each; nothing else depends on this file. No network, no storage beyond the address bar's hash.
(function () {
  'use strict';
  var chips = document.querySelectorAll('.chip[data-family]');
  var days = document.querySelectorAll('article.family');
  if (!chips.length || !days.length) return;

  function familyOf(hash) {
    var id = (hash || '').replace('#', '');
    for (var i = 0; i < days.length; i++) {
      var f = days[i].getAttribute('data-family');
      if (id === f || id.indexOf(f + '-') === 0) return f;
    }
    return null;
  }

  function choose(f, jump) {
    for (var i = 0; i < days.length; i++) days[i].hidden = days[i].getAttribute('data-family') !== f;
    for (var j = 0; j < chips.length; j++) {
      var on = chips[j].getAttribute('data-family') === f;
      chips[j].setAttribute('aria-pressed', on ? 'true' : 'false');
      chips[j].classList.toggle('on', on);
    }
    if (jump) {
      var target = document.getElementById(f);
      if (target) {
        target.scrollIntoView({ block: 'start' });
        var h = target.querySelector('h2');
        if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
      }
    }
  }

  for (var k = 0; k < chips.length; k++) {
    chips[k].setAttribute('role', 'button');
    chips[k].addEventListener('click', function (e) {
      e.preventDefault();
      var f = this.getAttribute('data-family');
      if (history.replaceState) history.replaceState(null, '', '#' + f);
      choose(f, true);
    });
    chips[k].addEventListener('keydown', function (e) {
      if (e.key === ' ') { e.preventDefault(); this.click(); }
    });
  }

  choose(familyOf(location.hash) || days[0].getAttribute('data-family'), false);
  window.addEventListener('hashchange', function () {
    var f = familyOf(location.hash);
    if (f) choose(f, false);
  });

  // The day strip: mark the moment in view. Decorative; nothing moves.
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var id = en.target.id, fam = en.target.closest('article.family');
        if (!fam) return;
        var links = fam.querySelectorAll('.strip a');
        for (var i = 0; i < links.length; i++) {
          var here = links[i].getAttribute('href') === '#' + id;
          links[i].classList.toggle('here', here);
          if (here) links[i].setAttribute('aria-current', 'step'); else links[i].removeAttribute('aria-current');
        }
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    document.querySelectorAll('.moment').forEach(function (m) { io.observe(m); });
  }
})();
