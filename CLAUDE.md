# The Collective: 3D orchestra website (handover brief for Claude)

Read this first. It replaces the project memory of the previous Claude workspace (copied in `docs/claude-geheugen/` for detail).

## What this is

The Collective is a Dutch consultancy (domain thecollective.nu). Its framework is explained with an orchestra analogy. This project turns that analogy into a three.js scene with a scroll story: one scroll = one frame, the camera flies through an outdoor concert in a red earth bowl.

- Owner: Kai. Write to Kai in **Dutch**. Site texts are **English**.
- Existing 2D site: https://kjvcs.github.io/The_Collective/ (repo kjvcs/The_Collective; Kai uploads files himself). Style reference: https://kriss.ai/home/front-desk
- Current story line: `docs/verhaallijn-v3.md` (11 frames, 4 parts, 9 scrolls). Open points: end of that file and `docs/aanpassingen-na-de-scan.md`.

## How Kai likes to work

- Kai is new to this. Spar first: ask short questions answerable with one letter, mark your recommendation with ★, and challenge the direction when it seems off.
- Show example images (screenshots) before building a change into the site, then publish only after Kai picks.
- Kai dislikes endless scrolling and "artificial" effects (a zigzag-line tension effect was rejected; the tension now comes from the orchestra itself).
- Plain language, no jargon, short answers.

## Working together (Kai and Maarten)

Two people work on this site, each with their own Claude. These rules keep the work in one line.

**Start of every session**
1. Fetch the newest `main` (and the branch you are continuing, if any).
2. Read the top block of `OVERDRACHT.md` (the latest version) and the open pull requests.
3. Tell the person in three sentences where things stand before changing anything.

**While working**
- Never commit to `main` directly. Branch from the newest `main`: `<name>/<topic>`, e.g. `kai/nieuwe-intro`, `maarten/perf-fase4`.
- Never start from an old local copy or a file from another Claude project: the repo is the source of truth.
- Small, clear commits.

**Finishing a version (handover)**
- Add a block at the top of `OVERDRACHT.md` (Dutch), using the headings in that file.
- Open a pull request to `main` with the same block as description (the template in `.github/pull_request_template.md` has the headings).
- Never merge your own pull request: the other person reviews first. Merging = going live.
- After the merge, tag `main` with the version (`vX.Y`), so every version can be found and restored.

## Framework (content rules)

- 3 building blocks: **Plan** (the piece: what we play and the budget), **Blueprint** (the score: design of business, data, tech), **Means** (the orchestra: people, skills, tools, funding).
- 2 dimensions: **Run** (tonight's concert, organised by function) and **Change** (next season's symphony, in rehearsal; multidisciplinary teams around a value stream).
- **Orchestration** = the conductor. The conductor is NOT The Collective; The Collective is not in the picture, it helps the orchestra.
- "The score" = Blueprint only, never the whole framework. Part 4 must not name specific services or products; cheeky tone is wanted.
- Framework figure: a square (Maarten, 4 Dec 2026; Kai had chosen the round "B2" on 20 Oct and kept it open, to confirm in the pull request): Orchestration as the square frame with its arrow, three bands (Plan, Blueprint, Means) ending where Change ends, two columns Run and Change rising above the bands with their names and notes inside, one margin all round; a blurred glass square behind it. The compass in the cards is the same square without words, lines or colour (tints of white).

## Visual rules (art direction, see `docs/inputs/`)

Wide horizon, small ensemble, only the conductor bright orange-red (long red coat), white plaster stage with texture and shadow in a smooth red earth bowl, low lavender hills, muted sky. No film grain or lens fringing (Kai removed the "video filter" on 25 Oct 2026); the colour grade of the film pass stays. No saturated blue or green, no pure grey or #000, no stock photos, no heavy card borders. Musicians in black concert dress on black chairs; audience in dark evening wear. No grain field in the opening shot.

