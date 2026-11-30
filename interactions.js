/* ===========================================================
   ARTEFEKT — lekka warstwa interakcji
   Uzupełnia script.js bez dublowania animacji i popupów.
   =========================================================== */
(function () {
  'use strict';

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var root = document.documentElement;
  var body = document.body;

  var progress = null;
  if (!reduce) {
    progress = document.createElement('div');
    progress.className = 'fx-progress';
    progress.setAttribute('aria-hidden', 'true');
    body.appendChild(progress);
  }

  var scrollTicking = false;

  function onScrollFrame() {
    scrollTicking = false;
    var y = window.pageYOffset || root.scrollTop || 0;

    if (progress) {
      var max = root.scrollHeight - window.innerHeight;
      progress.style.setProperty('--fx-progress', max > 0 ? Math.min(1, y / max).toFixed(4) : '0');
    }
  }

  function onScroll() {
    if (scrollTicking) return;
    scrollTicking = true;
    if (window.requestAnimationFrame) window.requestAnimationFrame(onScrollFrame);
    else onScrollFrame();
  }

  if (progress) {
    window.addEventListener('scroll', onScroll, { passive: true });
    onScrollFrame();
  }

})();
