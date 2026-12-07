# ⚠️ SESSION SETUP — REQUIRED BEFORE ANY GIT PUSH (added 7 Dec 2026)

Each scheduled task run starts a **fresh session with NO repo access**. Before you can `git push` to this repo, you MUST do these two things at the start of the run:

1. **Call `mcp__claude-code-remote__add_repo`** with `owner=SharathKumar18`, `repo=beyond-the-stack-videos`, `access=push`. This links the repo to your session and grants push credentials. Without it, `git push` will fail with a 403 error.

2. **After add_repo tells you to clone**, run the clone command it gives you (or use: `git clone --depth 1 https://github.com/SharathKumar18/beyond-the-stack-videos ~/btsv`), then call **`mcp__claude-code-remote__register_repo_root`** with `owner=SharathKumar18`, `repo=beyond-the-stack-videos`, `directory=~/btsv`.

**The instruction "do NOT call add_repo" in STEP B of the trigger prompt is OBSOLETE** — it was written before repo linking was available for scheduled task sessions. ALWAYS call add_repo. Ignoring this will cause the entire upload pipeline to fail (GitHub push → 403, then HF/Drive fallbacks also fail on large files).

---

# anim/ — custom coded animations (DEFAULT visuals for every Beyond The Stack video)
Sharath, 5 Dec 2026: "If you can write code and run animations, generate unique animations for every topic." Every long-form is built from 20-30 and every Short/Reel from 8-10 UNIQUE, topic-specific, hand-coded canvas animations (one per story beat). faceless-shorts / Lemo-Opuscar styles are only the FALLBACK.

## Toolkit
- Template + helpers: ../style/dark-explainer/scenes.html (sky, rail, wire, pill, tick, cross, arrow, caption, detailed trains). Copy it to <project>/scenes.html, keep the helpers, REPLACE the scene table `S` with this topic's scenes. Add new topic drawing functions (detailed, shaded, layered — the trains in scenes.html are the quality bar: gradients, highlights, small details, moving parts).
- Look: ../style/dark-explainer/STYLE.md (night-blue background, BLUE #4C8DFF + MINT #34D399 accents, white Montserrat 900 headlines, glowing pills; NO gold/cyan/red-yellow/cream unless a topic request says otherwise). Approved quality references: reference_race.gif, reference_scenes.png, reference_caption_news.gif.
- Renderer: `npm i puppeteer-core@23` in the project, then `node anim/render.mjs <project>/scenes.html <scene> auto <out.mp4> 24 1920 1080` (Shorts: `... 24 1080 1920`). ~16 fps on the cloud box (a 6-min video ≈ 10 min). Every scene must expose window.READY / window.DUR / window.render(t) and draw on <canvas id="c">; render(t) must be deterministic (no Math.random without a seed, no Date.now).

## COLOUR THEMES — ROTATE (Sharath, 5 Dec 2026: "don't keep the same look" → 9:44 PM: "2 light and 2 dark colour combinations")
../style/dark-explainer/scenes.html has 4 palettes (PALETTES in the code; pick with ?pal=<key> or set PAL in the project). Preview: reference_color_themes.png.
1. night     — DARK  · Night Blue + Mint            (bg #060E22→#10275A, accents #4C8DFF / #34D399, white text)
2. plum      — DARK  · Plum + Coral                 (bg #12081F→#2B1247, accents #A78BFA / #FF7A6B, white text)
3. sky       — LIGHT · Sky White + Royal Blue + Emerald (bg #F7FAFF→#D6E3F7, accents #2563EB / #059669, navy text #0F1B33)
4. mintlight — LIGHT · Mint White + Teal + Violet   (bg #F6FCF9→#D3EDE1, accents #0F766E / #7C3AED, deep-green text #0E231B)
ROTATION (Sharath, 5 Dec 2026, 9:45 PM — "one video, one colour combination, so uniformity is maintained; Vande Bharat = night blue + mint, the next long-form = plum, and so on"): ONE palette per video, used in every scene. LONG-FORM videos rotate: read the PALETTE line of the most recent LONG-NNN ledger and use the NEXT one in the order night → plum → sky → mintlight → night… (no LONG PALETTE yet → night). SHORTS/REELS do not rotate on their own: a Short uses the SAME palette as the long-form it is based on (the LONG ledger it links back to); a standalone Short uses the palette of the most recent long-form. A TOPIC REQUEST that names colours wins for that video (Vande Bharat Monday video + its Tuesday Short = night; the next long-form = plum). Write "PALETTE: <key>" in every ledger.
Light themes: text/labels come from PAL.text / PAL.text2 (dark), never hard-code white; keep contrast ≥ 4.5:1; no stars on light themes.
Never: gold, cyan, red + yellow combos, cream/beige backgrounds. The Vande Bharat train keeps its real orange/grey livery in every palette.

## Rules
1. One scene per story beat: LONG-FORM 20-30 scenes (a 6-min video ≈ 12-18 s each, something moving every 2-3 s); SHORT/REEL 8-10 scenes (≈ 6-9 s each, a new visual idea every ~3 s inside the scene). NEVER reuse the same animation twice in a video, and don't reuse a previous video's scene unchanged — new topic = new drawings.
2. Each scene SHOWS the idea (mechanism, comparison, process, before/after, race, cutaway, map, counter, timeline), not just text on a background. Max 2 labels on screen at once; every word checked for spelling in screenshots.
3. Time scenes to the narration (data/lines.json from the cloned voice): scene N spans its lines; let the last motion settle 0.3 s before the cut.
4. QA before joining: `node` a stills pass (frame at 15/50/85 % of every scene) → contact sheet → look at it; fix overlaps, off-frame text, empty frames, typos. Long-form: bottom-right 420x420 stays empty (face bubble). Shorts: bottom 15 % and right edge clear (app buttons).
5. Join the scene mp4s in order (concat, re-encode), mux the cloned-voice audio, then the normal pipeline (face bubble for long-form, HQ encode, GitHub, upload).
6. FALLBACK (only if custom scenes fail twice or the run is past its time budget): build the missing beats with faceless-shorts styles (inside-out, paper-atlas, stick-story) or Lemo-Opuscar styles (caption-news grammar, blueprint, dataviz, iso-infographic) in the same blue/mint colours; note "VISUALS FALLBACK: <reason>" in the ledger and email.
