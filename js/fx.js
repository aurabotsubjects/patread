/* Shared motion, sound and settings. Every effect here plays once and then stops. */
window.FX = (function () {
  'use strict';
  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };
  var root = document.documentElement;
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  var off = store.get('noMotion') === '1';
  var soundOn = store.get('sound') === '1'; // off unless the teacher turns it on
  var audio = null;
  root.classList.toggle('no-motion', off);

  function moving() { return !off && !reduced.matches; }

  function bindSettings() {
    var m = document.getElementById('noMotion'), s = document.getElementById('sound');
    if (m) {
      m.checked = off;
      m.addEventListener('change', function () {
        off = m.checked; store.set('noMotion', off ? '1' : '0'); root.classList.toggle('no-motion', off);
      });
    }
    if (s) {
      s.checked = soundOn;
      s.addEventListener('change', function () {
        soundOn = s.checked; store.set('sound', soundOn ? '1' : '0'); if (soundOn) sound('reveal');
      });
    }
  }

  /* Letters drop in one by one. Words stay whole so lines never break mid-word. */
  function letters(node, text) {
    var i = 0, words = text.split(' '), gap = Math.min(0.045, 0.6 / text.length);
    node.textContent = '';
    node.setAttribute('aria-label', text);
    words.forEach(function (w, n) {
      var word = document.createElement('span');
      word.className = 'word';
      word.setAttribute('aria-hidden', 'true');
      Array.from(w).forEach(function (ch) {
        var l = document.createElement('span');
        l.className = 'letter';
        l.textContent = ch;
        l.style.animationDelay = (i++ * gap).toFixed(3) + 's';
        word.appendChild(l);
      });
      node.appendChild(word);
      if (n < words.length - 1) node.appendChild(document.createTextNode(' '));
    });
  }

  var slamTimer = null;
  /* One big word that slams in, then clears. Skipped when animations are off. */
  function slam(text, colour, ink) {
    var old = document.getElementById('slam');
    if (old) old.remove();
    clearTimeout(slamTimer);
    if (!moving()) return;
    var box = document.createElement('div'), word = document.createElement('span');
    box.id = 'slam';
    box.setAttribute('aria-hidden', 'true');
    word.textContent = text;
    box.style.setProperty('--c', colour);
    box.style.setProperty('--k', ink);
    box.appendChild(word);
    document.body.appendChild(box);
    slamTimer = setTimeout(function () { box.remove(); }, 1000);
  }

  function confetti(hero) {
    if (!moving()) return;
    if (hero) {
      var img = document.createElement('img');
      img.className = 'cheerer';
      img.src = hero;
      img.alt = '';
      document.body.appendChild(img);
      setTimeout(function () { img.remove(); }, 1500);
    }
    var colours = ['#ffc20e', '#8e3fa0', '#a9d320', '#7d97c2', '#ff7a5c', '#ff9ccb'];
    var layer = document.createElement('div');
    layer.className = 'confetti';
    layer.setAttribute('aria-hidden', 'true');
    document.body.appendChild(layer);
    for (var i = 0; i < 70; i++) {
      var p = document.createElement('i');
      var angle = Math.PI * (1.1 + Math.random() * 0.8), far = 160 + Math.random() * 380;
      var x = Math.cos(angle) * far, y = Math.sin(angle) * far, spin = Math.random() * 720 - 360;
      p.style.background = colours[i % colours.length];
      layer.appendChild(p);
      p.animate([
        { transform: 'translate(0,0) rotate(0)', opacity: 1 },
        { transform: 'translate(' + x + 'px,' + y + 'px) rotate(' + spin + 'deg)', opacity: 1, offset: 0.75 },
        { transform: 'translate(' + x * 1.15 + 'px,' + (y + 180) + 'px) rotate(' + spin * 1.5 + 'deg)', opacity: 0 }
      ], { duration: 1500, easing: 'cubic-bezier(.2,.7,.4,1)', fill: 'forwards' });
    }
    setTimeout(function () { layer.remove(); }, 1550);
  }

  var TUNES = {
    reveal: [[520, 0], [780, 0.07]],
    fix: [[660, 0]],
    cheer: [[523, 0], [659, 0.12], [784, 0.24], [1047, 0.36]],
    time: [[880, 0], [660, 0.25], [880, 0.5]]
  };
  function sound(name) {
    if (!soundOn) return;
    try {
      audio = audio || new (window.AudioContext || window.webkitAudioContext)();
      audio.resume();
      TUNES[name].forEach(function (n) {
        var o = audio.createOscillator(), g = audio.createGain(), t = audio.currentTime + n[1];
        o.type = 'triangle';
        o.frequency.value = n[0];
        g.gain.setValueAtTime(0.12, t);
        g.gain.exponentialRampToValueAtTime(0.001, t + 0.2);
        o.connect(g); g.connect(audio.destination);
        o.start(t); o.stop(t + 0.22);
      });
    } catch (e) {}
  }

  return { store: store, moving: moving, bindSettings: bindSettings, letters: letters, slam: slam, confetti: confetti, sound: sound };
})();

if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(function () {});
