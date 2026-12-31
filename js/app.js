(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  FX.bindSettings();
  var BUILT = { 1: 10, 2: 10, 3: 10, 4: 10 }; // Weeks with story files in each term. Raise these as you add weeks.
  var DAYS = ['mon', 'tue', 'wed', 'thu', 'fri'];
  function built(term, week) { return week >= 1 && week <= (BUILT[term.term] || 0); }
  function href(i, week, term) { return 'day.html?day=' + DAYS[i] + (term > 1 ? '&term=' + term : '') + (week > 1 ? '&week=' + week : ''); }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }
  // Dates are handled as UTC midnight so daylight saving cannot shift a week.
  function day(iso) { var p = iso.split('-'); return Date.UTC(+p[0], p[1] - 1, +p[2]); }
  function monday(t) { return t - ((new Date(t).getUTCDay() + 6) % 7) * 864e5; }
  function nice(t) {
    return new Date(t).toLocaleDateString('en-NZ', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
  }
  function nzToday() {
    var test = new URLSearchParams(location.search).get('date'); // e.g. ?date=2027-02-03
    if (/^\d{4}-\d{2}-\d{2}$/.test(test || '')) return day(test);
    return day(new Intl.DateTimeFormat('en-CA', { timeZone: 'Pacific/Auckland', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date()));
  }

  function findToday(cfg) {
    var now = nzToday();
    var weekday = (new Date(now).getUTCDay() + 6) % 7; // Monday = 0
    for (var i = 0; i < cfg.terms.length; i++) {
      var t = cfg.terms[i], start = day(t.start), end = day(t.end);
      if (now < start) {
        return { term: t, week: 1, message: 'No school today. Term ' + t.term + ' starts ' + nice(start) + '.' };
      }
      if (now <= end) {
        var week = Math.floor((monday(now) - monday(start)) / (7 * 864e5)) + 1;
        if (week > t.weeks.length) {
          return { term: t, week: null, message: 'Term ' + t.term + ', week ' + week + ': all ' + t.weeks.length + ' story weeks are done. Pick a favourite to revisit.' };
        }
        if (weekday > 4) {
          return { term: t, week: week, message: 'It’s the weekend. See you Monday!' };
        }
        var c = cfg.characters[weekday];
        return { term: t, week: week, character: c, message: c.day + ' with ' + c.name + '. Term ' + t.term + ', week ' + week + '.' };
      }
    }
    return { term: null, message: 'This year’s terms are finished. Update the dates in data/config.json.' };
  }

  function openTerm(cfg, term, week, note) {
    $('dlgTitle').textContent = 'Term ' + term.term + ': ' + term.title;
    var status = BUILT[term.term] ? 'Stories are ready for Weeks 1 to ' + BUILT[term.term] + '.' : 'Stories for this term are still being written. Here is the plan.';
    $('dlgNote').textContent = (note ? note + ' ' : '') + status;
    var overview = el('a', 'btn planlink', 'Term ' + term.term + ' overview');
    overview.href = 'plan.html?term=' + term.term;
    $('dlgNote').appendChild(overview);
    var list = $('dlgWeeks');
    list.textContent = '';
    var current = null;
    term.weeks.forEach(function (w, i) {
      var li = el('li', i + 1 === week ? 'is-today' : '');
      li.appendChild(el('strong', '', 'Week ' + (i + 1) + ': ' + w.story));
      var names = /^[\d, ]+$/.test(w.keys)
        ? w.keys.split(', ').map(function (n) { return n + ' ' + cfg.keys[n]; }).join(', ')
        : w.keys;
      li.appendChild(el('small', '', 'Keys: ' + names));
      li.appendChild(el('small', '', 'Editing: ' + w.editing));
      if (built(term, i + 1)) {
        var pw = el('a', 'btn', 'Print week');
        pw.href = 'print.html?term=' + term.term + '&week=' + (i + 1);
        li.appendChild(pw);
        var row = el('div', 'days');
        cfg.characters.forEach(function (c, n) {
          var a = el('a', 'btn');
          a.href = href(n, i + 1, term.term);
          a.style.setProperty('--c', c.colour);
          a.style.setProperty('--k', c.ink);
          var img = el('img');
          img.src = 'img/characters/' + c.id + '.webp';
          img.alt = '';
          a.appendChild(img);
          a.appendChild(el('span', '', c.day));
          row.appendChild(a);
        });
        li.appendChild(row);
        var plan = el('a', 'btn planlink', 'Lesson plan for week ' + (i + 1));
        plan.href = 'plan.html?' + (term.term > 1 ? 'term=' + term.term + '&' : '') + 'week=' + (i + 1);
        li.appendChild(plan);
      }
      if (i + 1 === week) current = li;
      list.appendChild(li);
    });
    $('termDialog').showModal();
    if (current) current.scrollIntoView({ block: 'center' });
    else $('termDialog').scrollTop = 0;
  }

  function render(cfg) {
    document.title = cfg.appName;
    FX.letters($('appName'), cfg.appName);
    var today = findToday(cfg);
    $('todayText').textContent = today.message;
    var ready = today.character && built(today.term, today.week);
    if (today.character) {
      var bar = $('todayBar'), face = $('todayFace');
      bar.style.setProperty('--c', today.character.colour);
      bar.style.setProperty('--k', today.character.ink);
      face.src = 'img/characters/' + today.character.id + '.webp';
      face.hidden = false;
    }
    $('todayBtn').textContent = ready ? 'Open today’s story' : 'See the term plan';
    $('todayBtn').hidden = !today.term;

    // The week a character card opens: this week if it is written, otherwise Week 1.
    var ok = today.term && built(today.term, today.week);
    var cardWeek = ok ? today.week : 1, cardTerm = ok ? today.term.term : 1;
    cfg.characters.forEach(function (c, i) {
      var li = el('li', today.character === c ? 'is-today' : '');
      var b = el('button');
      b.type = 'button';
      b.style.setProperty('--c', c.colour);
      b.style.setProperty('--k', c.ink);
      b.style.setProperty('--i', i);
      b.title = 'Open ' + c.name + '’s story, Term ' + cardTerm + ' week ' + cardWeek;
      b.appendChild(el('span', 'day', c.day));
      var img = el('img');
      img.src = 'img/characters/' + c.id + '.webp';
      img.alt = '';
      b.appendChild(img);
      b.appendChild(el('span', 'name', c.name));
      b.appendChild(el('span', 'strength', c.strength));
      b.addEventListener('click', function () { location.href = href(i, cardWeek, cardTerm); });
      li.appendChild(b);
      $('squad').appendChild(li);
    });

    cfg.terms.forEach(function (t) {
      var ok = !!BUILT[t.term];
      var b = el('button', 'door' + (ok ? ' ready' : ''));
      b.type = 'button';
      var art = el('span', 'art');
      var img = el('img');
      img.src = 'img/covers/term' + t.term + '.webp';
      img.alt = '';
      img.width = 960;
      img.height = 540;
      art.appendChild(img);
      b.appendChild(art);
      var info = el('span', 'info');
      info.appendChild(el('span', 'title', t.title));
      info.appendChild(el('span', 'skill', 'Term ' + t.term + ': ' + t.skill));
      info.appendChild(el('span', 'status', ok ? BUILT[t.term] + ' weeks ready' : 'Coming soon'));
      b.appendChild(info);
      b.addEventListener('click', function () {
        openTerm(cfg, t, today.term === t ? today.week : null, '');
      });
      $('doors').appendChild(b);
    });

    $('todayBtn').addEventListener('click', function () {
      if (ready) location.href = href(cfg.characters.indexOf(today.character), today.week, today.term.term);
      else if (today.term) openTerm(cfg, today.term, today.week, today.message);
    });
  }

  function fail() {
    var e = $('loadError');
    e.hidden = false;
    e.textContent = 'The term list could not load. Open this site from its web address (GitHub Pages), not by double-clicking the file.';
  }

  if (window.STORY_CONFIG) render(window.STORY_CONFIG);
  else fetch('data/config.json').then(function (r) {
    if (!r.ok) throw new Error(r.status);
    return r.json();
  }).then(render).catch(fail);
})();
