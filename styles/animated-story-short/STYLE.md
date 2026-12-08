# Animated Story Short — Style Prompt

Default size: 1080x1920.

> Vertical 9:16 animated storytelling engineered for high-retention Shorts (60–100 s): 2D hand-inked outlines, flat cel fills with subtle paper/crayon grain, blue-violet shadow shapes, a new composition every 2–3 s, a camera that **holds, makes one fast move, and holds again**, ~160 wpm hook-first narration, and word-by-word yellow captions over a calm lower quarter.

## 1. Essence, and what it is not

The energy comes from **cutting and narration**, never from continuous camera drift:
- **Composition cadence**: 20–26 shots across ~85 s (a new composition every 2–3 s).
- **Active camera choreography (hold → visible burst → settle/drift)**: camera movement is clearly readable (`≥ 15–35%` zoom delta, `≥ 60–160 px` parallax truck/tilt travel, or `±2–5°` eased Dutch tilt/roll). Never settle for invisible `1–3%` micro-zooms or static climax frames: even an ECU reaction gets a creeping push-in, subtle damped tremor, or dramatic tilt.
- **2D hand-inked cel look**: thick uneven ink outlines, flat cel colour fills with light paper/crayon grain, saturated skin tones with cool blue-violet shadow shapes, exaggerated expressive silhouettes.
- **Living characters & living world (never a static-photo slideshow)**: even during a camera `hold`, frames must never freeze like a photograph with a slow zoom. Characters must visibly breathe, blink, shift gaze, animate brows/mouths, gesture with articulated arms/hands, and sway hair/cloth; backgrounds must drift clouds/mist, sway foreground foliage, flicker light sources, and move dust/embers across separate depth layers.
- **Caption-ready framing**: every shot keeps the **lower ~25% calm and uncluttered** so word-by-word captions at ~78% frame height always read cleanly.

Not photorealistic 3D, not slow documentary pans, not floating charts or maps (numbers live on in-world props or small serif cards), and never dead silence.

## 2. Materials & rendering

- **Canvas / SVG 2D cel pipeline**: draw background plate, midground props, character cel layer, shadow/rim layer, and subtle paper/crayon grain overlay.
- **Line & fill**: uneven hand-inked strokes (3–5 px at 1080×1920, slightly thinner in ECUs), flat cel colour fills, hard-edged shadow shapes (shifted toward cool blue-violet `#3A355C` at ~30–40% multiply/overlay), and a crisp warm rim highlight on hero shots.
- **Articulated character rig (no stick-or-box puppets)**: build every character with a **proper silhouette and anatomical proportions** — contoured head with jawline/chin/ears, distinct neck, sloped shoulders, tapered torso/waist, **two-segment articulated arms (upper arm + forearm + elbow bend + hand/fingers)**, and draped clothing folds/hem curves. Never draw a character as a bare circle on a rectangle with straight capsule arms. Support at least **three view turns**: `front`, `3/4`, and `profile` (for OTS and walking/tracking shots).
- **Parametric facial expression system**: every character rig must accept an expression state (`neutral`, `curious`, `worried`, `angry`, `shocked`, `determined`, `sad`, `smirk`, `speaking`) driving **independent brow tilt/height, upper/lower eyelid openness (including periodic blinks), pupil gaze target (`lookX`, `lookY`), mouth shape (closed, smile, frown, open gasp, 3-shape speech cycle), and head tilt**. Never leave a character with static wide-open circular eyes across the film.
- **360° character reference & consistency**: if the user provides a **360° character reference** (turnaround sheet or multi-angle images showing front `0°`, 3/4 `45°`, profile `90°`, 3/4-back `135°`, and back `180°`), preserve its exact proportions, hair/headgear, costume folds, colours, and signature props across every angle. Select the matching view angle for each shot (`0°`/`45°` for CU/MS, `90°` for tracking/confrontation, `135°`/`180°` for OTS/walk-away). If no 360° reference is supplied and illustrated consistency is needed, generate or sketch a 360° turnaround sheet first (via `image-generator` or code model sheet) before animating.
- **Reference-image & cutout rigging (when animating from user images or generated plates)**: **never render a single flattened illustration/panel with a pan/zoom (`Ken Burns`)**. Whenever a user supplies a reference image, storyboard sheet, or 360° turnaround:
  1. **Decompose into separate depth & prop layers**: extract or generate clean full-bleed `env_bg` (sky/moon/horizon), `env_mid` (architecture/ruins/trees), alpha-masked `character` cutouts (or chroma-keyed parts), separate hinged/moving `props` (e.g. lantern body vs handle, box base vs hinged lid, emerging shadow/creature), and `env_fg` (framing leaves/branches/arch).
  2. **Articulate character parts & expressions on reference cutouts**: split or rig independent motion zones (breathing torso, head pivot, swinging arm/lantern pivot, reaching hand, sine-wave warped hair/scarf/coat strips) and overlay or swap **animated expression states** (closing/opening blink eyelids, shifting pupils, furrowed/raised brows, opening/gasping jaw & mouth) matching the reference expression sheet.
  3. **Generate isolated layers when needed**: if a composite reference image fuses character and background tightly, use Antigravity's `image-generator` subagent (or a code-drawn articulated rig matching the reference's 360° proportions & palette) to produce clean isolated layers and expression heads — never fall back to zooming a static panel.
