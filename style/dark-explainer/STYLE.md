# NIGHT RAIL × CAPTION NEWS (Sharath, 5 Dec 2026, 8:27 PM) — used for the Vande Bharat long-form + Short
PRIMARY GRAMMAR = Lemo-Opuscar "Caption News" (read $LIB/styles/caption-news/STYLE.md in full: sound-off-first huge captions slammed in 2-3 chunks with ONE keyword on a coloured block, rolling numbers, a SOURCE tag that slides in whenever a figure appears, hard cuts on a 120 BPM half-beat grid, ledger-style data cards, split screen, lit 3-panel grid, freeze + question, one turn). Adapt it:
- ENGLISH ONLY: one huge English caption line (Montserrat 900, ~88 px, chunks separated by |, keyword in {}), plus a smaller English context line under it (Montserrat 500, 33 px). One line each, never wrapped; caption ≤ x≈1450 on 16:9 (face bubble).
- Keyword block = BLUE #4C8DFF with white text (never honey yellow). Gains/highlights = MINT #34D399. No red/yellow palette.
- No real footage is reachable from the cloud runs (Wikimedia/Archive are blocked), so the "footage" layer is our own animated Night Rail train scenes (below) + simple vector scenes. Never fake footage; no channel logos of real broadcasters.
- Channel bug top-left: blue block "BEYOND THE STACK · <TOPIC>"; source tag under it ("SOURCE" + e.g. "Indian Railways · ICF Chennai") on every number.
- news.html = WORKING reference: Night Rail train engine + caption-news overlay (bug, source tag, rolling 160 km/h card, chunk-slam caption with blue keyword block, context line). Start from it. Look at reference_caption_news.png / .gif.
Other Lemo styles allowed for short inserts if they help a beat (keep the Night Rail colours): blueprint (how motors sit under the floor), dataviz (speed / acceleration comparison), iso-infographic (inside a coach).

Sharath approved this look (reference_16x9.png, reference_motion.gif). scene.html is a WORKING canvas engine with a deterministic render(t) (open scene.html?t=1.5) — start from it and extend it; don't rebuild the train from scratch. Original scenes only; never copy another creator's frames or wording.

