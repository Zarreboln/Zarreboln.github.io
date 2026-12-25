/* Page-turning reader for the project pages.
   The book holds a blank page, then each plate cut into verso + recto, then
   a blank page; so it is always open and `cur` (leaves turned) runs 1..N-1,
   spread `cur` showing plate `cur`. Click a page or drag its edge to turn;
   arrow keys and the bar also work.
   Single mode (phones / portrait): one page at a time, `pos` = page 1..P-2. */
(function () {
  var book = document.getElementById('book');
  if (!book) return;
  var leaves = Array.prototype.slice.call(book.querySelectorAll('.leaf'));
  var faces = [];
  leaves.forEach(function (l) { faces.push(l.children[0], l.children[1]); });
  var N = leaves.length, P = faces.length, K = N - 1;      // K plates
  var labels = JSON.parse(book.getAttribute('data-labels') || '[]');
  var folio = document.querySelector('.bk__folio');
  var btnPrev = document.querySelector('[data-act="prev"]');
  var btnNext = document.querySelector('[data-act="next"]');
  var single = window.matchMedia('(max-width:760px), (max-aspect-ratio:1/1)');
  var cur = 1, pos = 1, busy = 0, DUR = 800;

  var loaded = {};
  function load(i) {
    if (i < 0 || i >= P || loaded[i]) return;
    var pg = faces[i].querySelector('[data-src]');
    if (!pg) return;
    loaded[i] = 1;
    pg.style.backgroundImage = 'url("' + pg.getAttribute('data-src') + '")';
  }
  function loadAround(page) { for (var k = -3; k <= 4; k++) load(page + k); }

  /* ---------- spread mode */
  function stack() {
    leaves.forEach(function (l, i) {
      var f = i < cur;
      l.classList.toggle('is-flipped', f);
      l.style.zIndex = f ? i + 1 : N - i;
    });
  }
  function settle() { loadAround(2 * cur - 1); update(); }
  function turn(target) {
    target = Math.max(1, Math.min(K, target));
    if (target === cur || busy) return;
    var fwd = target > cur, from = cur, steps = Math.abs(target - cur);
    var gap = steps > 1 ? Math.min(90, 500 / steps) : 0;
    busy = 1;
    for (var s = 0; s < steps; s++) (function (s) {
      var l = leaves[fwd ? from + s : from - 1 - s];
      setTimeout(function () {
        l.style.zIndex = 2 * N + s;
        l.classList.add('is-turning');
        l.classList.toggle('is-flipped', fwd);
        setTimeout(function () { l.classList.remove('is-turning'); }, DUR);
      }, s * gap);
    })(s);
    cur = target;
    settle();
    setTimeout(function () { busy = 0; stack(); }, DUR + (steps - 1) * gap + 20);
  }

  /* ---------- single mode */
  function show(p) {
    pos = Math.max(1, Math.min(P - 2, p));
    faces.forEach(function (f, i) { f.classList.toggle('is-current', i === pos); });
    leaves.forEach(function (l, i) { l.style.zIndex = (i === pos >> 1) ? 5 : 1; });
    loadAround(pos);
    update();
  }

  function update() {
    var plate = single.matches ? (pos + 1) >> 1 : cur;
    folio.textContent = (labels[plate - 1] || '') + '   ' + plate + ' / ' + K;
    btnPrev.setAttribute('aria-label', atStart() ? 'Previous project' : 'Previous spread');
    btnNext.setAttribute('aria-label', atEnd() ? 'Next project' : 'Next spread');
    history.replaceState(null, '', '#' + plate);
  }
  /* past either end of the book: go to the neighbouring project's book
     (arriving on its last spread when going backwards) */
  var linkPrev = document.querySelector('.bk__proj:not(.bk__proj--r)');
  var linkNext = document.querySelector('.bk__proj--r');
  function leave(a, toEnd) {
    if (!a) return;
    var href = a.getAttribute('href');
    if (toEnd && href.indexOf('#') < 0) href += '#last';
    document.body.classList.add('is-leaving');
    setTimeout(function () { location.href = href; }, 180);
  }
  function atStart() { return single.matches ? pos <= 1 : cur <= 1; }
  function atEnd() { return single.matches ? pos >= P - 2 : cur >= K; }
  function next() { if (atEnd()) return leave(linkNext, false); single.matches ? show(pos + 1) : turn(cur + 1); }
  function prev() { if (atStart()) return leave(linkPrev, true); single.matches ? show(pos - 1) : turn(cur - 1); }
  function setMode() {
    if (single.matches) show(2 * cur - 1);
    else {
      faces.forEach(function (f) { f.classList.remove('is-current'); });
      cur = Math.max(1, Math.min(K, (pos + 1) >> 1)); stack(); settle();
    }
  }

  /* ---------- drag the page edge, click, swipe */
  var drag = null;
  book.addEventListener('pointerdown', function (ev) {
    if (ev.button !== 0 || busy || drag) return;
    var r = book.getBoundingClientRect();
    var right = ev.clientX > r.left + r.width / 2;
    drag = { x: ev.clientX, t: Date.now(), right: right, moved: false, w: r.width, leaf: null, f: 0 };
    if (!single.matches) {
      var i = right ? cur : cur - 1;
      if ((right && cur < K) || (!right && cur > 1)) drag.leaf = leaves[i];
    }
  });
  window.addEventListener('pointermove', function (ev) {
    if (!drag) return;
    var dx = ev.clientX - drag.x;
    if (!drag.moved && Math.abs(dx) < 6) return;
    drag.moved = true;
    if (single.matches || !drag.leaf) return;
    var f = drag.right ? Math.min(1, Math.max(0, -dx / drag.w)) : 1 - Math.min(1, Math.max(0, dx / drag.w));
    var l = drag.leaf;
    l.style.transition = 'none';
    l.style.zIndex = 3 * N;
    l.style.transform = 'perspective(2600px) rotateY(' + (-180 * f) + 'deg)';
    drag.f = f;
  });
  function release(l) { l.style.transition = ''; l.style.transform = ''; }
  window.addEventListener('pointercancel', function () {
    if (drag && drag.leaf) { release(drag.leaf); setTimeout(stack, DUR); }
    drag = null;
  });
  window.addEventListener('pointerup', function (ev) {
    if (!drag) return;
    var d = drag; drag = null;
    var dx = ev.clientX - d.x, quick = Date.now() - d.t < 300;
    if (!d.moved) { d.right ? next() : prev(); return; }
    if (single.matches) { if (Math.abs(dx) > 40) dx < 0 ? next() : prev(); return; }
    if (!d.leaf) { if (Math.abs(dx) > 40) dx < 0 ? next() : prev(); return; }
    var commit = d.right ? (d.f > 0.35 || (quick && dx < -30)) : (d.f < 0.65 || (quick && dx > 30));
    release(d.leaf);
    if (commit) {
      d.leaf.classList.toggle('is-flipped', d.right);
      cur += d.right ? 1 : -1;
      busy = 1; settle();
      setTimeout(function () { busy = 0; stack(); }, DUR);
    } else setTimeout(stack, DUR);
  });

  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'ArrowRight' || ev.key === 'PageDown' || ev.key === ' ') { ev.preventDefault(); next(); }
    else if (ev.key === 'ArrowLeft' || ev.key === 'PageUp') { ev.preventDefault(); prev(); }
    else if (ev.key === 'Home') single.matches ? show(1) : turn(1);
    else if (ev.key === 'End') single.matches ? show(P - 2) : turn(K);
  });
  window.addEventListener('pageshow', function () { document.body.classList.remove('is-leaving'); });
  btnPrev.addEventListener('click', prev);
  btnNext.addEventListener('click', next);
  single.addEventListener('change', setMode);

  /* start at #plate if given */
  var h = (location.hash || '').slice(1);
  var start = h === 'last' ? K : parseInt(h, 10);
  start = isNaN(start) ? 1 : Math.max(1, Math.min(K, start));
  if (h === 'last' && single.matches) { show(P - 2); return; }
  if (single.matches) show(2 * start - 1);
  else { cur = start; stack(); settle(); }
})();
