/* Pocket Conquest — End Turn button: press-and-hold to confirm */
(function () {
  var btn = document.getElementById('endTurnBtn');
  if (!btn) return;

  var HOLD_MS = 700;
  var holding = false;
  var startTime = 0;
  var raf = 0;
  var fired = false;

  function setRing(deg) {
    btn.style.setProperty('--hold-deg', deg.toFixed(1) + 'deg');
  }

  function tick() {
    if (!holding) return;
    var elapsed = performance.now() - startTime;
    var pct = Math.min(1, elapsed / HOLD_MS);
    setRing(pct * 360);
    if (pct >= 1) {
      release(true);
      return;
    }
    raf = requestAnimationFrame(tick);
  }

  function press() {
    if (fired) return;
    holding = true;
    startTime = performance.now();
    btn.classList.add('holding');
    cancelAnimationFrame(raf);
    raf = requestAnimationFrame(tick);
  }

  function release(triggered) {
    if (!holding) return;
    holding = false;
    cancelAnimationFrame(raf);
    btn.classList.remove('holding');
    setRing(0);
    if (triggered) {
      fired = true;
      btn.classList.add('fired');
      btn.dispatchEvent(new CustomEvent('endturnconfirm', { bubbles: true }));
      setTimeout(function () { btn.classList.remove('fired'); fired = false; }, 450);
    }
  }

  // Pointer events cover mouse + touch + pen
  btn.addEventListener('pointerdown', function (e) {
    e.preventDefault();
    try { btn.setPointerCapture(e.pointerId); } catch (_) {}
    press();
  });
  btn.addEventListener('pointerup', function (e) {
    e.preventDefault();
    release(false);
  });
  btn.addEventListener('pointercancel', function () { release(false); });
  btn.addEventListener('pointerleave', function () { release(false); });
  btn.addEventListener('contextmenu', function (e) { e.preventDefault(); });

  // Keyboard accessibility: Enter/Space = hold via keydown/keyup
  btn.addEventListener('keydown', function (e) {
    if ((e.key === 'Enter' || e.key === ' ') && !e.repeat) { e.preventDefault(); press(); }
  });
  btn.addEventListener('keyup', function (e) {
    if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); release(false); }
  });
})();