Type and controls (Maarten, Dec 2026, "the gallery look"): one typeface, Instrument Sans from Google Fonts (SIL Open Font License; 400 and 500; it replaced Inter). Two tones: white #EDEDEB for what it is, light grey (paper at .72, as before the gallery look) for context, eyebrows and running text (12–13px). Logo "The Collective" top left: 10px small capitals, letter spacing .22em, centred on the menu line; menu Framework and About light (#EDEDEB); when About comes or goes it fades in place (taken out of the flow at once) while Framework glides to its new place in one move (story.js, `MENU_GLIDE`, a FLIP with element.animate). The compass in the cards is 52px (phones 36px). No serif and no italics, no pill-shaped buttons; corners square everywhere (`--radius-btn` and `--radius-glass` are 0; the framework figure's parts and frame too, `RX` and `FR` are 0 in story.js, so the compass and the glass behind the figure, `FW_R`, are square as well). The story cards and the player bar have no glass: the words stand on the film over a soft dark veil (`.veil`), the compass stays top right in the card; About, the drawer and Backstage keep their blurred glass for reading. Player bar: 1px segments with a 4px gap, no dot, thin icons (stroke 1.25) in 44px targets, its first and last icon on the card's edges. Sound on?: Yes and No each in a small square block (Yes light). The framework figure keeps its own look (fields, white frame and arrow, its sizes), untouched by the gallery layer. No dividers. These rules live in one layer at the end of bron/site/styles.css ("The gallery look", `:root`-scoped so it outranks the rules above; the old rules it overrides are still to be cleaned up). Restart Soft (the 2D site's font) is only available as a trial here, which may not go on a public site or in Git. The framework figure is drawn with fields, not lines.

## Design system (tokens in bron/site/styles.css, `:root`)

Every size on the page comes from a token; don't type a px or rem value for spacing or text in a component, pick the token for its role (add a token if a role is missing).

- Space, a 4px scale: `--space-1` 4 (icon and text, a tight list) · `--space-2` 8 (within a group: title and sub, chips, label and its line) · `--space-3` 12 (a label and its content) · `--space-4` 16 (between paragraphs and related blocks) · `--space-5` 24 (between blocks in a card, card padding, before an action such as the Backstage button) · `--space-6` 32 (between sections in a drawer or page) · `--space-7` 48 (page padding, About) · `--space-8` 64. On full pages that must fit the screen (Backstage): `--space-block` and `--space-section` (they shrink on low screens).
- Padding: every button `--pad-btn`, every chip `--pad-chip`; radius `--radius-btn` (buttons, chips), `--radius-glass` (panels).
- Type, one role per size: `--text-micro` (logo, name in the player bar) · `--text-ui` (kickers, small headings, buttons, labels) · `--text-body` (running text) · `--text-chip` (chips, tabs, link lists) · `--text-item` / `--text-item-sm` (problems; the smaller on low screens and phones) · `--text-voice` (one voice for a heading block in drawers and on About: label, title and question stacked in one size, white what it is and grey the context; every link is body-size text with a small square arrow `--arrow-sq`, grey and white on hover, no button; the story cards keep their larger title with a grey label) · `--text-h4` (column heading, method name) · `--text-h3` / `--text-h3-sm` (card and drawer titles) · `--text-title` (page titles) · `--text-beat` and `--text-lede` (every line over the film: the opening, beats, captions, and the line under it; also "Our framework" and its hint, so they match "What holds it together"; that block sits `--fw-gap` (40px: space-6 + space-2) above the frame in the build-up and on the framework stop alike).
- Pictures in their own units: `--pic-text`/`--pic-text-sm` (Backstage pictures).
- One heading design for the drawers, the story cards and the Backstage page: label grey and title white in `--text-voice`, then running text (Maarten, 4 Dec 2026; the story cards keep a small grey label in `--text-ui`). About keeps its large title (`--text-title`) with the column headings in `--text-voice`; the story cards use the drawer design too.
- Narrative rule (Maarten, Dec 2026): big centred lines (beats) only between the acts (opening and twist, fw, question, the framework stop, The Collective); inside the five parts (plan…d2) only the card speaks. The card container (`.panels.is-up`) slides in once on entering Plan and out once at question; between the parts only the card's content crossfades (.25 s) as the camera starts to move (`.panel.is-on`); the line by the bars crossfades (`setCap`); reduced motion switches at once. The card never grows taller than about 60% of the screen (61vh) or into the player bar (`max-height`, scrolls inside); phones leave out How it connects in the cards; the menu (Framework, About) stays on one line on phones.
- No hardcoded sizes in components and no unused rules: when a part goes, its CSS goes too (cleaned 4 Dec 2026).
- The framework figure (SVG units): every name (Plan, Blueprint, Means, Run, Change, Orchestration) and every sub (the piece, the conductor...) is `--fw-text`; only the notes under Run and Change are `--fw-note`.

## Files