- **Characters & props**: strong single-read silhouette, two-colour costume, one signature prop per character. Reuse the exact same character rig/360° reference across every shot of that person.
- **In-world numbers**: render dates, prices, or counts on physical props (price tag, blackboard, ledger, medal) or a small, clean serif card — never floating infographics.
- **Lower-quarter discipline**: keep dark/noisy detail and character faces out of the bottom 25% of the frame (`y > 1440` at 1080×1920).

## 3. Colour logic

- **Limited 5-colour palette per film**:
  1. Warm parchment / muted background ground (`#E9E1D2` or dusk `#22253A`)
  2. Cool blue-violet shadow tone (`#3A355C`)
  3. One signature hero accent (e.g. rust `#C84B31` or cobalt `#2D5F9A`)
  4. Secondary supporting fill (e.g. ochre `#D9A441`)
  5. Deep warm ink (`#1A1817`, never pure `#000000`)
- **Time-of-day shifts**: signal time passing by shifting the background light/palette on the same location (day → dusk → night) rather than adding heavy screen-wide filters.

## 4. Type, narration & captions

- **Title (hook)**: 7–9 words, Title Case, ending with one emoji; phrased as a paradox or unanswered question resolved in the last 10 s.
- **Narration (~160 wpm, 200–260 words for ~85–95 s)**:
  - Word 1 starts at `0.0 s` (≤ 0.2 s).
  - **Sentence 1 = the hook**: open in medias res on an extreme action or paradox — never a summary or date/place opener.
  - Short, punchy sentences; use one-word sentences as emphasis (`"Too slow."`, `"Nothing."`, `"Day 11."`).
  - Pause 0.3–1.0 s only right before a twist word.
  - End on a one-sentence moral or inversion.
- **Word-by-word captions**:
  - Heavy rounded sans (e.g. Fredoka 700 or Noto Sans SC 900 for CJK), bright yellow (`#F2D600`) with a thick dark ink outline (`#141210`) and crisp drop shadow.
  - Centered horizontally at **~78% of frame height** (`y ≈ 1500` on `1080×1920`), showing **1–3 words at a time**, digits as digits.
  - Synchronized from `words.json` (`core/tts/asr_check.py`).

## 5. Motion quality

- **Active camera movement & amplitude**:
  - **Hold → burst → settle/creep** (never zero-motion climax or microscopic `2%` pans):
    - **Push-in / Crash push**: scale `1.0 → 1.22–1.42×` (`eio`/`eo`) with `fg` advancing `1.5×` faster and `bg` `0.25×` slower.
    - **Parallax truck / Orbit arc**: horizontal camera travel (`dx = ±60..160 px`) where foreground sweeps at `1.6×` and background trails at `0.2×`, creating clear 2.5D spatial parallax around the character.
    - **Crane / Tilt**: vertical camera travel (`dy = ±80..220 px`) linking prop/ground to face or revealing sky/scale.
    - **Pull-out reveal**: start tight (`1.35×`) and pull out (`1.0×`) to reveal the wider setting.
    - **Dutch tilt & impact shake**: eased roll (`±2–5°`) and damped tremor (`4–10 px` decay over `0.25 s`) on shock, revelation, or prop-snap beats.
  - On short films (`< 15 s`) or climax sequences, **70–85% of shots** must feature active camera movement (with crisp 0.3–0.6 s anticipation holds before bursts), while longer 85 s Shorts balance ~50% high-amplitude `hold → burst → hold` moves with ~50% tight `hold` cuts (keeping ~15–26% fast-burst frame density).
