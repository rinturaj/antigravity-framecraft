# Animation Bible & Motion Reference

Use this reference when expanding a script into `SCENE_DETAIL.json` and `EXPANDED_SCRIPT.md` so every shot animates with weight, life, and depth instead of looking like a static slideshow.

---

## 1. Frame Stepping & Timing Rhythm

| Layer | Frame Rate | Why |
|---|---|---|
| **Character poses, gestures, cel lines** | **12 fps** (on twos) or **8 fps** (on threes) | Gives crisp, hand-crafted animated cadence instead of floaty spline drift. |
| **Camera (push, truck, tilt, shake)** | **24 fps** (or **30 fps** native) | Smooth camera motion on ones prevents stepped judder across layers. |
| **Particles, light flicker, cloth/wind** | **24 fps** (or **30 fps**) | Keeps dust motes, lantern glow, and foreground leaves organic. |

Formula for stepping character time inside a 24 fps render loop:
```js
const stepT = Math.floor(t * 12) / 12; // 12 fps cel time
```

---

## 2. Core Animation Principles in Code

1. **Breathing & Idle Life (never dead still)**:
   - Even when standing still in a `hold`, drive a slow chest/shoulder rise (`Math.sin(t * 2.1) * 3` px), slight counter-phase head bob (`-0.8` px, delayed by `0.3 rad`), and subtle weight sway.
2. **Anticipation → Action → Follow-Through**:
   - Before lifting a prop, opening a box, or turning a head, dip `5–10%` in the opposite direction over `0.12–0.18 s`, execute the fast eased action (`eo` / `back`), then let hair/scarf/coat overshoot and settle `0.15–0.25 s` later.
3. **Secondary Physics (Cloth, Hair, Lanterns)**:
   - **Travelling wave** on hair locks, scarf tails, and coat hems:
     ```js
     const sway = Math.sin(t * freq * Math.PI * 2 - segmentIndex * 0.65) * ampPx;
     ```
   - **Pendulum** on carried props (lanterns, chains, earrings):
     ```js
     const swingRad = Math.sin(t * 2.8) * 0.08 + accelResponse;
     ```
4. **Natural Blinks & Gaze**:
   - Trigger a **3-frame blink** (`0.125 s` total: `1.0 → 0.15 → 0.0 → 0.4 → 1.0`) every `2.5–4.0 s`, and **always blink right before or after a gaze shift or head turn** (human micro-behavior).
   - Never lock pupils dead center: shift `gazeX, gazeY` toward the lantern, the box, an offscreen sound, or directly into the lens on climax.
5. **Squash & Stretch**:
   - On sudden pops, lid snaps, or gasps, apply brief volume-preserving squash/stretch (`scaleX = 1 + k, scaleY = 1 / (1 + k)`, `k = 0.04..0.08`) decaying in `0.16 s`.

---

## 3. Facial Expression Preset Matrix

Map every beat to explicit numeric facial parameters (adaptable to both code-drawn rigs and cutout overlay rigs):

| Emotion | `brow_tilt_deg` | `brow_lift_px` | `lid_open` | `pupil_scale` | `mouth_shape` | `jaw_drop_px` | Extra Cue |
|---|---|---|---|---|---|---|---|
| `neutral` | `0°` | `0` | `0.95` | `1.00` | `closed_soft` | `0` | regular 3.2 s blink |
| `curious` | `+8°` (inner up) | `+4` | `1.05` | `1.05` | `parted_slight` | `2` | slight head tilt `+4°` |
| `determined` | `-12°` (inner down) | `-3` | `0.82` | `0.95` | `firm_set` | `0` | chin slightly up |
| `focused` | `-9°` | `-2` | `0.78` | `0.92` | `tight_closed` | `0` | gaze locked down on prop |
| `worried` | `+14°` (inner up) | `+5` | `1.02` | `1.05` | `downturned` | `1` | subtle brow furrow |
| `angry` | `-18°` | `-5` | `0.72` | `0.85` | `snarl_grit` | `3` | tense jaw clench |
| `realization` | `+12°` | `+6` | `1.18` | `0.88` | `open_o` | `6` | sharp blink → widen |
| `shocked` | `+16°` | `+8` | `1.28` | `0.76` (pinpoint) | `open_gasp` | `11` | `±1.5 px` jitter, sweat |
| `fear` | `+18°` | `+7` | `1.25` | `0.72` | `tremble_gasp` | `9` | lower-lid tension, sweat slide |
| `smirk` | `-4°` / `+6°` asym | `+2` | `0.85` | `1.00` | `asym_smile` | `0` | one brow cocked |

---

## 4. Cutout & Reference-Image Animation Rules

When animating from user-supplied illustrations, storyboard panels, or 360° turnarounds (never draw a flat panel with Ken Burns zoom):

1. **Mandatory Layer Separation**:
   - `env_bg`: sky, moon/sun, clouds, distant horizon (`0.25×` camera parallax)
   - `env_mid`: ruins, walls, room architecture (`0.6×` parallax)
   - `char_body` / `char_arms` / `char_head`: isolated alpha PNGs (`1.0×` parallax)
   - `props`: separated moving props (`lantern`, `box_base`, `box_lid`, emerging shadow/creature)
   - `env_fg`: framing leaves/branches/arch silhouettes (`1.45×` parallax)