## COLOUR THEMES — ROTATE (Sharath, 5 Dec 2026: "don't keep the same look" → 9:44 PM: "2 light and 2 dark colour combinations")
scenes.html has 4 palettes (PALETTES in the code; pick with ?pal=<key> or set PAL in the project). Preview: reference_color_themes.png.
1. night     — DARK  · Night Blue + Mint            (bg #060E22→#10275A, accents #4C8DFF / #34D399, white text)
2. plum      — DARK  · Plum + Coral                 (bg #12081F→#2B1247, accents #A78BFA / #FF7A6B, white text)
3. sky       — LIGHT · Sky White + Royal Blue + Emerald (bg #F7FAFF→#D6E3F7, accents #2563EB / #059669, navy text #0F1B33)
4. mintlight — LIGHT · Mint White + Teal + Violet   (bg #F6FCF9→#D3EDE1, accents #0F766E / #7C3AED, deep-green text #0E231B)
ROTATION (Sharath, 5 Dec 2026, 9:45 PM — "one video, one colour combination, so uniformity is maintained; Vande Bharat = night blue + mint, the next long-form = plum, and so on"): ONE palette per video, used in every scene. LONG-FORM videos rotate: read the PALETTE line of the most recent LONG-NNN ledger and use the NEXT one in the order night → plum → sky → mintlight → night… (no LONG PALETTE yet → night). SHORTS/REELS do not rotate on their own: a Short uses the SAME palette as the long-form it is based on (the LONG ledger it links back to); a standalone Short uses the palette of the most recent long-form. A TOPIC REQUEST that names colours wins for that video (Vande Bharat Monday video + its Tuesday Short = night; the next long-form = plum). Write "PALETTE: <key>" in every ledger.
Light themes: text/labels come from PAL.text / PAL.text2 (dark), never hard-code white; keep contrast ≥ 4.5:1; no stars on light themes.
Never: gold, cyan, red + yellow combos, cream/beige backgrounds. The Vande Bharat train keeps its real orange/grey livery in every palette.

## SCENE LIBRARY — APPROVED (Sharath, 5 Dec 2026, 9:22 PM: "create multiple animations like this, don't repeat animations")
scenes.html = 9 ready, distinct, approved animations (open scenes.html?scene=<name>&t=<sec>; window.render(t), window.DUR, window.READY): 
hook (train arrives, "HOW DOES VANDE BHARAT ACTUALLY WORK?") · drag (normal train: one engine drags all, couplers stretch) · push (every coach pushes, mint arrows) · race (who pulls away faster, cross/tick) · brake (braking + energy back up the pantograph) · morph (old coaches flip into Vande Bharat coaches) · doors (automatic doors slide open, sealed gangways) · aero (boxy front vs aero nose airflow) · outro ("ONE TRAIN. MANY ENGINES." + subscribe).
Overview: reference_scenes.png. RULES for the Monday video:
- Use EVERY library scene AT MOST ONCE, in story order, re-timed to the narration (stretch holds/slow parallax, keep motion every 2-3 s). Change the on-screen words to match the script (keep them short, spelled right).
- A 6-min video needs ~25-35 more beats: build NEW scenes with the same drawing functions (vbCoach/loco/icf/bogie/wheel/pill/tick/cross/arrow/rail/wire/sky) — never reuse the same animation twice. Ideas: Made-in-India factory (train set rolling out of a shed), map route line with the train dot, speed counter rolling up, acceleration graph drawing, seat/interior cutaway, Kavach-style signal boxes (only if verified), number cards with the caption-news SOURCE tag, timeline of versions, passenger-time-saved bar chart.
- Mix with caption-news captions (news.html) on the bottom-left; keep the bubble corner clear.

## ANIMATION LEVEL — Sharath's reference (5 Dec 2026, 9:16 PM): "this kind of animation"
Sharath sent a reference clip (AI-made, messy text) showing the animation he wants: DETAILED illustrated trains (not flat boxes), normal-train vs Vande Bharat comparisons, check/cross icons, labels popping in, one train turning into the other, his bubble bottom-right. compare.html is the clean, approved version of that — USE ITS DRAWING FUNCTIONS for every train in the video:
- vbCoach(X,Y,w,h,wheelAngle,motorGlow,isNose): detailed Vande Bharat coach/nose (gradient orange body, grey roof + AC units, glossy window band with reflection, doors, grey band, skirt, bogies with spoked wheels, mint motor block, headlight).
- loco(...) + icf(...): the normal train (boxy electric loco with pantograph + "NO MOTOR" coaches) in muted blue-grey.
- bogie()/wheel(): rotating spoked wheels on bogie frames. pill(), tick(), cross() for labels and verdicts.
- Beats to build with them (6-min video ≈ 40-60 scenes; something moves every 2-3 s): the RACE (two lanes, eased differently, progress bars, cross/tick — compare.html), "one engine drags all" (chain/tension arrows stretching from the loco), "every coach pushes" (motor blocks pulsing front-to-back, mint push arrows under each coach), braking race (stopping distance bars, regenerative energy arrows flowing up the pantograph), morph (normal train's coaches swap to Vande Bharat coaches one by one), comfort beats (door slides open, coach interior cutaway), aero nose (airflow lines over the nose vs the boxy loco).
- Cleanliness rules (the reference was messy — never do this): every word spelled right and checked in screenshots, no overlapping labels, max 2 labels on screen at once, consistent sizes, nothing behind the face bubble, nothing touching frame edges except trains entering/leaving.

COLOURS (Sharath: NO gold, NO cyan, NO red/yellow "reference" palette)
- Background: deep night blue gradient #060E22 → #10275A → #060D1E, faint twinkling stars, far city skyline #0B1B3D, hills #091634, ground #050B19.
- Accent 1 = BLUE #4C8DFF (sub-headlines, "speed/tech" pills, speed lines, pantograph spark). Accent 2 = MINT GREEN #34D399 (key-point pills, arrows, motor glow). Text white #F4F6F8. Nothing else bright.
- Vande Bharat train in its real livery: saffron/orange #F26B1D body, grey #A9B2BC band, dark windows #14212C, aero nose with headlight. A normal train for comparisons: plain blue-grey coaches #5B6B86 pulled by one boxy locomotive #2F4A7A (never the reference video's red loco + blue coaches).

TYPE: Montserrat Black 900 headline (white, ~128 px on 1920), sub-headline Montserrat Black in blue with glow, pills = Montserrat ExtraBold 40 px, rounded, 5 px outline + soft glow, dark translucent fill. Small "BEYOND THE STACK" wordmark top-left.

TRAIN ANIMATION (the hero — must look good every time)
- Train eases in from the left (cubic ease-out), then cruises with a tiny 1-2 px bob.
- Wheels rotate continuously; mint motor blocks under each coach pulse in a wave front-to-back (shows "every coach pushes").
- Pantograph touches the overhead wire; a blue spark flickers occasionally.
- PARALLAX: stars static, skyline slow, hills medium, catenary poles + sleepers fast, blue speed lines streak past → real sense of speed.
- Comparison scene: normal train (one loco dragging, coaches with no motors, slower ease-in) vs Vande Bharat (motors everywhere, faster ease-in) — same layout, side by side or one after the other.
- Other beats: acceleration race (two trains, progress bars), braking (regenerative: mint energy arrows flowing back up the pantograph), doors sliding, aero nose airflow lines. Something moves every 2-3 s.

LAYOUT
- 16:9 long-form (1920x1080): headline top centre, pills mid, train on the rail at y≈850. KEEP THE BOTTOM-RIGHT 420x420 px EMPTY for Sharath's face bubble (train ends before x≈1450, as scene.html does with scale 0.78). Captions centred/left of x≈1400.
- 9:16 Short (1080x1920): same colours/engine; headline at y≈300-450, train larger and centred around y≈1250 (crop to 2-3 coaches + nose), pills between; keep bottom 15% and right edge clear for app buttons. No face bubble on Shorts.
- Captions: bold white, current word highlighted MINT #34D399, never over the train.