- **No 0 s crash zooms**: always hold briefly (e.g. 0.3–0.8 s) before triggering a fast push-in or pull-out, then settle or gently creep into the cut.
- **Three simultaneous animation layers in every shot** (never rely on camera zoom alone):
  1. **Character motion** (on twos 12 fps or live eased rig): breathing chest/shoulder rise (`±2–4 px`), head nod/tilt (`±1.5–4°`), arm/hand gesture or prop hinge (`5–18°` eased arc), hair/scarf/coat wave (`2–5 px` travelling sine), eye blinks (3-frame close/open every 2.5–4 s), pupil gaze shifts, and beat-keyed expression transitions (`determined` → `curious` → `shocked`).
  2. **Living background & props** (on ones 24 fps): slow cloud/mist drift, swaying foreground ferns/branches (`±2–4°` wind oscillation), flickering candle/lantern/box light intensity & radial face glow (`screen`/`lighter` blend, ±10–18% organic flicker), hinged prop openings, emerging smoke/shadow tendrils, and floating dust/ember particles across depth.
  3. **3-layer parallax camera** (`hold → burst → hold`): separate every scene into `[background, midground, character/props, foreground]` depth layers (`0.25×`, `0.6×`, `1.0×`, `1.45×` motion) so every push-in, pull-out, truck, or tilt creates genuine 2.5D depth. Camera punctuation adds energy; it never replaces character and environment animation.
- **Camera bursts**: interpolate smoothly at full frame rate (24 or 30 fps) using `core/lib.js` easings (`eio`, `eo`, `back`).
- **Transitions**: hard cuts landed on the first word of a caption phrase. Whip-pan only when both shots move in the same direction; fade to black only for literal darkness (no dip-to-black between beats).

## 6. Camera grammar & beat sheet

See [`shot-vocabulary.md`](shot-vocabulary.md) for all **17 shot templates** and beat-sheet mapping.

| Beat | Time (s) | Shot sizes | Camera |
|---|---|---|---|
| Hook | 0–4 | ONE held CU/ECU of the action (no establishing shot, no title card) | `hold`, or `hold → fast push-in → hold` |
| Who / where | 4–14 | WS once, then MS | `hold`; small serif place/date card if needed |
| Backstory / plan | 14–28 | MS, number-as-prop CU | `hold`; at most one tilt linking two subjects |
| Inciting incident | 28–38 | MCU push-in, prop ECU | `hold → push-in → hold` on the decision |
| Escalation | 38–58 | Densest: new beat every ~2 s, time-passing montage | mostly `hold`, short fast moves, `track` for travel |
| Twist | 58–68 | Hold one shot longer, then reaction ECU | `hold`; handheld shake ONLY for physical threat |
| Payoff | 68–78 | Low backlit hero WS, pull-out | `hold → short pull-out/push-in → hold` |
| Moral / final line | 78–85 | Object ECU, vast-hall WS, or pull-out to scale | slow, held, fewest cuts |

Target shot-size mix: **MS ~38%**, **WS ~25%**, **CU ~23%**, **ECU ~7%**, **MCU ~5%**.
Target camera-angle mix: **Eye level ~77%**, **Low angle ~14%** (horizon dropped low, character towering), **High angle ~6%**, **Top-down ~3%**, plus **Over-the-Shoulder (OTS)** for confrontations/dialogue. **Never shoot an entire film from one flat front-on eye-level angle**: every film must include true CUs (head/shoulders filling frame), at least one ECU (eyes or prop), at least two non-eye-level angles (low/high/top-down), and real `hold → burst → hold` camera movement with multi-layer parallax.

## 7. Sound palette

