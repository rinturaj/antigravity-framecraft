<div align="center">

# 🎬 Antigravity FrameCraft

**100 code-rendered film styles for Antigravity.**  
Pick a style, bring your story, and your agent directs, storyboards, animates, scores, and mixes the film entirely in code.

[![Built for Antigravity](https://img.shields.io/badge/Built%20for-Antigravity-4F46E5?style=for-the-badge)](https://github.com/rinturaj/antigravity-framecraft)
[![Styles](https://img.shields.io/badge/Styles-100-0EA5E9?style=for-the-badge)](styles/README.md)
[![Node](https://img.shields.io/badge/Node-%3E%3D20-339933?style=for-the-badge&logo=node.js&logoColor=white)](package.json)
[![Python](https://img.shields.io/badge/Python-%3E%3D3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](requirements.txt)
[![License](https://img.shields.io/badge/License-MIT%20%2F%20CC%20BY--NC%204.0-F59E0B?style=for-the-badge)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/rinturaj/antigravity-framecraft?style=for-the-badge)](https://github.com/rinturaj/antigravity-framecraft/stargazers)

[**Demo**](#demo) · [**How It Works**](#how-it-works) · [**Included Skills**](#included-skills) · [**Install**](#install--use-in-antigravity) · [**Style Index**](styles/README.md) · [**Credits & License**](#credits--license)

</div>

## How It Works

1. **Pick a style.** Browse the 100 styles across 15 visual categories in [`styles/README.md`](styles/README.md), or describe your topic and let the agent suggest matching styles.
2. **Brief once.** Answer one round of questions (topic details, narration/music/assets, language, and whether you want to review a storyboard first).
3. **Full code production.** The agent follows three studio guides:
   - [`DIRECTOR.md`](DIRECTOR.md) — story structure, sound design, rhythm, camera grammar, self-checks, and delivery
   - [`TECHNIQUE.md`](TECHNIQUE.md) — frame-by-frame rendering, TTS narration, procedural/sampled music, and mastering
   - `styles/<slug>/STYLE.md` — visual invariants, palette, typography, motion, and native moves

Every film is rendered frame by frame via headless Chromium (Canvas 2D / WebGL / Three.js), scored with procedural/sampled audio, narrated via offline or online TTS, and mastered with `ffmpeg` loudnorm.

## Demo

**Animated Story Short (9:16, 1080×1920, Gemini Voice + 3-layer parallax)** — *"He opened the brass box at midnight. Inside... it wasn't gold. It moved."*

<div align="center">
  <a href="docs/demo/brass-box-midnight-ref.mp4">
    <img src="docs/demo/brass-box-midnight-preview.gif" width="320" alt="FrameCraft Animated Story Short Demo — The Brass Box at Midnight">
  </a>
  <br>
  <a href="https://github.com/rinturaj/antigravity-framecraft/raw/master/docs/demo/brass-box-midnight-ref.mp4">▶ Watch / Download full 1080×1920 MP4 (with Gemini Voice & SFX)</a>
</div>

## Included Skills

- **`framecraft`** (`skills/framecraft/SKILL.md`): Direct, draw, score, and mix code-rendered films across 100 visual styles.
- **`script-expander`** (`skills/script-expander/SKILL.md`): Expands plain narration scripts or story premises into second-by-second `EXPANDED_SCRIPT.md` and `SCENE_DETAIL.json` blueprints with 360° character poses, facial expression keyframes, 3-layer parallax environments, secondary physics, cutout rigging specs, and active camera choreography.

## Install & Use in Antigravity

### Option 1: Install globally (use from any project)

```sh
git clone https://github.com/rinturaj/antigravity-framecraft.git ~/.framecraft
sh ~/.framecraft/tools/setup.sh deps
mkdir -p ~/.gemini/config/skills
cp -R ~/.framecraft/skills/framecraft ~/.framecraft/skills/script-expander ~/.gemini/config/skills/
```

Because it is cloned to `~/.framecraft`, the skill finds it automatically from any workspace. (If you clone to a different path, set `export FRAMECRAFT_HOME=/path/to/repo`.)

### Option 2: Install as an Antigravity Plugin

This repository includes a root `plugin.json` and `skills/framecraft/`. Clone it directly into `~/.gemini/config/plugins/framecraft` (and install dependencies):

```sh
git clone https://github.com/rinturaj/antigravity-framecraft.git ~/.gemini/config/plugins/framecraft
sh ~/.gemini/config/plugins/framecraft/tools/setup.sh deps
```

### Option 3: Open directly as a workspace

```sh
git clone https://github.com/rinturaj/antigravity-framecraft.git
cd antigravity-framecraft
sh tools/setup.sh deps
```

Open the folder in Antigravity — `.agents/skills/framecraft/SKILL.md` and `AGENTS.md` are discovered automatically. Generated films go into `films/<name>/`.

Ask your agent:
> Make a 45-second film in the **Watercolor Brush** style about the coffee farm my family runs. Warm female narrator.

Or customize/create a style (saved to `~/framecraft-styles/`):
> Change the **Ukiyo-e** style into my own version.
> Start from a blank page: a chalk-on-blackboard style, warm and slow.

## Prerequisites

- **Node.js 20+**
- **ffmpeg 7+**
- **Python 3.11+** (or `uv`)

Run `sh tools/setup.sh` to check system tools and `sh tools/setup.sh deps` to install Node and Python dependencies into this library folder.

## Credits & License

This repository includes and adapts material from [**Lemo-Opuscar by Lemomo (LemoLab)**](https://github.com/lemomo-ai/lemo-opuscar): `DIRECTOR.md`, `TECHNIQUE.md`, `MY-STYLES.md`, `AGENTS.md`, `styles/*/STYLE.md` and `styles/*/DEMO.md`, and the toolkit and assets in `core/` and `tools/`.

- **Docs ([CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/))**: All Markdown documentation (`AGENTS.md`, `DIRECTOR.md`, `TECHNIQUE.md`, `MY-STYLES.md`, `core/README.md`, `styles/README.md`, and each style's `STYLE.md` and `DEMO.md`) is licensed under the **Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)** licence ([LICENSES/CC-BY-NC-4.0.txt](LICENSES/CC-BY-NC-4.0.txt)).
  - **Commercial restriction**: The docs **cannot be used commercially** (for example, in a paid product or a service run for commercial advantage) without a commercial licence from Lemomo (LemoLab) — see [LICENSE](LICENSE) for full terms.
  - **Changes made to the docs**: Adapted `AGENTS.md`, `DIRECTOR.md`, `TECHNIQUE.md`, `MY-STYLES.md`, `core/README.md`, and style `STYLE.md`/`DEMO.md` guides for **Antigravity** (interactive `ask_question` prompts for style, aspect ratio, and voice selection; Antigravity's `image-generator` subagent for `✦` styles; Gemini Voice `gemini-3.8-flash-tts` default narration; `~/framecraft-styles/` custom style directory; `tools/setup.sh` integration; mandatory visual storyboard approval gate; active camera choreography and cutout/code animation rules; plus the `animated-story-short` style and `script-expander` skill).
- **Contributed Styles**:
  - **Memphis Diorama by EianLu, in Lemo-Opuscar by Lemomo (LemoLab)** (`styles/memphis-diorama/`)
  - **Crayon World 3D by 2nd1st, in Lemo-Opuscar by Lemomo (LemoLab)** (`styles/crayon-world/`)
- **Code ([MIT License](LICENSES/MIT.txt))**: Code in `core/`, `tools/`, and `skills/` adapted from Lemo-Opuscar is licensed under the **MIT License** (`Copyright (c) 2026 SecondFirst Pty Ltd, trading as LemoLab`; see [LICENSE](LICENSE) and [LICENSES/MIT.txt](LICENSES/MIT.txt)).
- **Vertical Animated Short Grammar**: The `animated-story-short` style (`styles/animated-story-short/`) incorporates pacing and shot-grammar concepts adapted from [beomap-lab](https://github.com/hieudvu/beomap-lab) under the **MIT License** (`Copyright (c) 2026 beomap lab`).
- **Third-Party Material**: Poly Haven models/textures, audio sample libraries, OFL fonts, Kokoro TTS models, and other third-party assets retain their own licences and attribution terms as listed in [LICENSE](LICENSE), [LICENSES/](LICENSES/), [core/assets/polyhaven/SOURCES.md](core/assets/polyhaven/SOURCES.md), [core/audio/INSTRUMENTS.md](core/audio/INSTRUMENTS.md), [core/fonts/OFL.md](core/fonts/OFL.md), [core/tts/KOKORO-SOURCES.md](core/tts/KOKORO-SOURCES.md), and each style's `CREDITS` file.
