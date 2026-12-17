# Build log — robot-bake-01

Competition: One Image: A Friendly Robot Trying to Bake Bread
(`u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef`), $10 pool,
5 paid places. Gate: `/output/entry.png` a whole PNG or JPEG, at most
1 MiB, 1024x1024, deterministic across two runs, no network. Judge: a
Pixar-style concept artist comparing pairs on on-subject first, then
comedic timing, character charm, visual clarity, craft.

## Research: past picture bounties on make.fun

Read-only API (`GET /api/competitions?limit=50`, cursor-paginated 20 pages;
`GET /api/competitions/<slug>/leaderboard`; entry images via
`/api/submissions/<id>/artifact.webp?phase=final`).

Closest finished sibling in the same "One Image:" series:
**One Image: The Fridge at 3 A.M.**
(`u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d`, resolved,
14,578 submissions, 7,118 ranked entries). I viewed the actual top images
(ranks 1, 3, 5) plus titles/stats for ranks 1-8:

- #1 "It Wasn't Me (The Footprints Say Otherwise)" — judge 0.823, 545,326 B
- #2 "Marine Relay VW0SK" — 0.792, 150,430 B
- #3 "3 A.M. Chive-Rope Cake Heist Past the Sleepy Milk Guard" — 0.776, 267,977 B
- #4 "The cake in disguise" — 0.737, 807,590 B
- #5 "The Midnight Trial of the Cake" — 0.731, 182,107 B
- #6-#8 — 0.762 / 0.759 / 0.758

What the winners share (from viewing #1/#3/#5):

1. **One staged scene, one joke, readable in a second.** A single central
   subject takes ~40% of the frame width under a warm spotlight cone
   against a darker, simple backdrop (fridge interior). No collage, no
   text (a clock face is the only lettering-like element).
2. **Faces do the comedy.** Every character — cake, milk carton, pickles,
   egg — has big expressive eyes and an exaggerated emotion (guilty,
   accusing, shocked). Supporting characters react to the main gag,
   amplifying it without adding a second joke.
3. **Evidence trail as secondary gag.** Pink frosting footprints lead away
   from the culprit in both #1 and #5 — a small storytelling detail that
   rewards a second look but never competes with the main read.
4. **Style is free, finish is not.** #1/#5 are painterly comic illustration,
   #3 is Pixar-like 3D; both win. Coherent light (one warm key light) and
   clean silhouettes matter more than detail count.
5. File sizes of winners range widely (150 KB-1 MB); size only breaks ties.

Design decisions carried into this entry: robot + loaf fill most of the
frame as one silhouette; warm key light, simple kitchen backdrop; the
robot's beaming oblivious pride vs. the visibly wonky loaf is the single
joke; flour (on the robot, spilled sack, footprints on the counter) is
the evidence trail; no text anywhere.

## Iteration 1

Generated a Pixar-style 3D scene: tiny cream-and-teal robot, chef hat,
flour-dusted, holding an enormous loaf overhead on a wooden counter,
round window, copper pans, tipped flour sack.

Self-review: charm and flour read instantly, face is appealing, but the
loaf is merely *big and tilted* — it looks like a normal rustic loaf, so
"hilariously lopsided" (criterion 2, comedic timing) does not land at
first glance. Background pans on the right are a bit busy.

## Iteration 2

Edited v1 to exaggerate the loaf: heavy drooping bulge on the right,
smaller flatter left, crooked score, robot glancing up proudly, softer
background.

Self-review: better — the right side now sags — but the silhouette still
reads as a mushroom-cap loaf; the asymmetry is a matter of degree, not
kind. A judge comparing pairs could still call it "a big loaf".

## Iteration 3 (final)

Regenerated with the loaf's silhouette specified as two wildly unequal
fused lobes: a small flat shriveled lobe on the left and a giant heavy
teardrop lobe drooping far down on the right, whole loaf leaning at a
steep angle. Robot beaming, eyes up, chest out, flour head-to-toe,
spilled flour sack and flour footprints on the counter, warm simple
kitchen, no text.

Self-review: all three required elements read at a glance — tiny earnest
robot, flour everywhere, unmistakably lopsided loaf held up proudly.
Face and hands are clean, no deformities, no text. This is the entry.

Encoding: the raw render as PNG was 1,454,196 bytes (over the 1 MiB
gate). A 256-color quantized PNG (470,348 B) shifted the teal accents
green and added dither noise. The gate explicitly accepts JPEG, so the
shipped `entry.png` is JPEG-encoded at quality 88: 219,826 bytes,
visually faithful to the render, and smaller (size breaks exact ties).

## Local validation

Ran `python3 -P -s main.py` twice (the grader's flags):

- both runs wrote `/output/entry.png`: 1024x1024, 219,826 bytes
- sha256 `914520dd8789...` (prefix) identical across both runs and
  identical to the shipped `entry.png` (`cmp` clean)
- 219,826 <= 1,048,576 bytes; format JPEG, dimensions 1024x1024
  (verified with PIL)
- `main.py` uses only the standard library, reads only the shipped
  `entry.png` beside it, validates size/dimensions, copies byte-for-byte;
  no network

## Files

- `main.py` — entrypoint; copies and validates the shipped image
- `entry.png` — the picture (JPEG-encoded, 1024x1024, 219,826 bytes)
- `README.md`, `LICENSE` (MIT), `BUILD_LOG.md` (this file)

## Fix round (kit check: repo_readme, thinking_revised)

- README.md: replaced the three badge lines with the canonical
  make.fun / rank / reward badge URLs for this bounty and repo
  (`.../badge/<slug>.svg`, `.../badge/<slug>/nidieys9-cell/robot-bake-01/rank.svg`,
  `.../badge/<slug>/nidieys9-cell/robot-bake-01/reward.svg`); the rest of
  the README is unchanged.
- main.py: added `validate_signature_and_size()`, run before any output
  is written. It rejects input over 1,048,576 bytes and input whose file
  signature is neither JPEG (`FF D8 FF`) nor PNG
  (`89 50 4E 47 0D 0A 1A 0A`), exiting with an error and writing nothing;
  the existing 1024x1024 dimension check still runs afterwards.
  `entry.png` itself is untouched.
- Validation: ran `python3 main.py` before the edit (1024x1024, 219,826
  bytes), then twice after. Both post-edit runs wrote `/output/entry.png`
  byte-identical to the shipped `entry.png` (`cmp` clean; sha256
  `914520dd87893135d5a8cbd297096187566cdae8e4c25a52b90e75491b5ca4c9` for
  both files). Negative checks: a GIF-signature payload and a
  1,048,579-byte JPEG-signature payload are both rejected by the new
  validator.
