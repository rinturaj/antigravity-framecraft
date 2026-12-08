---
name: script-expander
description: >-
  Expand a plain story, narration script, or premise into a complete second-by-second
  scene, animation, character, expression, 3-layer environment, and camera choreography
  blueprint (`EXPANDED_SCRIPT.md` and `SCENE_DETAIL.json`). Use when the user asks to
  expand a script, break down scenes, add character animation/facial expression/camera
  details, generate shot-by-shot animation prompts, or when FrameCraft receives a script
  that lacks visual, character, environment, or camera directions.
---

# Script Expander

Turn any plain script, narration, or story premise into a complete, animator-ready scene & motion blueprint before any drawing, image generation, or rendering begins.

## When This Runs

- **Standalone**: User provides a script/story/idea and asks to expand scenes, add character animation details, facial expressions, environment layers, or camera movement.
- **With FrameCraft**: Whenever a film script lacks explicit second-by-second visual, character, expression, environment, or camera directions, run this expansion first into the project folder before generating assets or writing rendering code.

## Expansion Workflow

### 1. Gather Inputs (or Infer Sensible Defaults)
- **Script / Premise**: break narration into phrases timed at ~160 wpm (`2.67 words/sec`, `0.3–0.8 s` dramatic pauses before twists).
- **Reference Assets (if supplied)**: inspect any uploaded character sheet, **360° turnaround**, expression grid, or environment reference so every character silhouette, colour palette, and prop locks to it.
- **Format**: target duration, aspect ratio (`9:16` `1080×1920` default for Shorts, or `16:9` `1920×1080`), and FPS (`24` or `30`, with character cel timing stepped on twos `12 fps`).

### 2. Expand Every Shot & Every Second
Read [`references/animation-bible.md`](references/animation-bible.md) for expression parameters, 12-fps/24-fps stepping, secondary physics formulas, cutout rigging rules, and camera parallax math.

For **every shot and every 1-second slice (`t = 0..DUR`)**, explicitly invent and specify all six layers — never leave a field vague or static:

1. **Story Beat & Audio Sync**
   - `beat` (Hook / Setup / Escalation / Inciting / Twist / Payoff / Moral)
   - Spoken words (`narration`), key emphasis word, caption timing, `sfx` hit points, and `music_cue` (bed level, duck/drop, riser/sting).
2. **Character & 360° Angle**
   - `character_id`, `turnaround_angle` (`0° front`, `45° 3/4-front`, `90° profile`, `135° 3/4-back / OTS`, `180° back`, `270° opposite profile`) matched to camera setup.
   - **Articulated Pose & Motion**: spine/shoulder breathing cycle, head tilt/nod, two-segment arm/elbow/hand keyframes (`anticipation → action_peak → follow_through`), weight shift, and prop hinge/swing arcs (e.g. lantern pendulum, chest lid `0° → 85°`).
   - **Secondary Motion**: phase-lagged hair locks, scarf/cloak/coat hem sine-wave sway (`amp_px`, `freq_hz`, `phase_lag`).
3. **Facial Expression & Micro-Animation**
   - `emotion` state (`determined`, `focused`, `curious`, `worried`, `angry`, `realization`, `shocked`, `fear`, `sad`, `smirk`, `speaking`).
   - Exact keyframed face deltas: `brow_tilt_deg`, `brow_lift_px`, `lid_open` (with scheduled 3-frame `blink_times` every 2.5–4 s), `pupil_scale` (constriction/dilation on twist), `gaze_target` (`[x, y]` look shift), `mouth_shape` + `jaw_drop_px`, and micro-tremor/sweat/blush cues.
4. **3-Layer Environment & Living Lighting**
   - `bg_layer` (`0.25×` parallax): sky gradient, moon/sun, drifting clouds/mist vector, distant architecture/horizon.
   - `mid_layer` (`0.6×` parallax): walls, ruins, interiors, foliage, furniture, in-world props, cast shadows.
   - `fg_layer` (`1.45×` parallax): framing leaves/branches/archways (`wind_sway_deg`), depth blur, caption safety zone (keep lower 25% uncluttered for vertical Shorts).
   - `lighting_fx`: key/rim/fill colours, light flicker (`hz`, `amp`), dynamic face/prop relighting glow, and atmospheric particles (dust motes, embers, rain, mist, shadow wisps).
5. **Active Camera Choreography**
   - `shot_size` (`WS`, `MS`, `MCU`, `CU`, `ECU`) and `camera_angle` (`eye-level`, `low-angle`, `high-angle`, `top-down`, `OTS`, `Dutch`).
   - **Explicit camera curve** (`type`, `start_scale → end_scale`, `dx`/`dy` in `px`, `roll_deg`, `shake_px`, `easing`, `hold_s → burst_s → settle_s`): ensure clearly visible amplitude (`≥ 15–35%` zoom delta, `≥ 60–160 px` parallax travel, or `±2–5°` Dutch tilt). Never leave climax shots or short films frozen in place.
6. **Rigging & Layer Strategy (Code vs Reference Cutouts)**
   - Specify whether the scene uses **code-drawn articulated rigs** or **separated cutout layers** (`env_bg`, `env_mid`, alpha-masked `character` + articulated parts/expression overlays, hinged `props`, `env_fg`) — never a single flat still image with zoom.

### 3. Deliver Outputs
Write both files in the target project folder (or present them clearly if no project folder exists yet):
1. **`SCENE_DETAIL.json`** — structured array of shots and 1-second keyframes containing every parameter above so rendering scripts (`index.html` / `timeline.js`) and `mix.py` consume it directly.
2. **`EXPANDED_SCRIPT.md`** — clean, readable director's breakdown table + second-by-second animation notes + asset layer checklist.
3. **Visual Storyboard Hand-off**: pair the expanded shots with a tiled **`storyboard.jpg`** preview (generated from the real drawing/layer code or `image-generator` keyframes via `core/render/sheet.py`) so the user can visually confirm character look, expressions, framing, and angles before full video rendering starts.

### 4. Verification
Before finishing, verify that:
- Every second `0..DUR` has explicit character motion, facial animation, living background FX, and active camera math (no empty/static holds).
- Consecutive shots vary in framing (`WS`/`MS`/`CU`/`ECU`) and angle (`low`/`eye`/`OTS`/`high`).
- Every character action includes anticipation, primary move, secondary follow-through, and a matching SFX cue.
