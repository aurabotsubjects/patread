(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); };
  var q = new URLSearchParams(location.search), loaded = {};
  function icon(k) { return 'img/icons/key' + (k < 10 ? '0' : '') + k + '.webp'; }
  function fileData(t, w) { return window[t > 1 ? 'STORY_T' + t + 'W' + w : w > 1 ? 'STORY_WEEK' + w : 'STORY_DAYS']; }
  function load(t, w) {
    var src = 'data/t' + t + 'w' + (w < 10 ? '0' : '') + w + '.js';
    return loaded[src] || (loaded[src] = new Promise(function (ok, no) {
      var s = document.createElement('script');
      s.src = src; s.onload = function () { ok(fileData(t, w)); }; s.onerror = no;
      document.head.appendChild(s);
    }));
  }
  function sheet(d, answers) {
    var colour = {}, on = answers ? ' on' : '';
    d.tasks.forEach(function (t) { colour[t.k] = t.c; });
    var story = d.paragraphs.map(function (p) {
      return '<p>' + p.replace(/\{(\d+):([^}]+)\}/g, function (_, k, w) {
        return '<span class="a' + on + '" style="--c:' + colour[k] + '"><sup>' + k + '</sup>' + w + '</span>';
      }) + '</p>';
    }).join('');
    var fix = d.fix.replace(/\{([^|}]+)\|([^|}]+)(?:\|[^}]*)?\}/g, '<span class="m' + on + '"><s>$1</s><b>$2</b></span>');
    var hunt = d.tasks.map(function (t) {
      return '<li><span class="badge"><i style="--c:' + t.c + '">' + t.k + '</i><img src="' + icon(t.k) + '" alt=""></span><span><b>' + t.n + '</b><small>' + t.p + '</small><small><em>' + t.test + '</em></small></span><u></u></li>';
    }).join('');
    return '<div class="a4' + (answers ? ' ans' : '') + '" style="--day:' + d.band + ';--dayink:' + d.ink + '">' +
      '<div class="band"><b>' + d.day + ' with ' + d.who + (answers ? ': answers' : '') + '</b><span>Name ______________ Date ________</span></div>' +
      '<img class="pic" src="img/print/' + d.pic + ($('line').checked ? '-line' : '') + '.webp" alt="">' +
      '<p class="learn"><span><b>★ ' + (d.label || 'New') + ': ' + d.heading + '.</b> ' + d.learn + '</span></p>' +
      '<div class="cols"><div class="box"><h2>① Read: ' + d.title + '</h2><div class="paper">' + story + '</div></div>' +
      '<div class="box"><h2>② Hunt: highlight and number</h2><ol class="hunt">' + hunt + '</ol></div></div>' +
      '<div class="box"><h2>③ Fix it! Find 5 mistakes</h2>' + (d.tip ? '<p class="tip">' + d.tip + '</p>' : '') + '<p class="paperFix">' + fix + '</p><div class="rule"></div><div class="rule"></div></div>' +
      '<div class="box"><h2>④ Your turn <span>Score ____ / 17</span></h2><p>' + d.yourTurn + '</p><div class="rule"></div></div></div>';
  }
  function table(rows) { return '<table>' + rows.map(function (r) { return '<tr><td>' + r.join('</td><td>') + '</td></tr>'; }).join('') + '</table>'; }
  function prompt() {
    return '<div class="a4 plain"><h1>Teacher prompt sheet</h1>' +
      '<h2>Before school (3 minutes)</h2><p>☐ Print the sheets and put one on each desk, with a highlighter<br>☐ Open today’s day on the screen</p>' +
      '<h2>As students arrive</h2>' + table([['<b>Step</b>', '<b>Click</b>', '<b>Do or say</b>'],
        ['Settle', 'Start timer (10 min)', '“Sheet, name, start.” Then rove.'],
        ['Story', 'Read', 'Read aloud. “What made you laugh?”'],
        ['Mark', 'Key number, one at a time', '“Who found it? How did you know?” Read the reason shown.'],
        ['Fix answers', 'Next fix', '“What was wrong? What rule helps us?”'],
        ['Your turn', 'Your turn', '“Who will share their sentence?”']]) +
      '<h2>If students are stuck</h2><p>Read the kid-friendly test shown under the key.<br>Click <b>Hint</b>. It lights up the right sentence, not the answer.</p>' +
      '<h2>If a student has a different answer</h2><p>Ask them to prove it with the test. If it passes, accept it and say so.</p>' +
      '<h2>If you are not sure yourself</h2><p>Say “Let’s check the test together.” That is good modelling.</p>' +
      '<p><b>Support:</b> do keys 1, 2 and 3 only, or work with a partner.<br><b>Extension:</b> find an extra example, or make the Your turn sentence use two keys.</p></div>';
  }
  var KEYS = [['Subject', 'Who or what is doing the verb?', 1], ['Verb', 'What happens? What does someone do, think or be?', 1], ['Adjective', 'Which word describes a noun?', 1], ['Adverb or adverbial phrase', 'How, when, where or how much?', 1], ['Coordinating conjunction', 'A joining word: and, but, or, so, yet, for, nor', 1], ['Subordinating conjunction', 'because, when, although, if, while, until, since', 2], ['Dependent clause', 'Has a subject and verb but cannot stand alone', 2], ['Simile', 'Compares using like or as', 1], ['Metaphor', 'Says something is something else', 3], ['Personification', 'A non-human thing does a human thing', 2], ['Alliteration', 'Close words starting with the same sound', 2], ['Onomatopoeia', 'A word that sounds like the noise', 4], ['Appositive', 'A noun group that renames the noun beside it', 3], ['Direct speech', 'The exact words someone says', 2], ['Idiom', 'A saying that does not mean exactly what it says', 4], ['Short punchy sentence', 'A very short sentence used for effect', 3], ['Linking word', 'Then, however, meanwhile, for instance, consequently', 2], ['Imagery', 'Words that help you see, hear, smell, taste or feel', 4], ['Compound sentence', 'Two or more independent clauses joined', 3], ['Complex sentence', 'An independent clause plus a dependent clause', 3]];
  function poster(t) {
    var rows = [];
    KEYS.forEach(function (k, i) { if (k[2] <= t) rows.push(['<b>' + (i + 1) + '</b>', '<img src="' + icon(i + 1) + '" alt="">', '<b>' + k[0] + '</b>', k[1]]); });
    return '<div class="a4 plain"><h1>Our writing keys</h1>' + table(rows) + '</div>';
  }
  function draw() {
    var t = +$('term').value, w = +$('week').value, what = $('what').value;
    $('plans').href = 'plan.html?' + (t > 1 ? 'term=' + t + '&' : '') + 'week=' + w + '&day=all';
    history.replaceState(null, '', '?term=' + t + '&week=' + w + '&what=' + what);
    $('go').disabled = true;
    var job = what === 'prompt' ? Promise.resolve(prompt()) : what === 'poster' ? Promise.resolve(poster(t)) :
      load(t, w).then(function (days) { return ['mon', 'tue', 'wed', 'thu', 'fri'].map(function (k) { return sheet(days[k], what === 'answers'); }).join(''); });
    job.then(function (html) {
      $('pages').innerHTML = html;
      return Promise.all([].map.call(document.querySelectorAll('#pages img'), function (i) { return i.decode().catch(function () {}); }));
    }).then(function () { $('go').disabled = false; }).catch(function () { $('pages').textContent = 'That week could not load.'; });
  }
  [['term', 4], ['week', 10]].forEach(function (s) {
    for (var i = 1; i <= s[1]; i++) $(s[0]).add(new Option(i, i));
    $(s[0]).value = Math.min(s[1], Math.max(1, +q.get(s[0]) || 1));
  });
  if (q.get('what')) $('what').value = q.get('what');
  ['term', 'week', 'what', 'line'].forEach(function (i) { $(i).onchange = draw; });
  $('go').onclick = function () { window.print(); };
  draw();
})();
