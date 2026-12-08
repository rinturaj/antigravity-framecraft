<div align="center">

# 🎬 Antigravity FrameCraft

**100 code-rendered film styles for Antigravity.**  
Pick a style, bring your story, and your agent directs, storyboards, animates, scores, and mixes the film entirely in code.

[![Built for Antigravity](https://img.shields.io/badge/Built%20for-Antigravity-4F46E5?style=for-the-badge)](https://github.com/rinturaj/antigravity-framecraft)
[![Styles](https://img.shields.io/badge/Styles-100-0EA5E9?style=for-the-badge)](styles/README.md)
[![Node](https://img.shields.io/badge/Node-%3E%3D20-339933?style=for-the-badge&logo=node.js&logoColor=white)](package.json)
[![Python](https://img.shields.io/badge/Python-%3E%3D3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](requirements.txt)
[![GitHub Stars](https://img.shields.io/github/stars/rinturaj/antigravity-framecraft?style=for-the-badge)](https://github.com/rinturaj/antigravity-framecraft/stargazers)

[**Demo**](#demo) · [**How It Works**](#how-it-works) · [**Included Skills**](#included-skills) · [**Install**](#install--use-in-antigravity) · [**Style Index**](styles/README.md)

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
