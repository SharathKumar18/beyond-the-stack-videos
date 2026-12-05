# anim/ — custom coded animations (DEFAULT visuals for every Beyond The Stack video)
Sharath, 5 Dec 2026: "If you can write code and run animations, generate unique animations for every topic." Every long-form and Short is built from 20-30 UNIQUE, topic-specific, hand-coded canvas animations (one per story beat). faceless-shorts / Lemo-Opuscar styles are only the FALLBACK.

## Toolkit
- Template + helpers: ../style/dark-explainer/scenes.html (sky, rail, wire, pill, tick, cross, arrow, caption, detailed trains). Copy it to <project>/scenes.html, keep the helpers, REPLACE the scene table `S` with this topic's scenes. Add new topic drawing functions (detailed, shaded, layered — the trains in scenes.html are the quality bar: gradients, highlights, small details, moving parts).
- Look: ../style/dark-explainer/STYLE.md (night-blue background, BLUE #4C8DFF + MINT #34D399 accents, white Montserrat 900 headlines, glowing pills; NO gold/cyan/red-yellow/cream unless a topic request says otherwise). Approved quality references: reference_race.gif, reference_scenes.png, reference_caption_news.gif.
- Renderer: `npm i puppeteer-core@23` in the project, then `node anim/render.mjs <project>/scenes.html <scene> auto <out.mp4> 24 1920 1080` (Shorts: `... 24 1080 1920`). ~16 fps on the cloud box (a 6-min video ≈ 10 min). Every scene must expose window.READY / window.DUR / window.render(t) and draw on <canvas id="c">; render(t) must be deterministic (no Math.random without a seed, no Date.now).

## Rules
1. One scene per story beat, 20-30 per video (long-form: each 8-25 s with something moving every 2-3 s; Short: each 2-4 s). NEVER reuse the same animation twice in a video, and don't reuse a previous video's scene unchanged — new topic = new drawings.
2. Each scene SHOWS the idea (mechanism, comparison, process, before/after, race, cutaway, map, counter, timeline), not just text on a background. Max 2 labels on screen at once; every word checked for spelling in screenshots.
3. Time scenes to the narration (data/lines.json from the cloned voice): scene N spans its lines; let the last motion settle 0.3 s before the cut.
4. QA before joining: `node` a stills pass (frame at 15/50/85 % of every scene) → contact sheet → look at it; fix overlaps, off-frame text, empty frames, typos. Long-form: bottom-right 420x420 stays empty (face bubble). Shorts: bottom 15 % and right edge clear (app buttons).
5. Join the scene mp4s in order (concat, re-encode), mux the cloned-voice audio, then the normal pipeline (face bubble for long-form, HQ encode, GitHub, upload).
6. FALLBACK (only if custom scenes fail twice or the run is past its time budget): build the missing beats with faceless-shorts styles (inside-out, paper-atlas, stick-story) or Lemo-Opuscar styles (caption-news grammar, blueprint, dataviz, iso-infographic) in the same blue/mint colours; note "VISUALS FALLBACK: <reason>" in the ledger and email.