```
index.html                built website, in the repo root so it is the main URL (~1.3 MB: scene code and the conductor's avatar inlined); links site/styles.css, site/icons/, site/orchestra.glb, site/audience.glb
site/styles.css           the website's stylesheet, copied by the build (linked with ?v=<hash> so browsers never keep an old one)
site/orchestra.glb        the baked musicians and rehearsal players with all their textures; copied by the build from bron/assets/baked/, linked with ?v=<hash> and preloaded; the loader waits only for this
site/audience.glb         the baked audience (geometry; it reuses the orchestra's textures), loaded in the background after the orchestra and faded in
site/3d.html              tiny redirect to ../ (old links keep working); written by the build
site/orkest-model.html    built model only, free orbit camera + isolation panel (for checking the scene; not linked from the website)
site/icons/               favicon (same as the 2D site: dark square, vermilion dot), linked from both pages
bron/build.py             builds both pages from the sources below
bron/model/               the 3D scene (shared by both builds)
  head.html               page shell + scene config (STAGE, BOARD, colours, camera presets)
  body.js                 renderer, film-look post pass, materials, stage/bowl/board/rehearsal geometry, the land beyond the bowl (one procedural terrain, settings in LAND in head.html), hierarchy
  _dress_src.js           concert dress helpers
  _people_common.js       shared by site, model page and bake: Rocketbox materials (rbMaterial, tintBody), register/unregister, the live conductor
  _people_bake.js         the people pipeline (seated poses by IK, head swaps, baking skinned meshes, dress, audience) and the export; only in the bake page
  _people_rest.js         site and model page: loads orchestra.glb (progress for the loader), then audience.glb in the background; rebuilds the materials from the recipes in the extras, places and registers everyone, builds the two conductors
  tail.js                 model-only UI: isolation, scene tree, click-to-select, cameras
  layout-gen.py           older generator for the seating layout (reference)
bron/site/                the scroll story (replaces tail.js in the site build)
  head.html               all text panels and the loader (plain --color-bg screen with the opening text and a percentage); paths are relative to the repo root (site/styles.css, site/icons/)
  styles.css              all website CSS
  content.js              the words of the problems (cards + left panel) and framework parts (right panel); edit text here
  story.js                STOPS (frames), camera moves, focus/fade, melody lines, glow, tension, input, side panels
bron/assets/rocketbox/    pre-processed Microsoft Rocketbox avatars (FBX + textures), MIT licence
bron/assets/heads.json, prefix.json   head geometry used to give musicians varied faces (bake only)
bron/assets/baked/orchestra.glb, audience.glb   output of the bake (committed): meshopt-compressed people + the original JPG/PNG textures as named images (each texture in the first file that needs it)
bron/bake/bake.py         the bake: builds bron/bake/bake.html (build.py bake), runs it in Chrome, GLTFExporter, gltfpack v0.18 (downloaded to bron/bake/.bin/, gitignored), adds the textures
bron/assets/pipeline/     scripts that produced the processed assets (reference; originals from github.com/microsoft/Microsoft-Rocketbox)
bron/test/                Playwright screenshot scripts (open.js: shared launch + open by URL)
docs/                     story line, scan, change list, part 4 text, model purchase research, inputs from Kai
beelden/                  latest reference screenshots
```

## Build and test

```
python3 bron/bake/bake.py      # -> bron/assets/baked/orchestra.glb + audience.glb; only after changing the people (poses, clothes, colours, faces, seating, _people_bake.js/_people_common.js)
python3 bron/build.py          # -> index.html (+ site/styles.css, site/orchestra.glb, site/audience.glb, site/3d.html redirect)
python3 bron/build.py model    # -> site/orkest-model.html
python3 bron/build.py test     # -> test.html (in .gitignore): seeded Math.random, fixed time for what keeps moving (window.__perfT), window.__perf (renderer, scene, camera, film, groups)
```

Performance and visual checks (Python Playwright with the installed Chrome and the GPU; see docs/perf.md):
```
python3 bron/test/perf.py --label <name>                  # sizes, load times, draw calls, triangles, counts, heap, fps
python3 bron/test/compare.py shoot                        # reference screenshots of every stop at 1440x900 and 390x844 -> bron/test/ref/ (in .gitignore)
python3 bron/test/compare.py check --label <name>         # shoot again and compare with the reference (mean difference, diff images)
```