2. **Animating Cutouts Without Looking Rigid**:
   - **Strip-mesh warping** (slice coat hem, hair, or foliage into 8–12 horizontal/vertical canvas strips and offset each by `Math.sin(t * f + i * 0.4) * amp * (i / N)` for fluid cloth/hair/wind sway).
   - **Pivot rotation**: anchor swinging lanterns at the hand grip, box lids at the rear hinge, and heads at the neck base.
   - **Overlay facial life**: animate blinking eyelids, pupil dart/constriction, trembling sweat drops, and dynamic warm radial relighting (`globalCompositeOperation = 'screen'` / `'lighter'`) synchronized to lantern/box flicker.
   - **360° angle matching**: swap between turnaround views (`0°` ↔ `45°` ↔ `90°` ↔ `135°` ↔ `180°`) across cuts matched to shot angle (`CU` → `0°/45°`, `track` → `90°`, `OTS` → `135°`).

---

## 5. Camera Choreography & 2.5D Parallax Math

Every shot defines a camera track `[scale, camX, camY, rollDeg, shakePx]`:

| Move Type | Typical Amplitude | Layer Parallax Formula | Best Beat |
|---|---|---|---|
| **Hold → Fast Push-In** | `1.00 → 1.32×` (`0.3–0.5s` hold, `0.5s` `eio` burst) | `offset_layer = camOffset * layerDepth` (`bg 0.25`, `mid 0.6`, `char 1.0`, `fg 1.5`) | Hook, Decision, Shock |
| **Parallax Truck / Arc** | `dx = ±70..160 px` (`eio`) | Foreground sweeps rapidly past character while background trails | Establishing WS, OTS, Action |
| **Crane / Vertical Tilt** | `dy = ±90..220 px` (`eio`) | Vertical travel links prop/ground to face or reveals sky | Reveal, Monument, Climax |
| **Pull-Out Scale Reveal** | `1.35 → 1.00×` (`eo`) | Starts tight on face/prop, pulls back as `fg` opens outward | Payoff, Ending |
| **Impact Shake + Dutch Tilt** | `shake 6–10 px` decay over `0.25 s`, `roll ±2–5°`, `creep 1.0→1.24×` | `shake * Math.exp(-dt * 12) * Math.sin(dt * 55)` | Twist, Monster reveal, Slam |

---

## 6. `SCENE_DETAIL.json` Schema

```json
{
  "title": "7-9 Word Paradox Hook Title",
  "aspect": "1080x1920",
  "fps": 24,
  "dur": 5.0,
  "palette": {
    "ground": "#22253A",
    "shadow": "#3A355C",
    "accent": "#C84B31",
    "secondary": "#D9A441",
    "ink": "#1A1817",
    "glow": "#F6B94D"
  },
  "shots": [
    {
      "id": 1,
      "t0": 0.0,
      "t1": 1.5,
      "beat": "Hook",
      "narration": "He opened the brass box at midnight.",
      "shot_size": "MS",
      "camera_angle": "low-angle",
      "camera_move": {
        "type": "hold_then_push_in",
        "hold_s": 0.4,
        "burst_s": 0.7,
        "start_scale": 1.0,
        "end_scale": 1.28,
        "dx": -30,
        "dy": -40,
        "roll_deg": -1.5,
        "shake_px": 0,
        "easing": "eio"
      },
      "character": {
        "id": "explorer",
        "turnaround_angle": "45deg_3_4_front",
        "pose": "holding glowing brass lantern forward in right hand, clutching closed brass box in left hand",
        "limb_motion": "lantern pendulum +/-5deg; chest breathing +3px; left fingers tighten on box",
        "secondary_motion": "hair locks and maroon scarf sway left-to-right (amp 4px, freq 1.8Hz)",
        "expression": {
          "emotion": "determined -> focused",
          "brow_tilt_deg": -12,
          "lid_open": 0.85,
          "blink_times": [0.9],
          "pupil_scale": 0.95,
          "gaze_target": "up_right -> down_to_box",
          "mouth_shape": "firm_set",
          "jaw_drop_px": 0
        }
      },
      "environment": {
        "bg_layer": "0.25x parallax: deep indigo night sky, bright full moon behind stone archway, drifting mist clouds",
        "mid_layer": "0.6x parallax: moss-covered stone ruins, arched pillars catching cool moonlight rim",
        "fg_layer": "1.45x parallax: dark framing fern fronds swaying gently (+/-3deg wind), bottom 25% dark vignette calm for captions",
        "lighting_fx": "warm amber lantern flicker (8Hz +/-12% intensity) casting upward orange key on jaw/coat; cool blue moon rim",
        "particles": "18 golden dust motes drifting upward through lantern light cone"
      },
      "audio": {
        "sfx": ["0.0s night wind/cricket bed", "0.4s lantern chain creak", "1.1s cloth rustle"],
        "music_cue": "low pulsing drone + pizzicato tension ostinato (-16 LUFS)"
      }
    }
  ]
}
```
