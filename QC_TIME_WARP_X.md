# QC record · Time Warp X: Vietnam — 12/25/2026

Standard: the IX finishing sequence, run headless at **1366×768** with `Skills\time-warp\scripts\sweep_1366.py`, `walk_real.py` and
`timewarp_audit.py`, plus `build/quote_check.py` and a game-over walk. **Every headless run blocked `script.google.com`** (Playwright
route abort on top of the scripts' `sendBeacon` stub), so no row reached the live tracker; the 99999 trial is Mike's to run.
Scratchpad copies of the two skill scripts carry only that one added `pg.route("**/script.google.com/**", abort)` line (and a 450 ms
settle per slide in the sweep so the game-over GIF has loaded before the box is measured).

## 1. Build
```
Building Time Warp X
  kovic: 30 story/decision slides, 7 decisions, 12 game-overs, 42 total
  benavidez: 30 story/decision slides, 7 decisions, 12 game-overs, 42 total
  tinker: 28 story/decision slides, 7 decisions, 11 game-overs, 39 total
  ali: 29 story/decision slides, 7 decisions, 10 game-overs, 39 total
  evans: 29 story/decision slides, 7 decisions, 10 game-overs, 39 total
OK: index.html + 5 route pages + content/*.md written
```
0 errors (targets, reachability, ticks, cuts, photos on disk, voice lint); 201 slides. Hub cards in ROUTES order kovic, benavidez,
tinker, ali, evans.

`python build/worksheet.py` →
```
wrote F:\Michael's\ACE\Claude Built\Time Warps\Time-Warp-X-Vietnam\Time Warp X - Worksheet (short answer).pdf pages 1 bottom y 795
```
One page, IX format (completion-only review mode, four questions about what the routes teach; the game never states Q4). Rendered and
read back: all four questions and the footer on the page.

## 2. Credits
`python build/merge_credits.py` →
```
credits merged from 6 files; 127 jpgs on disk; 116 referenced;
  referenced but missing: []
  on disk, unreferenced: ['ali_louisville_king_1967.jpg', 'benavidez_arrival_1981.jpg', 'benavidez_cuero_aerial.jpg', 'benavidez_usns.jpg', 'evans_memorial_2008_002.jpg', 'kovic_dnc_carter_1976.jpg', 'kovic_kent_may2_1970.jpg', 'kovic_nixon_delegate_1972.jpg', 'kovic_police_hall_1972.jpg', 'kovic_protest_sign_1972.jpg', 'shared_wall.jpg']
```
Coverage check (every slide photo, every SCENES file, the five cards and the hub backgrounds against `images/CREDITS.md`):
`117 images used by slides/scenes/hub; 0 not credited`. `shared_wall.jpg` is the hub's background (credited, used). Ten credited spares
no slide uses (listed above, minus `shared_wall.jpg`); left on disk as in IX.

## 3. Audit (`timewarp_audit.py`, 17 items)
```
kovic.html      17 OK   0 required item(s) missing
benavidez.html  17 OK   0 required item(s) missing
tinker.html     17 OK   0 required item(s) missing
ali.html        17 OK   0 required item(s) missing
evans.html      17 OK   0 required item(s) missing
audit exit 0
```
All 17 lines read `OK` on every page, including the three optional items (Period 4/5/6, route-end year label, timer-based activation).
One tracker address (the ACE Game Tracker), no grid/QFK address, no roster text.

## 4. Quote trace (`build/quote_check.py <route> research/<route>.md`)
```
kovic 68 quoted spans, 0 unmatched
benavidez 67 quoted spans, 0 unmatched
tinker 65 quoted spans, 0 unmatched
ali 29 quoted spans, 0 unmatched
evans 82 quoted spans, 0 unmatched
```
(ali re-run after the ag3 trim: 29 / 0.)

## 5. Headless sweep, 1366×768, every slide, review mode (`sweep_1366.py`)
First run (before fixes): kovic clean; benavidez `overlap ["bg5:18"]`; tinker clean; ali `overlap ["ag1:18"]`; evans `overlap ["eg10:18"]`.
A second run moved the overlaps to other game-overs (bg9, ag3, eg3): the game-over GIF is drawn at random and loads *after* the first
`fitBox`, so whether a long game-over cleared *Try Again* depended on timing. Fix: one line in `build/engine.py` `render()` re-runs
`fitBox` on the GIF's `load` event; four game-over texts trimmed (bg5, ag1, ag3, eg10). After the fix, three runs plus a tallest-GIF
run (`Math.random` pinned, families sorted by aspect ratio):
```
{"route": "kovic",     "n": 42, "overlap": [], "shrunk": ["vg5:17.48px"], "badPhoto": [], "noBtns": [], "badTarget": [], "noLines": [], "beacons": 0, "pageErrors": []}
{"route": "benavidez", "n": 42, "overlap": [], "shrunk": ["bg1:17.48px","bg2:17.48px","bg5:16.606px","b12:19.494px","bg9:16.606px","bg10:17.48px","b24:18.5193px","bg11:17.48px","b26:18.5193px"], "badPhoto": [], "noBtns": [], "badTarget": [], "noLines": [], "beacons": 0, "pageErrors": []}
{"route": "tinker",    "n": 39, "overlap": [], "shrunk": ["tg2:17.48px","tg11:17.48px"], "badPhoto": [], "noBtns": [], "badTarget": [], "noLines": [], "beacons": 0, "pageErrors": []}
{"route": "ali",       "n": 39, "overlap": [], "shrunk": ["ag1:17.48px","a4:20.52px","ag2:17.48px","ag6:17.48px","ag7:17.48px","ag9:17.48px","ag10:17.48px"], "badPhoto": [], "noBtns": [], "badTarget": [], "noLines": [], "beacons": 0, "pageErrors": []}
{"route": "evans",     "n": 39, "overlap": [], "shrunk": ["e1:17.5933px","eg1:17.48px","eg2:17.48px","eg3:17.48px","eg4:17.48px","e21:19.494px","eg7:17.48px","e22:18.5193px","eg9:17.48px","eg10:17.48px"], "badPhoto": [], "noBtns": [], "badTarget": [], "noLines": [], "beacons": 0, "pageErrors": []}
```
| Route | Slides | Photos failing | Box under button | fitBox shrinks (lowest) | Bad targets | Beacons |
|---|---|---|---|---|---|---|
| kovic | 42 | 0 | 0 | vg5 (17.5 px) | 0 | 0 |
| benavidez | 42 | 0 | 0 | bg5, bg9 (16.6 px) and seven others | 0 | 0 |
| tinker | 39 | 0 | 0 | tg2, tg11 | 0 | 0 |
| ali | 39 | 0 | 0 | a4 (20.5 px) and six game-overs | 0 | 0 |
| evans | 39 | 0 | 0 | e1, e21, e22 and seven game-overs | 0 | 0 |

## 6. Real-mode walk (`walk_real.py`, tracker host blocked, good button every time)
| Route | Intro gate | Decision gates (s) | Slides to the review slide | Beacon attempted (captured, not sent) | Done flag |
|---|---|---|---|---|---|
| kovic | 0.32 s | v2 10.09 · v5 10.05 · v8 10.07 · v12 10.05 · v15 10.08 · v21 10.10 · v25 10.01 | 28 → v28 (review) | 1: `game "Time Warp X Vietnam", status character_complete, score 100, restarts 0, timeSpent 220, path "Ron Kovic"` | set |
| benavidez | 0.32 s | b3 10.09 · b9 10.07 · b11 10.09 · b12 10.04 · b14 10.09 · b24 10.03 · b26 10.06 | 28 → b28 (review) | 1: `… score 100, restarts 0, timeSpent 221, path "Roy Benavidez"` | set |
| tinker | 0.32 s | t3 10.09 · t5 10.08 · t9 10.08 · t12 10.05 · t16 10.03 · t20 10.06 · t21 10.08 | 25 → t25 (review) | 1: `game "Time Warp X Vietnam", status character_complete, score 100, restarts 0, timeSpent 199, path "Mary Beth Tinker"` | set |
| ali | 0.32 s | a2 10.10 · a4 10.04 · a9 10.06 · a11 10.07 · a12 10.10 · a15 10.06 · a21 10.10 | 27 → a27 (review) | 1: `… score 100, restarts 0, timeSpent 213, path "Muhammad Ali"` | set |
| evans | 0.32 s | e1 10.08 · e7 10.08 · e9 10.05 · e11 10.05 · e21 10.08 · e22 10.07 · e23 10.03 | 27 → e27 (review) | 1: `… score 100, restarts 0, timeSpent 213, path "Diane Carlson Evans"` | set |

The walk stops at the review slide, where the completion post fires; each review slide's single button leads to the labelled end slide
(checked structurally below).

No page errors on any route. The captured payload names only the test identity (Period 4, Test / Delete Me, 99999).

## 7. Game-over walk (scratchpad `gameover_check.py`, every game-over on every route)
Real mode: the wrong button lands on its game-over, the restart counter increments, *Try Again* lands on slide 0 with the chronicle
cleared. Review mode: the button returns to the decision (`back`). Every game-over's `back` equals the decision that links to it.
```
{"route": "kovic",     "gameovers": 12, "real_ok": 12, "review_ok": 12, "bad": [], "beacons": 0, "pageErrors": []}
{"route": "benavidez", "gameovers": 12, "real_ok": 12, "review_ok": 12, "bad": [], "beacons": 0, "pageErrors": []}
{"route": "tinker",    "gameovers": 11, "real_ok": 11, "review_ok": 11, "bad": [], "beacons": 0, "pageErrors": []}
{"route": "ali",       "gameovers": 10, "real_ok": 10, "review_ok": 10, "bad": [], "beacons": 0, "pageErrors": []}
{"route": "evans",     "gameovers": 10, "real_ok": 10, "review_ok": 10, "bad": [], "beacons": 0, "pageErrors": []}
```

## 8. Hub, headless 1366×768
Title "Time Warp X: Vietnam" / "TIME WARP X · VIETNAM · 1964–1975"; title background (`shared_huey_1966.jpg`) loads; the how-to-play box
now opens "August 7, 1964: Congress passes the Gulf of Tonkin Resolution…" (it had carried the IX civil-rights text). Five cards in order
kovic, benavidez, tinker, ali, evans with the right names and years; all five portraits load; each card opens its page (`SLIDES`
defined, route header shows the name). Timeline: 41 ticks drawn from `TL_KEY` **`tw10_timeline`** (the hub had read `tw9_timeline`),
two seeded ticks lit, year marks 1964–1994. Layout: four cards on the first row, the fifth wraps below and the page scrolls (card bottom
828 px, timeline 902 px), identical to the live IX hub measured the same way (810 / 884 px). Screenshot reviewed. No page errors.

## 9. Fixes made during QC
1. `build/build.py`: hub intro text and `tw9_timeline` were IX leftovers → Vietnam text, `tw10_timeline`.
2. `build/merge_credits.py`: IX title and route list → X.
3. `build/worksheet.py`: Q4 said "two refused to" (wrong for Tinker) → "two fought in Vietnam, one nursed there, one refused the draft,
   one wore an armband at 13"; shortened until the sheet stayed on one page (bottom y 795, as the original).
4. `build/engine.py`: `fitBox` re-run on game-over GIF load (see §5).
5. Route text trims for 1366 fit: benavidez bg5 (one clause), ali ag1 (one clause, "three days" → "before the reclassification"), ali ag3
   (dropped a sentence repeated from the line above), evans eg10 (one clause and the "very brief" aside). No quoted span touched;
   quote checks unchanged.

## Not tested
A student Chromebook; MP3 playback in the headless run (files verified byte-identical to IX's); the live tracker Sheet (blocked on
purpose: Mike runs the 99999 trial and deletes the row).

## Go-live, 12/25/2026 morning (Pacific)
- `git init -b main`, one commit `c845e2f` "Time Warp X: Vietnam (1964–1993): five routes, hub, worksheet, research memos, QC record"
  (214 files), `gh repo create mrjorgensenshistory/Time-Warp-X-Vietnam --public --source=. --remote=origin --push`, Pages enabled by API
  (legacy build, main / root, `https_enforced`), status `built`.
- `curl -sI` on the index: 404 at 08:46:32, 08:46:42, 08:46:52, 08:47:02; **200 at 08:47:13**. Then 200 on `kovic.html`,
  `benavidez.html`, `tinker.html`, `ali.html`, `evans.html`, the worksheet PDF, `hub_theme.mp3`, `images/card_kovic.jpg`, `memes/gump_1.gif`.
- Full live HEAD check: `165 live assets checked; 165 returned 200; not 200: []` (index, five pages, PDF, three MP3s, 117 photos, 38 GIFs).
- **No live run and no tracker post was made.** The first real post (Mike's 99999 trial) will create `Tracker — Time Warp X Vietnam
  (25-26)` in Drive; delete that row before class.
- Live URL: https://mrjorgensenshistory.github.io/Time-Warp-X-Vietnam/
