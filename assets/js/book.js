/* Page-turning reader for book.html.
   Spread mode: `cur` = number of leaves turned (0 = closed on the cover,
   N = closed on the back cover). Click a page or drag its edge to turn it;
   arrow keys, swipe and the bottom bar also work.
   Single mode (phones / portrait): one page at a time, `pos` = page index. */
(function () {
  var book = document.getElementById('book');
  if (!book) return;
  var leaves = Array.prototype.slice.call(book.querySelectorAll('.leaf'));
  var faces = [];
  leaves.forEach(function (l) { faces.push(l.children[0], l.children[1]); });
  var N = leaves.length, P = faces.length;
  var folio = document.querySelector('.bk__folio');
  var btnPrev = document.querySelector('[data-act="prev"]');
  var btnNext = document.querySelector('[data-act="next"]');
  var single = window.matchMedia('(max-width:760px), (max-aspect-ratio:1/1)');
  var cur = 0, pos = 0, busy = 0;
  var DUR = 800;

  /* ---------- lazy images: load pages near the current opening */
  var loaded = {};
  function load(i) {
    if (i < 0 || i >= P) return;
    var pg = faces[i].querySelector('[data-src]');
    if (!pg || loaded[i]) return;
    loaded[i] = 1;
    pg.style.backgroundImage = 'url("' + pg.getAttribute('data-src') + '")';
  }
  function loadAround(page) { for (var k = -4; k <= 5; k++) load(page + k); }

  /* ---------- spread mode */
  function stack() {
    leaves.forEach(function (l, i) {
      var f = i < cur;
      l.classList.toggle('is-flipped', f);
      l.style.zIndex = f ? i + 1 : N - i;
    });
    book.classList.toggle('is-closed-front', cur === 0);
    book.classList.toggle('is-closed-back', cur === N);
  }
  function turn(target, fast) {
    target = Math.max(0, Math.min(N, target));
    if (target === cur || busy) return;
    var fwd = target > cur, from = cur, steps = Math.abs(target - cur);
    var gap = steps > 1 ? Math.min(90, 500 / steps) : 0;
    busy = 1;
    for (var s = 0; s < steps; s++) {
      (function (s) {
        var i = fwd ? from + s : from - 1 - s;
        var l = leaves[i];
        setTimeout(function () {
          l.style.zIndex = 2 * N + s;
          l.classList.add('is-turning');
          l.classList.toggle('is-flipped', fwd);
          setTimeout(function () { l.classList.remove('is-turning'); }, DUR);
        }, s * gap);
      })(s);
    }
    cur = target;
    book.classList.toggle('is-closed-front', cur === 0);
    book.classList.toggle('is-closed-back', cur === N);
    loadAround(2 * cur - 1);
    update();
    setTimeout(function () { busy = 0; stack(); }, DUR + (steps - 1) * gap + 20);
  }

  /* ---------- single mode */
  function show(p) {
    pos = Math.max(0, Math.min(P - 1, p));
    faces.forEach(function (f, i) { f.classList.toggle('is-current', i === pos); });
    leaves.forEach(function (l, i) { l.style.zIndex = (i === pos >> 1) ? 5 : 1; });
    loadAround(pos);
    update();
  }

  /* ---------- shared */
  function update() {
    var txt, atStart, atEnd;
    if (single.matches) {
      txt = pos === 0 ? 'Cover' : pos === P - 1 ? 'Back cover' : pos + ' / ' + (P - 2);
      atStart = pos === 0; atEnd = pos === P - 1;
      history.replaceState(null, '', '#' + pos);
    } else {
      txt = cur === 0 ? 'Cover' : cur === N ? 'Back cover' : (2 * cur - 1) + '–' + (2 * cur) + ' / ' + (P - 2);
      atStart = cur === 0; atEnd = cur === N;
      history.replaceState(null, '', '#' + (cur === 0 ? 0 : 2 * cur - 1));
    }
    folio.textContent = txt;
    btnPrev.disabled = atStart; btnNext.disabled = atEnd;
  }
  function next() { single.matches ? show(pos + 1) : turn(cur + 1); }
  function prev() { single.matches ? show(pos - 1) : turn(cur - 1); }
  function setMode() {
    var p = single.matches ? (cur === 0 ? 0 : 2 * cur - 1) : pos;
    faces.forEach(function (f) { f.classList.remove('is-current'); });
    if (single.matches) show(p);
    else { cur = Math.floor((p + 1) / 2); stack(); loadAround(2 * cur - 1); update(); }
  }

  /* ---------- drag the page corner (spread mode), click, swipe */
  var drag = null;
  book.addEventListener('pointerdown', function (ev) {
    if (ev.button !== 0 || busy || drag) return;
    if (ev.target.closest('a')) return;
    var r = book.getBoundingClientRect();
    var right = ev.clientX > r.left + r.width / 2;
    drag = { x: ev.clientX, y: ev.clientY, t: Date.now(), right: right, moved: false, w: r.width, leaf: null };
    if (!single.matches) {
      var i = right ? cur : cur - 1;
      if (i >= 0 && i < N) drag.leaf = leaves[i];
    }
  });
  window.addEventListener('pointermove', function (ev) {
    if (!drag) return;
    var dx = ev.clientX - drag.x;
    if (!drag.moved && Math.abs(dx) < 6) return;
    drag.moved = true;
    if (single.matches || !drag.leaf) return;
    var l = drag.leaf;
    var f = drag.right ? Math.min(1, Math.max(0, -dx / drag.w)) : 1 - Math.min(1, Math.max(0, dx / drag.w));
    l.style.transition = 'none';
    l.style.zIndex = 3 * N;
    l.style.transform = 'perspective(2600px) rotateY(' + (-180 * f) + 'deg)';
    drag.f = f;
  });
  window.addEventListener('pointercancel', function () {
    if (drag && drag.leaf) { drag.leaf.style.transition = ''; drag.leaf.style.transform = ''; setTimeout(stack, DUR); }
    drag = null;
  });
  window.addEventListener('pointerup', function (ev) {
    if (!drag) return;
    var d = drag; drag = null;
    var dx = ev.clientX - d.x, quick = Date.now() - d.t < 300;
    if (!d.moved) {                                   // plain click
      if (ev.target.closest('a')) return;
      d.right ? next() : prev();
      return;
    }
    if (single.matches) {                             // swipe
      if (Math.abs(dx) > 40) dx < 0 ? next() : prev();
      return;
    }
    if (!d.leaf) return;
    var l = d.leaf, f = d.f || 0;
    var commit = d.right ? (f > 0.35 || (quick && dx < -30)) : (f < 0.65 || (quick && dx > 30));
    l.style.transition = '';
    l.style.transform = '';
    if (commit) {
      l.classList.add('is-flipped');
      if (!d.right) l.classList.remove('is-flipped');
      cur += d.right ? 1 : -1;
      busy = 1;
      book.classList.toggle('is-closed-front', cur === 0);
      book.classList.toggle('is-closed-back', cur === N);
      loadAround(2 * cur - 1); update();
      setTimeout(function () { busy = 0; stack(); }, DUR);
    } else {
      setTimeout(stack, DUR);
    }
  });

  /* table of contents links inside the book */
  book.addEventListener('click', function (ev) {
    var a = ev.target.closest('[data-go]');
    if (!a) return;
    ev.preventDefault();
    var p = +a.getAttribute('data-go');
    single.matches ? show(p) : turn(Math.floor((p + 1) / 2));
  });

  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'ArrowRight' || ev.key === 'PageDown' || ev.key === ' ') { ev.preventDefault(); next(); }
    else if (ev.key === 'ArrowLeft' || ev.key === 'PageUp') { ev.preventDefault(); prev(); }
    else if (ev.key === 'Home') single.matches ? show(0) : turn(0);
    else if (ev.key === 'End') single.matches ? show(P - 1) : turn(N);
  });

  btnPrev.addEventListener('click', prev);
  btnNext.addEventListener('click', next);
  document.querySelector('[data-act="toc"]').addEventListener('click', function () {
    single.matches ? show(2) : turn(1);
  });
  document.querySelector('[data-act="full"]').addEventListener('click', function () {
    var el = document.querySelector('.bk');
    if (document.fullscreenElement) document.exitFullscreen();
    else if (el.requestFullscreen) el.requestFullscreen();
  });
  single.addEventListener('change', setMode);

  /* start at #page if given */
  var start = parseInt((location.hash || '').slice(1), 10);
  if (isNaN(start)) start = 0;
  start = Math.max(0, Math.min(P - 1, start));
  if (single.matches) show(start);
  else { cur = Math.floor((start + 1) / 2); stack(); loadAround(2 * cur - 1); update(); }
})();
