# Dark Explainer style (Sharath, 5 Dec 2026) — used for the Vande Bharat videos
Target look: bold, dark, flat-vector explainer (like popular Indian "how does X actually work" Shorts). Build ORIGINAL scenes in this look — never copy another creator's frames, wording or layouts. Reference frame: frame.png (rendered from frame.html — reuse its CSS).

LOOK
- Background: near-black navy #0d1117 with a soft radial lift (#1c2230 centre), fine film grain/dot texture (~18% opacity) and a few drifting dust specks. Never cream/white backgrounds.
- Headline: top third, centred, Montserrat Black (900) UPPERCASE, white #f2f2f2, huge (100-130 px on 1080 wide), slight drop shadow. 2-4 words.
- Sub-headline right under it: Montserrat Black, red #ff3b3b with red glow (text-shadow 0 0 22px). 2-5 words.
- Labels: rounded "pill" tags, 5 px outline, Montserrat ExtraBold 40-48 px, dark translucent fill. Grey #cfd3dc for neutral facts, red #ff4646 (+glow) for the problem/key number, yellow #ffd23f (+glow) for the analogy/punchline.
- Arrows: thick yellow #ffd23f bars with a triangle head; they slide/grow in to show force/direction.
- Illustrations: clean flat 2D vectors, no outlines, simple shapes, bright solid colours (white/blue Vande Bharat train sets, red locomotive + blue coaches for a normal train, yellow motor blocks on bogies), side view on a grey rail with dashed sleepers. One clear subject per scene, middle of the frame.
- Text sizes stay readable on a phone; nothing in the bottom 15% of Shorts (UI) except captions; keep the right edge clear of the like/comment buttons.

MOTION (every 2-4 s something changes)
- Headline/sub punch in (scale 1.15→1, 0.25 s), pills pop in one by one (scale + fade), arrows grow from tail to head, trains slide in/out horizontally with wheels rotating, dust drifts slowly, a soft camera push-in on reveals.
- Comparison beats: left/right or before/after (normal train vs Vande Bharat), with the same layout so the change is obvious.
- Cuts on the beat of the narration; no slow fades except the very end.

CAPTIONS: word-synced, bold white with the spoken word highlighted yellow, lower-middle, never covering the illustration.
LONG-FORM (16:9): same look laid out for 1920x1080 — headline top-left/centre, illustration across the middle, pills around it.

LONG-FORM 16:9 + PRESENTER BUBBLE (Sharath, 5 Dec 2026)
- 16:9 reference: frame169.html / frame169.png; with Sharath's bubble: monday_preview.png.
- Every long-form gets Sharath's round face bubble bottom-right (face/add_face.sh + face/face_loop.mp4: 340 px circle, white ring, 48 px margin).
- So keep the BOTTOM-RIGHT 420x420 px of every 16:9 scene EMPTY (no train, labels or captions there): end trains/illustrations before x≈1450 when they sit low, and keep captions centred/left of x≈1400.
