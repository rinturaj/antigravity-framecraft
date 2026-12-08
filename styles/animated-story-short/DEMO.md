# Animated Story Short — Architecture & Build Notes

> One example among many. Never reuse a demo's story, arc, props, or timings — direct each film from the user's topic.

## Composition & Timing Pipeline

1. **Narration first (~160 wpm)**:
   - Write 200–260 words with a hook in sentence 1 (in medias res or paradox), short sentences, and one-word emphasis beats (or take the user's provided script).
   - Generate voice via `gemini-api tts` (default) or `core/tts/tts.py`, then run `core/tts/asr_check.py` to produce `words.json` with exact word-level timestamps.
2. **360° Character Reference & Second-by-Second AI Detailing (`SCENE_DETAIL.json`)**:
   - Ingest any user-supplied **360° character reference** (front `0°`, 3/4 `45°`, profile `90°`, 3/4-back `135°`, back `180°`) or build a multi-angle model sheet first.
   - Expand the script into a **second-by-second detail spec** (`t = 0..DUR`) covering character pose, 360° view angle, facial expression (`browAngle`, `lidOpen`, `gaze`, `mouthShape`, `headTilt`), 3-layer environment (`background`, `midground`, `foreground`), lighting/shadows, and camera framing/angle/move.
3. **Shot table & Storyboard Preview (`storyboard.jpg`)**:
   - Map each narration phrase to one of the 17 templates in `shot-vocabulary.md` and its corresponding `SCENE_DETAIL.json` second entries.
   - Assign camera behavior per shot with visible 2.5D parallax (`push-in`, `truck`, `tilt`, `pull-out`, `Dutch tilt`, `impact shake`).
   - Land hard cuts on the first word timestamp of each phrase.
   - **Before rendering the full video**: render key frames for each shot (`core/render/still.mjs`), tile them into `storyboard.jpg` (`core/render/sheet.py`) with shot labels/captions, show the storyboard image to the user, and wait for approval to proceed (unless skipped).
4. **Code-rendered 1080×1920 frames (never flat still-photo zooms)**:
   - Build a deterministic `window.render(t)` page in `index.html` using layered Canvas 2D / SVG compositing:
     - **Separated depth layers**: `env_bg` (sky/moon/drifting mist at `0.25×` parallax), `env_mid` (ruins/architecture at `0.6×`), `character` + `props` (`1.0×`), and `env_fg` (swaying leaves/silhouettes at `1.45×`).
     - **Living character animation (12 fps / eased)**: never draw a flattened character+background plate. Animate either a full articulated code rig or cutout/hybrid character parts (breathing chest, head tilt, swinging lantern/reaching hand pivots, sine-wave coat/scarf/hair motion, 3-frame eye blinks, shifting pupils, and jaw/brow expression transitions).
     - **Living props & dynamic lighting**: hinge box lids open smoothly, animate emerging shadow/smoke inside props, pulse radial lantern/box glow (`lighter`/`screen`), and drift dust/ember particles.
     - **Camera transform**: `hold` / `eio` burst / `hold` applied cleanly at 24 fps across the separated layers.
     - **Word-by-word yellow captions** (`#F2D600` with `#141210` outline) at `y = 1500` (~78% height), driven directly by `words.json`.
5. **Audio mix**:
   - Continuous music bed (`~ -16 LUFS` relative to voice) with sharp level drops on twist/emphasis words and swells at beat hinges, plus foley (`core/audio/sfx.py`) aligned to cuts.
   - Render with `node core/render/video.mjs <project> --size 1080x1920 --fps 24` and master with `sh core/render/mux.sh`.
