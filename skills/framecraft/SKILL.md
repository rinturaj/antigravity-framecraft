---
name: framecraft
description: >-
  Direct and produce short films made entirely in code across 100 visual styles
  (e.g. Impasto Oil Painting, Watercolor Brush, Ukiyo-e, Satellite Briefing,
  Exploded Teardown). Use when the user asks for a video, film, short, promo,
  explainer, or animation in a named style, including data explainers or
  archive-cut documentaries; when they want a film on their topic without a
  chosen style; when they want to customize or create a style or use a saved
  style; or when they ask which film styles exist. Not for plain editing,
  trimming, or converting existing video files.
---

# FrameCraft

Direct, draw, score, and mix short films entirely in code using Antigravity.

## Setup

1. **Locate the library.** Run `sh "<skill base directory>/scripts/setup.sh"`. It checks system tools (`node` 20+, `ffmpeg` 7+, `python` 3.11+ or `uv`), reports installed package tiers, and prints `LIB=<path>` on its last line.
2. **Install core dependencies early.** Run `sh "<skill base directory>/scripts/setup.sh" deps` in the background if `core` is not yet installed. Add `deps voice` or `deps music` later only when the film needs them (`$LIB/TECHNIQUE.md` §1). Report any missing system software in your single round of questions; do not install system software yourself.
3. **Follow the studio guides.** Read `$LIB/AGENTS.md` and follow **Start** (check `~/framecraft-styles/` first; if the user started with no request, ask language and entry path via `ask_question`), **Finding the style** (if no style is chosen yet, list the styles in chat and use `ask_question` so the user can pick a recommended style, browse by category, or type any style in Other), **Brief** (including language, video aspect ratio, and voice/narration choice via `ask_question` if not already specified), **Treatment**, **Look**, **Storyboard** (default: show tiled `storyboard.jpg` image and wait for user approval before full video render), **Produce**, and **Deliver**.

## Skill-Mode Conventions

| Item | Rule |
|---|---|
| Project folder | `<name>/` in the user's current working directory (lowercase letters, digits, hyphens; avoid `#` and `?`). Where guides say `films/<name>/`, use this folder. |
| Running tools | Run from `$LIB` with the project's absolute path: `cd "$LIB" && node core/render/still.mjs "<project>" 1.5 3` (add `--size WxH` when not `1920x1080`). |
| Library URLs in pages | Use absolute URLs: `/core/lib.js`, `/node_modules/three/...` (the project is served at `/@film/`). |
| Library paths in scripts & `build.sh` | Set `LIB=<path>` at the top of `build.sh` and reference `$LIB/...` instead of `../..`. |
| Style references (`DEMO.md`) | Read `styles/<slug>/DEMO.md` only after writing `TREATMENT.md` (exception: Edit & Documentary styles gather/log real material first). |
| Image generation (`✦` styles) | Use Antigravity's built-in `image-generator` subagent (`invoke_subagent` with `TypeName: "image-generator"`), or user-provided images/tools. Never draw stand-in characters in code. |
| Narration / Voice | Always default to **Gemini Voice** (`gemini-api tts` with `gemini-3.8-flash-tts`, `-v <voice>`, `--out <id>.wav` — 24 kHz WAV) and offer it as `(Recommended)` in the brief's `ask_question` options (alongside offline Kokoro `core/tts/tts.py`, user recording, or no narration). |
| Character & BG Animation | Never produce static-photo Ken Burns slideshows. Always animate characters (breathing, blinks, gaze, mouth/brow expression transitions, limb/prop motion, cloth/hair sway) and backgrounds (3-layer parallax, swaying foliage, drifting mist/particles, flickering light) — even when animating from reference or generated images. |
| Camera & Script Expansion | Always move the camera with visible 2.5D parallax (`push-in 1.22–1.4×`, `truck ±60–160 px`, `tilt`, `pull-out`, `Dutch tilt`, `impact shake`). If the user's script omits character, expression, environment, or camera directions, invoke/follow the **`script-expander`** skill (`$LIB/skills/script-expander/SKILL.md` & `references/animation-bible.md`) to expand every second into `EXPANDED_SCRIPT.md` and `SCENE_DETAIL.json` before coding. |
| Storyboard Gate | By default, before rendering the full video, generate key shot frames into a tiled `storyboard.jpg` (`core/render/sheet.py` or visual storyboard sheet), show the image to the user, and wait for confirmation (`ask_question`: `Proceed with video production (Recommended)` / `Revise storyboard`) unless the user explicitly asked to skip the storyboard. |

Deliver what `$LIB/DIRECTOR.md` §11 lists inside the project folder and report the output path to the user.
