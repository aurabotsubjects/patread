# Story Squad

## Put it on GitHub Pages
1. Create a repository and upload everything inside this folder (`index.html` at the top level).
2. Settings > Pages > Deploy from a branch > `main` / root.

## Change names or dates
Edit `data/config.json`. Term dates are for 2027. Check the Term 1 start (set to 2 February) against your school calendar.

To test "Today", add `?date=2027-02-03` to the web address.

## Try it on your computer
Run `python3 -m http.server` in this folder, then open http://localhost:8000.

## Printing and offline use
`print.html` prints a week of sheets or answers, the teacher prompt sheet and the key poster. The site works offline after one visit online. After adding or renaming files, run `node tools/make-offline.js`.

## Check the stories
Run `node tools/validate.js`.

## On the teaching screen
- Number keys mark answers (for 10 and up, type both digits).
- The buttons along the bottom move through the lesson. The timer is on the right.
- Click a mistake in "Fix it", or use "Next fix".
- Click the small picture to see it large.
- Sound is off until you tick it. "Animations off" is also followed automatically if the computer asks for reduced motion.

## Lesson plans
For Term 2 add `term=2&` (for example `plan.html?term=2&week=1`). `plan.html?week=1` (week), `plan.html?week=1&day=mon` (one lesson), `plan.html?week=1&day=all` (print all five) and `plan.html?term=1`. Story titles and tasks come from the data files. Intentions, curriculum quotes and special character links are at the top of `js/plan.js`.

## Adding a week
Add the data file (`data/t2w06.js` sets `window.STORY_T2W6`), load it in `day.html` and `plan.html`, raise the term’s number in `BUILT` in `js/app.js`, and add its plan notes in `js/plan.js` and `js/plan-days.js`. The validator picks up new files by itself.

## Fonts
Lilita One (headings) and Andika (reading text), both self-hosted under the SIL Open Font License.
