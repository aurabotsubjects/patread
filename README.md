# Lantern Readers
Static site: no build step. Upload these files to a GitHub repository and turn on Pages.
Never upload the class data folder.

Teacher's computer: open the site in Chrome or Edge, choose **Class**, then **Choose data folder**.

## Authoring rules
- Every weekly quiz has at least two vocabulary-in-context questions (tagged V5.1, and V6.1 when harder), with a context clue at every level.
- If a question is changed after students have used the quiz, give it a new id so saved results stay valid.

## Week 10
- Wednesday and Thursday are practice tests (`#/quiz/10p1` and `#/quiz/10p2`). Friday is Quiz 10 (`#/quiz/10`). Results for each are on the Week 10 results page.
- To edit Week 10 content, change the `tools/week10_*.py` files, then run `python3 week10.py` from the tools folder.

## Classroom extras
- Print pack: tick Colour for a colour version. Black and white is the default.
- No internet: a device that has opened the site once can still do a quiz. Students show a result QR for you to scan. The live link needs internet.
- `vendor/` also holds PeerJS (MIT).
- A student who cannot connect gets a result QR and a short code. On the quiz page, scan it with your camera or paste it.
- Lesson plan pages have a "My notes" box. Notes save to `lessons/wNN-dK.json` in your data folder and are left off printouts.
- The QR libraries are in `vendor/` (qrcode-generator, MIT; jsQR, Apache 2.0).
- Each student sees quiz options in their own order. Results and the paper copy use the original A to D order.
- No devices? Open a quiz, then "Print a paper copy and enter the answers".
- Timer button or the T key gives a 2 minute timer on lesson slides.
- On Mondays (Week 2 onwards), lessons start with the most-missed questions from last week's saved results.
- Week 1 results suggest a level. You decide.
- After regenerating Week 1 to 4 content, run `python3 audit_fixes.py` from the tools folder.
