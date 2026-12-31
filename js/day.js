(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); };
  function all(s, f) { [].forEach.call(document.querySelectorAll(s), f); }

  var DAYS = ['mon', 'tue', 'wed', 'thu', 'fri'];
  var q = new URLSearchParams(location.search);
  var term = +(window.TERM || q.get('term')) || 1;
  var week = +(window.WEEK || q.get('week')) || 1;
  function data(t, w) { return window[t > 1 ? 'STORY_T' + t + 'W' + w : w > 1 ? 'STORY_WEEK' + w : 'STORY_DAYS']; }
  if (!data(term, week)) { term = 1; week = 1; }
  var days = data(term, week);
  var path = (term > 1 ? '&term=' + term : '') + (week > 1 ? '&week=' + week : '');
  var key = window.DAY || q.get('day');
  if (!days[key]) key = 'mon';
  var d = days[key];
  var face = function (dd) { return 'img/characters/' + dd.pic.split('-')[1] + '.webp'; };
  var COLOUR = 'img/print/' + d.pic + '.webp', LINE = 'img/print/' + d.pic + '-line.webp';
  if (window.PICS) { COLOUR = window.PICS[0]; LINE = window.PICS[1]; }

  FX.bindSettings();
  FX.store.set('last', JSON.stringify({ q: '?day=' + key + path, text: 'Term ' + term + ', Week ' + week + ', ' + d.day }));
  $('planLink').href = 'plan.html?' + (term > 1 ? 'term=' + term + '&' : '') + 'week=' + week + '&day=' + key;
  document.title = d.day + ' with ' + d.who;
  document.documentElement.style.setProperty('--day', d.band);
  document.documentElement.style.setProperty('--dayink', d.ink);

  /* ---------- Fill the page ---------- */
  var colour = {};
  d.tasks.forEach(function (t) { colour[t.k] = t.c; });
  function marks(x) {
    var seen = {};
    return x.replace(/\{(\d+):([^}]+)\}/g, function (_, k, w) {
      seen[k] = (seen[k] || 0) + 1;
      return '<span class="a" data-k="' + k + '" style="--c:' + colour[k] + '"><sup aria-hidden="true">' + k + '</sup>' + w + '</span>';
    });
  }
  // A {key:words} mark is never cut in half, even when the words end with a full stop or ? inside speech marks.
  function sentences(p) {
    return p.match(/(?:(?!\{\d+:[^}]*[.!?]”\}\s+[A-Z“{])(?:\{[^}]*\}|[^.!?{]))*(?:\{\d+:[^}]*[.!?]”\}\s+(?=[A-Z“{])|[.!?]+”?\s*|$)/g).filter(Boolean);
  }
  function story() {
    return d.paragraphs.map(function (p) {
      return '<p>' + sentences(p).map(function (s) { return '<span class="s">' + marks(s) + '</span>'; }).join('') + '</p>';
    }).join('');
  }
  var fixHtml = d.fix.replace(/\{([^|}]+)\|([^|}]+)(?:\|[^}]*)?\}/g, function (_, w, r) { return '<span class="m"><s>' + w + '</s><b>' + r + '</b></span>'; });

  FX.letters(document.querySelector('#screen h1'), d.title);
  all('.title', function (n) { n.textContent = d.title; });
  all('.learn', function (n) { n.innerHTML = '<span><b>★ ' + (d.label || 'New') + ': ' + d.heading + '.</b> ' + d.learn + '</span>'; });
  all('.turn', function (n) { n.textContent = d.yourTurn; });
  all('.pic', function (n) { n.src = COLOUR; n.alt = d.alt; });
  $('buddy').src = face(d);
  $('story').innerHTML = story();
  $('paper').innerHTML = story();
  if (d.tip) all('.tip', function (n) { n.textContent = d.tip; n.hidden = false; });
  $('fix').innerHTML = fixHtml;
  $('paperFix').innerHTML = fixHtml;
  document.querySelector('.a4 .band b').textContent = d.day + ' with ' + d.who;

  DAYS.forEach(function (k) {
    var a = document.createElement('a'), img = document.createElement('img');
    a.href = '?day=' + k + path;
    a.title = days[k].day + ' with ' + days[k].who;
    if (k === key) a.setAttribute('aria-current', 'page');
    img.src = face(days[k]);
    img.alt = a.title;
    a.appendChild(img);
    $('dayTabs').appendChild(a);
  });

  /* ---------- Keys ---------- */
  var current = null, celebrated = false;
  var total = d.tasks.reduce(function (n, t) { return n + finds(t.k).length; }, 0);
  for (var i = 0; i < total; i++) $('pips').appendChild(document.createElement('i'));

  function icon(k) { return 'img/icons/key' + ('0' + k).slice(-2) + '.webp'; }
  function finds(k) { return document.querySelectorAll('#story .a[data-k="' + k + '"]'); }
  function isOn(k) { return $('k' + k).getAttribute('aria-pressed') === 'true'; }

  function tally() {
    var n = document.querySelectorAll('#story .a.on').length;
    $('found').textContent = n + ' of ' + total + ' found';
    all('#pips i', function (p, i) { p.classList.toggle('on', i < n); });
    if (n === total && !celebrated) {
      celebrated = true;
      FX.confetti('img/banner/cheer.webp');
      FX.sound('cheer');
      $('note').textContent = 'All ' + total + ' found. Nice work, squad!';
    }
    if (n < total) celebrated = false;
  }
  function show(k, on) {
    [].forEach.call(finds(k), function (n, i) {
      n.style.setProperty('--d', on ? i * 0.15 + 's' : '0s');
      n.classList.toggle('on', on);
    });
    $('k' + k).setAttribute('aria-pressed', on);
  }
  function unhint() { all('.s.lit', function (n) { n.classList.remove('lit'); }); }

  d.tasks.forEach(function (t) {
    var count = finds(t.k).length;
    var b = document.createElement('button');
    b.id = 'k' + t.k;
    b.style.setProperty('--c', t.c);
    b.setAttribute('aria-pressed', 'false');
    b.innerHTML = '<span class="badge"><img src="' + icon(t.k) + '" alt=""><span class="num">' + t.k + '</span></span><span class="name">' + t.n + '</span><span class="count">find ' + count + '</span><small>' + t.p + '</small><small><i>' + t.test + '</i></small>';
    b.onclick = function () {
      current = t;
      unhint();
      var on = !isOn(t.k);
      show(t.k, on);
      $('note').textContent = on ? 'Why: ' + t.why : 'Hidden.';
      if (on) FX.sound('reveal');
      tally();
    };
    $('keys').appendChild(b);
    var li = document.createElement('li');
    li.innerHTML = '<span class="badge"><i style="--c:' + t.c + '">' + t.k + '</i><img src="' + icon(t.k) + '" alt=""></span><span><b>' + t.n + '</b><small>' + t.p + '</small><small><em>' + t.test + '</em></small></span><u></u>';
    $('hunt').appendChild(li);
  });
  tally();

  $('hint').onclick = function () {
    unhint();
    if (!current) { $('note').textContent = 'Pick a key first, then Hint.'; return; }
    show(current.k, false);
    tally();
    all('#story .s', function (n) {
      var c = n.cloneNode(true);
      [].forEach.call(c.querySelectorAll('sup'), function (x) { x.remove(); });
      if (current.hint.some(function (h) { return c.textContent.indexOf(h) > -1; })) n.classList.add('lit');
    });
    $('note').textContent = 'Look in the underlined sentence.';
  };
  $('all').onclick = function () {
    unhint();
    d.tasks.forEach(function (t) { show(t.k, true); });
    FX.sound('reveal');
    tally();
  };
  $('clear').onclick = function () {
    d.tasks.forEach(function (t) { show(t.k, false); });
    unhint();
    all('#fix .m', function (n) { n.classList.remove('on'); });
    current = null;
    $('note').textContent = 'Pick a key to mark it.';
    tally();
    fixTally();
  };

  /* ---------- Fix it ---------- */
  var fixes = document.querySelectorAll('#fix .m');
  function fixTally() {
    var n = document.querySelectorAll('#fix .m.on').length;
    $('fixCount').textContent = n + ' of ' + fixes.length + ' fixed';
    $('nextFix').disabled = n === fixes.length;
    $('nextFix').textContent = n === fixes.length ? 'All fixed' : 'Next fix';
  }
  function fixIt(n) { n.classList.add('on'); FX.sound('fix'); fixTally(); }
  $('nextFix').onclick = function () { var n = document.querySelector('#fix .m:not(.on)'); if (n) fixIt(n); };
  [].forEach.call(fixes, function (n) { n.onclick = function () { fixIt(n); }; });
  fixTally();

  /* Number keys. Keys 10 and up: type both digits. */
  var typed = '', typing = null;
  document.addEventListener('keydown', function (e) {
    if ($('screen').hidden || e.ctrlKey || e.metaKey || e.altKey || $('picDialog').open || !/^\d$/.test(e.key)) return;
    clearTimeout(typing);
    typed += e.key;
    function fire() { var b = $('k' + typed); typed = ''; if (b) b.click(); }
    var longer = d.tasks.some(function (t) { var s = String(t.k); return s !== typed && s.indexOf(typed) === 0; });
    if (longer) typing = setTimeout(fire, 700); else fire();
  });

  /* ---------- Steps ---------- */
  var STEPS = [
    ['Learn it', 'LEARN!', 'secLearn'],
    ['Read', 'READ!', 'story'],
    ['Hunt', 'HUNT!', 'story'],
    ['Mark', 'MARK!', 'story'],
    ['Fix it', 'FIX IT!', 'secFix'],
    ['Your turn', 'YOUR TURN!', 'secTurn']
  ];
  STEPS.forEach(function (s) {
    var b = document.createElement('button');
    b.textContent = s[0];
    b.onclick = function () {
      all('#steps button', function (x) { x.removeAttribute('aria-current'); });
      b.setAttribute('aria-current', 'step');
      all('.spot', function (x) { x.classList.remove('spot'); });
      var target = $(s[2]);
      if (s[2] !== 'secLearn') target.classList.add('spot');
      target.scrollIntoView({ block: s[2] === 'secLearn' || s[2] === 'story' ? 'start' : 'center', behavior: FX.moving() ? 'smooth' : 'auto' });
      FX.slam(s[1], d.band, d.ink);
    };
    $('steps').appendChild(b);
  });

  /* ---------- Timer (counts from the clock, so a hidden tab cannot slow it) ---------- */
  var left = 600, run = null, end = 0;
  function paint() {
    $('time').textContent = Math.floor(left / 60) + ':' + ('0' + left % 60).slice(-2);
    $('time').classList.toggle('done', !left);
    $('timer').textContent = run ? 'Pause' : !left ? 'Time’s up' : left < 600 ? 'Resume' : 'Start timer';
  }
  function stop() { clearInterval(run); run = null; }
  $('timer').onclick = function () {
    if (run) { stop(); }
    else if (left) {
      end = Date.now() + left * 1000;
      run = setInterval(function () {
        left = Math.max(0, Math.round((end - Date.now()) / 1000));
        if (!left) { stop(); FX.slam('TIME!', d.band, d.ink); FX.sound('time'); }
        paint();
      }, 250);
    }
    paint();
  };
  $('reset').onclick = function () { stop(); left = 600; paint(); };

  /* ---------- Text size, picture, views, printing ---------- */
  var sizes = [1.25, 1.5, 1.75, 2, 2.3];
  var saved = FX.store.get('size'), size = saved === null ? -1 : +saved;
  function applySize() { if (size > -1) document.documentElement.style.setProperty('--size', sizes[size] + 'rem'); }
  function resize(step) {
    size = Math.max(0, Math.min(sizes.length - 1, (size < 0 ? 1 : size) + step));
    FX.store.set('size', size);
    applySize();
  }
  $('smaller').onclick = function () { resize(-1); };
  $('bigger').onclick = function () { resize(1); };
  applySize();

  $('snap').onclick = function () { $('picDialog').showModal(); };

  function view(s) {
    $('sheet').hidden = !s;
    $('screen').hidden = s;
    $('vSheet').setAttribute('aria-pressed', s);
    $('vScreen').setAttribute('aria-pressed', !s);
    all('.sheetOnly', function (n) { n.hidden = !s; });
    all('.screenOnly', function (n) { n.hidden = s; });
  }
  $('vSheet').onclick = function () { view(true); };
  $('vScreen').onclick = function () { view(false); };
  view(false);
  $('line').onchange = function () { $('sheetPic').src = this.checked ? LINE : COLOUR; };
  $('ans').onchange = function () {
    var on = this.checked;
    all('#paper .a,#paperFix .m', function (n) { n.classList.toggle('on', on); });
  };
  $('print').onclick = function () {
    var i = $('sheetPic');
    Promise.all([i].concat([].slice.call(document.querySelectorAll('#hunt img'))).map(function (x) {
      return x.decode ? x.decode().catch(function () {}) : null;
    })).then(function () { window.print(); });
  };
})();