- **Never silent**: keep a continuous music bed under the narration (`~ -16 LUFS` bed level relative to voice).
- **Dynamic drops, not dead air**: duck or drop the music bed sharply before a twist word or one-word emphasis, never cut to dead silence.
- **Swelling stings**: place a riser/sting at the setup → conflict hinge, 3–5 s before the payoff, and on the final line.
- **Tight foley**: crisp paper/ink/prop clicks (`core/audio/sfx.py`) aligned to visual snaps and hard cuts, kept off word onsets so they never mask speech.

## 8. Native moves

- **Hold-burst-hold push-in**: 1 s static frame → 0.4–0.6 s fast `eio` scale/zoom into eyes or prop → 1 s held reaction.
- **Number-as-prop snap**: physical tag, ledger, or blackboard pops into CU on the exact spoken digit.
- **Time-passes light shift**: 2–3 rapid 2 s vignettes of the same location shifting from daylight to dusk to night.

## 9. Pitfalls

- **Camera drift**: continuous slow pan/zoom across every shot destroys the punchy rhythm. Enforce `hold` or `hold → burst → hold`.
- **0 s zoom**: zooming on frame 0 blurs the opening hook; always hold first.
- **Cluttered lower quarter**: faces or busy props behind `y > 1440` collide with the yellow word-by-word captions.
- **Over-long word counts**: if the script exceeds ~260 words at 160 wpm, cut words rather than stretching shots past 95 s.
- **Flat geometric puppets**: circle heads on rectangle torsos with static wide-open `O O` eyes and straight stick arms ruin emotional storytelling. Always use an articulated rig with curved anatomy, clothing folds, and beat-keyed facial expressions.
- **Static-photo Ken Burns slideshow**: placing a cropped storyboard panel or flattened illustration on screen with only `ctx.scale()` / `ctx.translate()` pan-zoom is an automatic fail. Consecutive `0.2 s` frames inside every shot must show visible character movement (limbs, head, blinks, mouth, cloth, props) and background life (mist, foliage sway, flicker, particles).
- **Single-angle monotony**: keeping every shot at the same centered eye-level medium framing makes the film feel like a slideshow. Enforce real CUs, ECUs, low/high/OTS angles, and 3-layer parallax moves.

## 10. Engine

- **Autonomous AI script-to-shot expansion (`SCENE_DETAIL.json`)**: **even when the user's script or prompt gives ONLY plain text/narration with zero visual, expression, or camera instructions, the skill itself MUST autonomously invent and expand every missing cinematic detail for every second (`t = 0, 1, 2, ... DUR`) before writing rendering code.** Never output a bare text-to-slides video because the script omitted directions. For every second/shot, `SCENE_DETAIL.json` must specify:
  - **Character**: ID, 360° view angle (`0°`/`45°`/`90°`/`135°`/`180°`), body posture & articulated arm/hand poses, garment motion, prop state, and exact facial expression (`browAngle`, `lidOpen`, `blink`, `gaze`, `mouthShape`, `headTilt`).
  - **Environment**: rich 3-layer detail — `background` (sky, horizon, distant silhouettes, time-of-day light), `midground` (architecture, rooms, foliage, furniture, in-world number props), and `foreground` (framing silhouettes, dust/rain/ember particles, light shafts) — plus cast-shadow direction.
  - **Camera**: shot size (`WS`/`MS`/`MCU`/`CU`/`ECU`), camera angle (`eye`/`low`/`high`/`top-down`/`OTS`), and **explicit camera movement** (`push-in`, `pull-out`, `truck`, `tilt`, `arc/orbit`, `dutch-tilt`, `impact-shake`, with exact pixel/scale amplitude and `hold → burst → hold` timing).
- **2D Canvas / SVG + CSS/WebGL grain** rendered frame-by-frame via `core/render/video.mjs --size 1080x1920` (24 or 30 fps).
- **Timing**: compute each shot's start time `t` from spoken word counts: `t(row) = words_before ÷ 2.67 + pauses`, then refine to exact `words.json` timestamps from `core/tts/asr_check.py`.
- **Audio**: `gemini-api tts` (`gemini-3.8-flash-tts`, default) or `core/tts/tts.py` / `tts_zh.py` + `core/audio/sfx.py` + `core/audio/sampler.py` / `pluck.py` + `core/render/mux.sh`.

## 11. Variation space

- Story, protagonist, historical/fictional setting, 5-colour palette, costume silhouette, signature prop, music genre, and narrator voice are completely free per film.