No npm needed for the build. three.js r147 loads from cdn.jsdelivr.net (UMD build, legacy colour mode: hex colours are linear), including GLTFLoader and libs/meshopt_decoder.js (meshoptimizer 0.18, which is why the bake uses gltfpack 0.18).
The pages fetch site/orchestra.glb and site/audience.glb, so they only work over http (a local server or online), not by opening the file (file:// blocks the fetch).
Baked people: each person is a node "Lichaam" with extras { list: "mus"|"aud", i, outfit } and is attached to MUS[i].m / AUD[i].m; every mesh has extras { n: name, spec: material recipe }. gltfpack puts each mesh in a child node that undoes the quantization (the recipe stays on the named parent) and quantizes the UVs with one texture transform per file, which the loader copies onto the textures (the audience gets clones of the orchestra's textures with its own transform). The late audience is registered at opacity 0 with userData.fadeIn, so the focus loop switches it on (at once out of view, on arrival in view). While the loader is up, the scene is drawn 4 times a second (nobody sees it). goTo waits (waitGo, at most AUDIENCE_WAIT = 8 s) when the target stop would show the audience before it has loaded; the rehearsal tint is one dark charcoal (REH in _people_bake.js), Kai's choice. The glow stops (t2, m2) only light the instruments; the musicians keep their colours (the old grey step is gone, Kai). The bake must reproduce the old pipeline exactly: same MUS/AUD order, same womenSeen counting.

Screenshots: serve the folder above the repo first (`cd ~/Downloads && python3 -m http.server 8099`). The scripts open the site by URL (default http://127.0.0.1:8099/the-collective-3d/; pass another URL or a file path as the first argument), never by pasting the HTML into an empty page, because the site uses relative paths.
```
cd bron/test && npm install
PFX=out/a STOPS='["open","t5","c0"]' WAIT=4000 node story10.js     # MOB=1 for a 390x844 phone
```
`open.js` uses the Chromium of the earlier sandbox (software GL) when it exists, otherwise the installed Chrome.
`story10.js` reads `STOPS` (indices or stop ids) and saves one PNG per stop. `poster.js` made the old loader photo (no longer used: the loader is a plain dark screen, and the brand and the buttons fade in once loading is done, class `is-ready`; the player bar stays hidden at the opening (`is-intro` on body) until the first step, and an arrow down (`.scroll-cue`, a step on click) appears after the sound question (Maarten)). `ten.js` screenshots the tension stop at given times. Loading takes ~2 minutes under software rendering. `window.__story` exposes `go(i|id)`, `stops`, `pause(bool)`. Without Node, Python Playwright with the installed Chrome works too (`channel="chrome"`, loads in seconds with the GPU).

## How the story code works (bron/site/story.js)

- `STOPS` array: one entry per stop. Fields: `id`, `name` (timeline name; on the first stop of each segment, and on `d1` where the label changes mid-segment), `ch` (part index, informational), `cam` (`K(pos,target,fov)` or `frame(box,dir,fov,k,lift)`), `seq`/`bar`/`hold`/`dur` (stops with the same `seq` auto-play as one frame; `bar` groups steps for the fill timing), `beats` (centred texts), `panel` (left panel id), `fw` ("big"/"side"/"coll") + `show` (framework figure), `focus(tags,t)` + `fallen` (what stays lit), `glow`, `chaos`, `off` (tension), `booth`, `late`, `coll` (part 4), `shade`, `fore` (dark, blurred foreground over the audience), `caption` (shown in the card right under the title, same size, grey: "2/4 · One melody, many hands"; there is no caption over the scene any more; the titles show from the first step), `line`, `problems`.
- Scrolling during a sequence jumps past the whole sequence; Next does the same.
- The two melody lines (b3, b4) use the panel palette (vermilion and cream) with the same fine strokes as the lines in "It isn't"; leaving Blueprint they are gone at once.
- The Orchestration arrow is driven by story.js (`drawArc` / `arcTick`): the line draws itself and a separate head path rides on its end. On the framework frame (`fw: "big"`) it loops (drawn, held, then the tail runs after the head until both are gone); elsewhere it draws once; reduced motion shows it whole.
- Story panels (Plan, Blueprint, Means, Orchestration, Run and Change): the compass (the framework small, top right; the own part lit), kicker "Part · the metaphor", a sentence as title, the body text, then "How it connects" (`.panel__rel` with `data-rel`: a small heading and one plain line on how the part relates to the others; the compass lights only the card's own part, the rest stays grey (Maarten, 5 Dec 2026); Kai rejected coloured or underlined words in the sentence, 2 Dec 2026), then a Backstage button (`data-backstage`: to the problems stop with that part open). In a part that plays by itself the card builds up with the steps (`data-build="n"` = from step n: header and compass, then title, then text); no placeholder text. The card comes in after a short rest (.95 s) and a light veil (`.veil`) darkens its side of the scene.
- Backstage page (`door` in story.js, Maarten v1.4): the Backstage button under the framework on the problems stop (`data-door-fw`, Maarten: opens at the open part, else with the open problem as lens, else at Plan; the side panels have no button of their own) unfolds into a full-screen page of one glass sheet. Bar: "Backstage", the part tabs (one line slides under the chosen tab), the Backstage pass button (the paid part: a small window with the password and a mail link) and the close cross. A tab: kicker, the part's question as title (`PARTS[k].question`; Run and Change: `RUN_AND_CHANGE`), its `intro` (else `INSTRUMENTS_TEXT.lead`); left the picture (`instSVG`, sized to the screen by `fitView`; light fields fitted by `fitHalos`) with the methods grouped by stage (Plan: a column under each stage, or rows on a low screen, `fitCols`); right the chosen method (`ABOUT`, running into the public `teaser` of its pass text, fading out), a lock line, then "How it connects" (`CONNECTS`) and "Problems it helps solve" at the bottom, level with the last methods. A problem opens in place in its list (the answer, Solved in with the parts as chips, a lock line; no marks in the tabs); Solved in goes to that part with the same problem open. Phones: the picture, then the text, then the methods. Blueprint's picture (`BLUEPRINT_MAP`): domains across, value streams as arrow boxes, capabilities A-E with moving process lines; pointing at one grows it open with Process, Data, Tech. Spacing comes from the design system (below); no dividers.door`; no dividers. The upper section (bar, heading, picture, methods) must fit a desktop screen (1440x790 up). Pass texts: `site/backstage.json`, written by `bron/backstage/encrypt.py` (with a 60-word public `teaser` per item) or given teasers by `bron/backstage/teasers.py` with only the password.
- Body text in panels and on the About page uses the tokens `--text-body`, `--leading-body` and `--color-body` (one place to change size and colour; smaller on phones). Problems view: headings "Problems we see" and "Our framework" share one line at `--problems-top`; the framework (`--problems-fw-size`) sits level with the first problem. On desktop `--problems-top` centres the block (headings plus framework) vertically; the camera puts the stage below it (phones: up behind the framework), so the list stands on dark ground.
- Framework stop (`problems` in STOPS, timeline name "Our framework"; Maarten, Dec 2026): only the framework, centred (phones: as large as in the build-up), its heading and hint, and the Backstage link under it. The problem list and the problem side panel are gone: the problems live in Backstage ("Problems it helps solve" per part, a problem as lens). The figure is as large as in the build-up (`--problems-fw-size`); with a part open it moves left on desktop only as far as the panel needs (wide screens: it stays put), with its heading and link; the panel sits `--space-6` right of the frame (`--fw-x`), not against the screen edge. Phones: heading, figure and link form one block centred on the screen; with a part open (`has-part` on body) the block moves up and the panel follows close under the link. The heading sits close above the frame (`--fw-lift`), the Backstage link close under its words (`--fw-foot`). A part in the figure opens a panel from the right (label and question as title, text, in your organisation; phones: under the framework and its Backstage link, at least 260px tall, `--drawer-top`); the Backstage link opens at the open part, else the last one opened, else Plan. Esc, the close button, a click elsewhere or leaving the stop closes it.
- "It isn't" (t1-t5) has no card (the player bar shows its name and progress). The cards of a part that plays by itself keep a bar per step (`.panel__steps`: its cut scenes, clickable), above the Backstage button.
- Player bar (bottom left, as wide as the card and right under it, no name in the bar (pointing at a segment shows its name above it); `<nav data-timeline>`, misty glass; with a card on screen it stays and comes in with the card (`has-card`), otherwise it shows on mouse movement and at each new part): previous, pause (only in a part that plays by itself), one segment per scroll step (a stop or a whole sequence, from `STOPS` into `SEGS`; the active one fills), Next, and the sound button (`data-sound`, Kai: all controls together). Hovering a segment shows its name above the bar. Top right, on one line also on phones (`.menu`): "Framework" (`#toFw`, to the problems stop; hidden there) and "About" (`#meet`; on the About page it is gone and Framework takes its place).
- About page: a team row (`.coll__team`) with both portraits (bron/assets/team/*.jpg, copied by build.py to site/team/ with a hash) and one line each. On small phones the page now scrolls a little.
- Programme boards (`BOARD.foot`, `NEXT.board.foot` in bron/model/head.html): "· PRESENTED BY THE COLLECTIVE ·" (Kai, 2 Dec 2026).
- Phones: the opening uses a longer lens (orchestra a little wider than the screen, with ground between the stage and the timeline); the opening text sits centred both ways, in the loader and after it, in the same size and place (`--text-beat`, `--text-lede`; the loader's percentage hangs below without moving it; Maarten); the Plan board, Blueprint, Means, Orchestration, Run and Change (d1, d2) use `abovePanel` (via `AP(cam, cardHeight, fit)`), which tilts and pulls back the camera so the subject sits in the free space above the panel on any phone height; on the problems stop the framework scrolls with the list (`--problems-scroll`). The audience's dark foreground ends in `--color-ground-deep`, the deepest shadow on the red bowl.
- "It isn't" sits centred between the rim of the bowl and the players (`data-between="dune"`, `duneY` samples `terrainH` along the view).
- "The complexity" (t1-t5): the whole orchestra stays lit during the flight (`fadeLate` on t1); from "Different roles" the sections light up one by one (`oneByOne`: strings with harp and piano, woodwinds, brass, percussion; one every `SECTION_STEP`, t1 and on in t2), and "One performance" (t3) lights them all again (Kai preferred the sections to small groups inside them). "Different roles" and "Different capabilities" (t1, `linesTo`), "Different perspectives" with the glow (t2), "One performance" together with the coloured lines (t3, panel palette). During the flight only "It isn't." shows; from arriving a line every `LINE_GAP` (0.9 s), the tension `TENSION_GAP` (1.9 s) after the last line; the holds of t1-t3 are derived from these. `fadeLate` on a stop (b2) keeps the rest visible until the camera has arrived. Big lens changes (fov ratio > 1.6) interpolate the framed size, so the flight never zooms out and back in.
- The figure dims and blurs behind a sentence and clears again by gliding (`flyCalm`: the SVG blur's stdDeviation is tweened, .3 s); the sentence shrinks and fades into its part's label (Maarten: as it was).
- Framework build-up sentences (Maarten, Dec 2026): Plan, Blueprint, Means and Orchestration fly in as a short sentence (`FLY_SENT`, key words white, the rest grey; the size of "What holds it together", `--text-beat` converted to the figure's units by story.js as `--fly-size`) that stays 2.0 s, then shrinks into the part's label; their steps last `FW_SENT` (2.7 s; f4 4.4 s so the arrow still goes round). Run and Change keep their name (white) over their sub (grey), in the same size.
- Backstage: before a pill is pressed the right column shows what the part is (`partDetailHTML`: the part's text; Run and Change both); a pill shows its method.
- Framework build-up (frame 3, f0-f6; on phones title and figure form one block centred between header and timeline, figure width `--fw-phone`): one part every `FW_STEP` (0.6 s); Run and Change come one after the other. The figure has no colours of its own: every part is a soft field without an outline, text sizes are in styles.css (`.fw .sub`, `.fw .lab--big`).
- Panels, problem cards (hover), the framework-parts and the diagram share `--panel-fill` (no borders); every close cross is `.close` (`.close--corner`, `.close--sticky`). The contact address lives once, in `CONTACT` (content.js): shown on the About page, copied by a click ("Copy" / "Copied"), and opened by Let's talk (mailto). The About page: title, a two-sentence intro, three columns and a contact row ("Recognise this?", Let's talk and the address); no kicker. Its close cross shows only when the page lies over another stop, opened with the button (`.coll.is-overlay`, from `meetFrom`); on its own stop (c0) there is none. On phones it may be as tall as the room between the header and the timeline, so it fits without scrolling inside from 375x667 up. Every close cross is drawn 9px (`--close-icon`) in a 32px hit area.
- The audience appears from "question" on (`AUDIENCE_FROM`); the programme board stands on the ground beside the stage, just outside the opening shot (and hidden in `open` on very wide screens). Faded figures cast no shadow (focus loop: `castShadow` only above opacity 0.5). The glow lights the instruments in their own colour (`GLOW_SELF`) with a touch of warmth.
- The audience, the grass and the board (hidden early on) change visibility only out of view: during a camera move they hold while their place is on screen, switch at once off screen, and fade after arriving (focus loop, `inView`).
- Merged frames: `orch`/`d1`/`d2` share seq "dims" (frame 7 into 8); `question`/`problems` share seq "you" (frame 9 into 10).
- Frame 2 ("The complexity" on the timeline) starts at `t1` (Different roles); its lines count from arriving. `oneByOne` (section by section) is used by t1, t2 and Means (m1). During a move the stop being left keeps the time it had reached (`fromSince`), so its timed focus does not jump back to its start.
- Things that come and go between stops (audience, grass, board, and every figure): out of view they switch at once; appearing in view they wait until arrival; leaving they switch (in 0.03 s) as the move starts.
- The orchestra is alive (Kai, 25 Dec 2026; "the orchestra is alive" in story.js, site only): everyone breathes and sways, the bows go up and down with the right arm. It runs in the vertex shader: `mergeUnit` gives each vertex `liveSway` and `liveBow` (Int8), `liveMaterial` adds the movement on top of a material's existing hook, `LIVE_DEPTH` does the same for the shadows. Reach and tempo: `LIVE`; instruments that stand on the floor: `STILL`. Off with reduced motion. The bow is found by its material name "Strijkstok"; the arm by `rel`/`rwr` in anatomy.json, so a new pose means a rebake.
- The orchestra plays the story (`ensemble`, `ENS`): still at the opening until the first step or the music, then an upbeat (conductor and bows up) and everyone starts; in t5 the strings stop once the brass has turned away. `ENS.clock` is the time played: the conductor and the bows use it, never `now`.
- The conductor's coat (`conductorBody`) grows out of the jacket (measured around the body, same red), so there is no seam at the waist; its shape stays (Kai rejected other coats, 27 Nov 2026).
- Tension (stop `t5`): brass players rotate away (`rotation.y`), conductor arms lowered via `poseArms`, see `tension()`.
- Render order: every mesh is transparent, so the land and stage (`env`) get `renderOrder -1` and are drawn before the people; otherwise a fading figure (depth on above .5) hid them and the sky showed through as a pale flash.
- Mesh tags (`tagsOf`): section, player, stand, conductor, audience, env, booth, grass; litOf decides opacity per stop. The focus loop updates opacity until it is exactly on its goal (an older skip of small steps let fades stall just above the cut-off, leaving faded people casting shadows).
- Shadows: `renderer.shadowMap.autoUpdate` is false; `shadowTick` redraws the map when a caster's `visible` changes, when the people arrive, while the brass turn (t5), and 15 times per second while the live conductor moves. Anything new that moves and casts a shadow must set `shadows.dirty = true`.
- The phone's status bar: a fixed dark `theme-color` (#1A0E0A). The pixel read-out (`themeTick`) and the 1px `.edge` strips are gone (Maarten, 5 Dec 2026): newer Safari takes its colour from CSS, not from the 3D image.
- Gotcha: a `//` comment in the middle of a line swallows the rest of the line once built; keep comments at line end.

## Performance rules (keep these on every change; background in docs/perf.md)

Measure before and after any change to the scene, the people or the frame loop: `python3 bron/build.py test`, then `bron/test/compare.py check` (must stay at the noise floor, about 0.2 or less per stop) and `bron/test/perf.py` / `bron/test/abfps.py` (interleaved, fresh browser per run; single fps runs on this Mac vary by 30 % or more).

1. No building in the browser. People are baked (`bron/bake/bake.py` -> orchestra.glb, audience.glb). A change to poses, clothes, colours, faces or seating means a rebake, never runtime code. Only the two conductors are built live.
2. Nothing large inlined in index.html. New models, textures or data go in their own file under site/, linked with a `?v=<hash>` (build.py does this) so caches never serve an old one. The loader waits only for what the opening shot shows; everything else loads behind it and fades in (see the audience).
3. Shadows are not redrawn every frame (`renderer.shadowMap.autoUpdate = false`). Anything new that moves and casts a shadow sets `shadows.dirty = true` (or a rate like the conductor's 15 per second). Static things never need to.
4. Draw calls: on the site, meshes that always fade together are merged per material after loading (`mergeUnit` in story.js). A new unit that fades or moves on its own (a stop's `focus`, a melody player, something that turns) must be kept out of its section's merge, like the brass and LINE1/LINE2 players. Splitting sections into their groups (cellos, horns) nearly doubled the draw calls (people in a small group share few materials), and even eight groups cost about 9 %: light whole sections where possible. Don't give a mesh its own material copy unless it must change on its own; share materials otherwise.
5. Material colours that change at runtime (glow) keep their original values in `glowMats`; never clone such a material without carrying that over. Shader hooks (onBeforeCompile) must be per material and must not replace another effect's hook (the tint was once lost that way); give each variant its own customProgramCacheKey.
6. Figures (people, audience, stands, grass, the board) switch in `MODEL_FADE` (0.03 s, Maarten, Dec 2026); only the land and the stage fade slowly. While a figure fades, `prePass` draws a depth-only copy first (renderOrder -0.5, after env at -1), so only its front shows, never its insides. What goes leaves as the camera starts to move (fadeLate stops: on arrival); what comes is put in place as soon as its spot is out of view (`seeMesh`, frustum), else on arrival. No longer see-through fades, no dither or alpha to coverage (a visible grid). The focus loop must always land exactly on the goal and update `visible`; late arrivals start at opacity 0 with `userData.fadeIn`.
7. Transparent meshes are sorted by their position: a merged or moved mesh keeps the average position of its parts, or faded players start showing through the floor.
8. Per frame: no DOM reads (getComputedStyle, getBoundingClientRect) unless something is actually animating; while the loader is up the scene is drawn 4 times a second only.
9. The canvas has `antialias: false` (the film target is multisampled); don't lower the pixel ratio, shadow map size or model detail to gain speed: the look must stay the same.
10. Test on phone size too (390x844) and without a GPU once in a while (Chrome with `--disable-gpu --use-angle=swiftshader`): slow devices show problems the Mac hides.

## Deployment (GitHub Pages)

Public repo github.com/The-Collective-dot-nu/the-collective-3d (moved from Maartenleon/the-collective-3d to the shared organisation on 20 Nov 2026; old links redirect), served by GitHub Pages from branch `main`, folder `/ (root)`, no GitHub Actions and no build on GitHub (the token has no Workflows rights; ask before adding Actions).

- Website: http://thecollective.nu/ (custom domain since 26 Oct 2026: `CNAME` in the root, set via GitHub; keep that file. The github.io address (now the-collective-dot-nu.github.io/the-collective-3d/) redirects there. Root `index.html` is the website itself; `site/3d.html` redirects there)
- Model builder: https://thecollective.nu/site/orkest-model.html
- Built files are committed: run `python3 bron/build.py` (and `model`) before committing; `index.html`, `site/styles.css` and `site/3d.html` are written by the build.
- All paths relative (no leading `/`, no localhost): the site lives under the subpath `/the-collective-3d/`. Pages is case-sensitive, macOS is not: keep file names and references lowercase and identical.
- `.nojekyll` in the root stays (no Jekyll processing). Do not move or rename folders without asking.
- Test before pushing: serve the parent folder (`cd ~/Downloads && python3 -m http.server 8099`) and open http://127.0.0.1:8099/the-collective-3d/; there must be no 404s.
- The repo is public: no tokens, keys, client names or internal documents. `docs/` holds internal notes and inputs (see the check of 24 Oct 2026 in the chat); decide with Kai what stays public.

## Licences and publishing

- Rocketbox avatars: MIT. three.js: MIT.
- If paid models are bought later (`docs/modellen-kopen.md`): email the seller first, never put purchased source files in a public GitHub repo, only publish the packed build.

## Open work (priority order suggested to Kai)

1. Client quote + one result with a number in part 4 (Kai supplies).
2. Final email address (placeholder soundcheck@thecollective.nu) and where "Let's talk" links.
3. Performance work on branch `perf` (see docs/perf.md): people baked into site/orchestra.glb + audience.glb, shadow map redrawn only on change, the loader waits only for the orchestra. Open: phase 4 (merging meshes, about 500 draw calls instead of 1,400).
4. Programme board text (frame 4) to confirm with Kai.
5. (done: the problem list moved to Backstage)
6. The 8 problems now come from docs/SYMPTOMS.md of the 2D site (bron/site/content.js); the panel texts (recognise, wrong, solve) are first drafts to check with Kai. Routes after frame 10 are on hold until Kai says otherwise.
