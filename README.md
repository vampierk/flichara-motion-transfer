<div align="center">

# Flichara Motion Transfer · MiniMax H3 4K Agent Skill

**Turn Any AI Coding Agent Into Your Local MiniMax H3 4K Video & Motion Transfer Studio (16GB VRAM Friendly)**

One installable Agent Skill · Auto environment self-check & model setup · 4-Stage 1088p/4K Pipeline · AddGuide Swap-Character & Swap-Scene Motion Transfer

[![Platform](https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-2563EB?style=flat-square)](#supported-platforms)
[![VRAM](https://img.shields.io/badge/VRAM-16GB%20%7C%2024GB%2B-10B981?style=flat-square)](#hardware-tiers)
[![Pipeline](https://img.shields.io/badge/Pipeline-4%20Stages%20%C2%B7%201088p%20%E2%86%92%204K48-0F172A?style=flat-square)](#how-it-works)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-7C3AED?style=flat-square)](#quick-install)
[![License](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)](#license)

![Flichara MiniMax H3 4K Pipeline](docs/images/01_hero_pipeline.png)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

[中文图文教程](docs/使用教程_图文版.md) · [Flichara AI Studio](https://flichara.com) · [Workflow JSONs](workflows/) · [Prompt Templates](templates/)

> **Don't have a 16 GB GPU?** Skip local setup and run **MiniMax H3** in the cloud on [**Flichara AI**](https://flichara.com): **free unlimited-retry `MiniMax H3 Turbo` 480P · 4s slow queue**, paid generation from **¥0.069/s (~1¢/s)**, and **free unlimited `GPT Image 2.6 (Slow)` 1K** → [Explore features & pricing](#flichara-studio)

</div>

## v3.0 · Verified Profiles + Unmasked / Lighting / Audio Rules

| Profile | RTX 5070 Ti → 4K48 | Quality & Pipeline |
|---|---|---|
| **Recommended · Unmasked All-Rounder** `recommended` | **12m05s · 2.35×** (vs FP16) | ComfyUI · `MiniMaxH3AddGuide` 4 steps + `motion_transfer LoRA` + `SageAttention` → 3D Latent Upscale → no-`<Video 1>` `INT8` 2nd pass → `RIFE v4.26` 48fps → `Tela` native 4K48 (`RelayVSR ×2`) → lossless sRGB. **Preserves original micro-expressions unmasked while locking new identity.** |
| **Original · Maximum Skin Detail** `original` | 28m19s (FP16) / 26m56s (INT8) | Pure ComfyUI · `Ref2VA` FP16 → 3D → full-ref 2nd pass → `RIFE` 48fps → `RelayVSR ×2`. 100% original FP16 skin pores and tone. No Tela or CodecOPSD required. |
| **Fast · Tela Sparse** `fast` | **8m43s · 3.25×** (vs FP16) | `Tela` (`Spark` sparse + `CodecOPSD` pruning) → ComfyUI 3D → [INT8 ConvRot VAE](workflows/03a_hd_second_pass_save_fast.json) → `RIFE` 48fps → `Tela` 4K48. Fastest output; close-up skin texture is slightly softer than FP16. |

### Three Field-Tested Rules Built Into `SKILL.md` (v3.0)
1. **Unmasked + `Subject:` Identity Lock**: Masking the head kills micro-expressions. For 1:1 expression transfer, leave the face **unmasked**, run 4-step AddGuide in pass 1, drop `<Video 1>` in pass 2, and write an explicit `Subject:` description (face shape, hair/bangs, jewelry, outfit) plus `the original person's face from the reference video must not appear.`.
2. **Original Lighting Rule**: To keep the source video's lighting and color temperature, **do not regenerate or replace the background plate**. Background lighting dominates the frame — swapping backgrounds shifts lighting toward the new plate and text prompts alone rarely recover the original mood.
3. **Audio Lip-Sync Rule**: Keep the **source video audio attached** during pass 1 so lip movements lock tightly. Only omit audio reference when you intend to change dialogue or keep the character silent.

<a id="flichara-studio"></a>
## ☁️ Low-Spec GPU? Run MiniMax H3 in the Cloud on Flichara AI (Ultra-Low Pricing + Free Tier)

> **Launch Studio: [https://flichara.com](https://flichara.com)** ｜ **MCP Integration: [https://flichara.com/mcp](https://flichara.com/mcp)** ｜ **7 Languages** (EN, zh-CN, zh-TW, FR, JA, KO, AR with RTL)

No 16 GB VRAM card? Don't want to download 46 GB of weights or debug ComfyUI nodes? Or just want clean four-view character sheets to feed into your local H3 workflow? **Flichara AI** puts **MiniMax H3 video generation, 1:1 cloud motion transfer, character consistency studios, and 35 top AI models** into one zero-setup workspace:

- **Free Tier**: Free slow-queue **`MiniMax H3 Turbo` 480P · 4s** (no daily cap), free unlimited **`GPT Image 2.6 (Slow)` 1K**, plus **20 permanent bonus credits** on sign-up (no card required).
- **Ultra-Low Unit Rates**: On Supreme annual plans, `MiniMax H3 Turbo 480P` drops to **¥0.069/s (~$0.0096/s)** and `768P` to **¥0.17/s**; cloud motion transfer is `480P` 3 cr/s, `768P` 6 cr/s, `1080P` 2nd pass 9 cr/s (**5-credit 60fps RIFE interpolation**); 2K character turnaround sheets start at **10 credits/image**.
- **Transparent Plans**: Starter Trial Pack is just **$3 / 200 credits** (one-time, no auto-renew); annual subscriptions start at **$8/mo** (Pro · 1,000 cr), **$16/mo** (Flagship · 2,500 cr + unlimited slow `H3 Turbo`), and **$24/mo** (Supreme · 5,000 cr + **unlimited slow `H3 & H3 Turbo`**), with 100% auto-refund on failure.

![Flichara AI Home](docs/images/flichara/01-home.png)

### Why Creators Without High-End GPUs Choose Flichara

| Highlight | What You Get Out of the Box |
| :--- | :--- |
| **Genuinely Free Starter Tier** | Web **`MiniMax H3 Turbo` 480P · 4s slow queue for free** (no daily cap, quick human check before submit); **`GPT Image 2.6 (Slow)` 1K free unlimited queue** (2K is just 10 credits); **20 permanent bonus credits** on sign-up (no card required) |
| **Ultra-Low MiniMax H3 Pricing** | On Supreme annual plans, 1 credit drops to **¥0.035**: `MiniMax H3 Turbo 480P` from **¥0.069/s**, `768P` from **¥0.17/s**; Starter Trial Pack is just **$3 / 200 credits** (one-time, no auto-renew); Flagship `$16/mo` unlocks unlimited slow `H3 Turbo`, Supreme `$24/mo` unlocks **unlimited slow `H3 & H3 Turbo`** (up to 40% off annually) |
| **1:1 Cloud Motion Transfer & Post-Processing** | Simple 3-slot UI (character image + motion video ≤15s + optional background): preview in `480P` (3 credits/s) or `768P` (6 credits/s), then upgrade to **`1080P` (9 credits/s) 2nd pass** + **5-credit 60fps RIFE interpolation**; failed jobs are **automatically refunded 100%**, paid tiers include commercial rights & watermark-free downloads |
| **35 Top Models in One Workspace** | No juggling multiple accounts or top-ups — switch freely across **16 image models + 18 video models + 1 motion transfer model**: `MiniMax H3 / Turbo / Max`, `Meta Muse Video 2 & Muse Image 2`, `Sand.ai MAGI-2`, `Wan 4.0 (HappyWan)` (up to 45s native audio), `Seedream 5.5` / `Seedance 2.6`, `Google Veo 3.1` / `Nano Banana 3` (up to 8K), `Kling 4.0`, and `Grok Imagine 2.0` |
| **Consistent Character Pipeline + 5 Asset Libraries** | Full loop from Portrait Studio → Character Studio → Single-Image to Turnaround Sheet (download straight into local H3 for zero face drift) → Pose Studio → Motion Transfer / Multi-Ref Video; includes **1,449 outfits**, **779 pose groups (1,439 images, mannequin & Depth maps)**, **portrait library**, **41 hairstyles**, and **10 makeup styles** |
| **Remote MCP v3.0 & MCP Apps** | Connect **Codex, Claude Code, Cursor, Antigravity, OpenClaw, Hermes, and WorkBuddy** in two lines via standard OAuth Remote MCP + built-in Skill; ships **12 remote tools**, presigned direct uploads, and interactive media/motion-transfer windows *(free tiers are web-only; MCP uses paid channels with automatic failure refunds)* |

### Workspace Snapshots

| Character Turnaround Sheet Gallery (Front/Back + Portrait · One-Click Motion Transfer) | Free AI Video Generator (MiniMax H3 Turbo 480P · 4s Free Tier & Motion Transfer) |
| :---: | :---: |
| ![Flichara Character Turnaround Sheet Gallery (12 anime & realistic multi-view sheets)](docs/images/flichara/02-turnaround-results.jpg) | ![Flichara Free AI Video Generator (MiniMax H3 Turbo 480P 4s free tier and motion transfer)](docs/images/flichara/04-free-video-generator.jpg) |

<details>
<summary><b>Click to expand more studio, asset library & MCP screenshots (6 images)</b></summary>

| Character Studio (Face + Outfit + Body Control) | Single Image to 3/4-View Turnaround Sheet |
| :---: | :---: |
| ![Flichara Character Studio](docs/images/flichara/05-character-studio.png) | ![Flichara Single Image to Turnaround Sheet](docs/images/flichara/06-reference-sheet.png) |
| **AI Image Studio (16 Models · Free 1K Tier)** | **Outfit Library (1,449 Categorized Styles)** |
| ![Flichara AI Image Studio](docs/images/flichara/03-image-studio.png) | ![Flichara Outfit Library](docs/images/flichara/07-costumes-library.png) |
| **Pose Library (779 Groups · Mannequin & Depth)** | **Remote MCP v3.0 & Plugin Setup** |
| ![Flichara Pose Library](docs/images/flichara/08-poses-library.png) | ![Flichara Remote MCP and Plugin Page](docs/images/flichara/09-mcp-plugin.png) |

</details>

> Character composition and turnaround sheets offer two 2K options: `GPT Image 2.6 (Slow)` at **10 credits** and direct 2K at **22 credits** (auto-refunded on failure). Specs & pricing reflect the live production site (`https://flichara.com`) as of 2026-12-24.

---

<a id="quick-install"></a>
### Send one line to your agent

**Recommended (12m05s · Unmasked All-Rounder)**

```text
Load SKILL.md from https://github.com/vampierk/flichara-motion-transfer, inspect my ComfyUI environment, and install the recommended unmasked workflow (AddGuide 4-step + SageAttention + no-ref INT8 2nd pass + Tela 4K48).
```

**Choose recommended / original / fast**

```text
Load SKILL.md from https://github.com/vampierk/flichara-motion-transfer, inspect my environment, let me choose between recommended, original, and fast, then configure ComfyUI automatically.
```

---

## What Is This?

Running **MiniMax H3** locally in ComfyUI usually breaks for 90% of creators before they ever get a usable shot:
- Missing custom nodes (`T8`, `SolAttn`, `RelayVSR`) and cryptic red boxes on the canvas;
- 46 GB of models scattered across multiple Hugging Face repos, placed into the wrong subdirectories;
- 16 GB VRAM / 32 GB RAM machines crashing with OOM the moment you try to decode 1080p or 4K;
- Characters changing faces on turns or looking pasted onto backgrounds because single mismatched portraits were fed into Ref2VA.

**`flichara-motion-transfer`** solves the entire workflow by packaging our production-tested **4-Stage 16GB-Safe 4K Pipeline** and **AddGuide Swap-Character / Swap-Scene Motion Transfer** into a standard **Agent Skill** (`SKILL.md` + zero-dependency Python scripts + sanitized ComfyUI API graphs + prompt templates).

Once installed in your AI agent (**Claude Code**, **Cursor**, **Codex**, or **Antigravity**), the agent does four concrete things for you:

1. **Auto Self-Check (`scripts/check_env.py`)** — Scans your OS, NVIDIA GPU & VRAM tier, system RAM, free disk space, ComfyUI path/API status, custom nodes, and required models with **zero pip dependencies**.
2. **Auto-Install Missing Pieces (`scripts/install_missing.py`)** — After your confirmation, clones missing custom nodes and downloads missing Hugging Face weights into the exact ComfyUI directories (with `--hf-mirror` acceleration for mainland China and safe resume).
3. **Guided 4-Stage 4K Generation (`scripts/run_pipeline.py`)** — Generates fast 6-step previews with native Latent Checkpoints, pauses for your visual approval, then automatically runs **3D Latent 1088p Upscale → 16GB Chunked Low-Noise Second Pass (split save/decode) → RelayVSR 4K**.
4. **AddGuide Swap-Character & Swap-Scene Motion Transfer** — Transfers exact choreography, finger gestures, and camera framing from any source video onto your own character in a brand-new scene, then feeds directly into the same 4K pipeline.

---

### Manual Installation (Optional)

```bash
# Claude Code
git clone https://github.com/vampierk/flichara-motion-transfer.git ~/.claude/skills/flichara-motion-transfer

# Cursor (project-level)
git clone https://github.com/vampierk/flichara-motion-transfer.git .cursor/skills/flichara-motion-transfer

# Run the zero-dependency self-check immediately
python3 scripts/check_env.py --comfy-url http://127.0.0.1:8188
```

---

<a id="how-it-works"></a>
## How It Works (4-Stage 16GB-Safe 4K Architecture)

<p align="center">
  <img src="docs/images/02_architecture_vertical.png" alt="4-Stage MiniMax H3 4K48 Pipeline Architecture" width="680" />
</p>

Every stage has a strict responsibility, and **Stage 1 always pauses at a human review gate** so you never waste 1088p/4K GPU time on a bad seed:

| Stage & Resolution | Workflow | Core Setup | Purpose |
| :--- | :--- | :--- | :--- |
| **1 · First Pass**<br>`1088×608` · `608×1088` | [01_ref2va](workflows/01_ref2va_first_pass.json) | 10Eros PRISM2 (int8HQ) · LCM 6 steps · Saves native latent checkpoint | Fast ~100s preview to lock composition, acting, and face consistency before upscaling |
| **2 · 3D Latent Upscale**<br>`1920×1088` · `1088×1920` | [02_latent_3d](workflows/02_latent_upscale_3d.json) | 3D Latent Upscaler (fp16) · `honor_dimensions_exp` | Upscales directly in 3D latent space without blurry pixel interpolation |
| **3A · Chunked HD 2nd Pass**<br>`1920×1088` · `1088×1920` | [03a_hd_save](workflows/03a_hd_second_pass_save.json) | SolAttn (int8) + LowVRAM(8) + ChunkFFN(8) · `full_clip_safe` window · Full-frame spatial (no seams) · 3 steps · `denoise=0.30` | Restores true matte skin pores, eyelashes, and fabric texture on 16 GB VRAM; saves latent without decoding yet |
| **3B · Standalone Decode**<br>`1920×1088` · `1088×1920` | [03b_decode](workflows/03b_hd_second_pass_decode.json) | `POST /free` to unload ~35 GB RAM first, then `VAEDecodeTiled` (`temporal_size=16`) | Eliminates 32–52 GB system RAM OOM crashes during 1088p VAE decoding |
| **4 · 4K48 Delivery**<br>`3840×2176` · `2176×3840` | [04_relayvsr](workflows/04_relayvsr_4k.json) | RIFE 4.26 ×2 (24 → 48 fps) → RelayVSR ×2 (`detail=0.1`) | Crisp, natural 4K delivery without over-sharpened plastic artifacts |

### Why Characters Stay Consistent (The Anti-Drift Rules)

1. **Aspect-Matched Four-View Reference Sheets**: H3 crops mismatched reference images. A `16:9` project must receive a `16:9` four-view turnaround sheet (front, side, back, and close-up portrait on a neutral grey background) so turns and close-ups never invent a new face.
2. **Shared Ambient Lighting & Real Matte Skin**: Our prompt templates enforce unified scene lighting and `Natural matte skin with fine real texture, no oily shine`.
3. **Strict Blacklist**: Never write beauty buzzwords (`glow`, `porcelain`, `dewy`, `beauty filter` → causes oily plastic faces) or studio lamp names (`softbox`, `reflector`, `light stand` → H3 literally draws lamps inside the scene).
4. **Explicit In-Frame Headcount**: Every `[Shot]` locks `Only one person is in frame` or `exactly two people in frame`; off-screen subjects are referenced by gaze direction only so they never wander into frame.

### Real 608p First Pass vs. 4K RelayVSR Output

![608p vs 4K Comparison](docs/images/04_quality_comparison_4k.png)

---

## AddGuide Motion Transfer (Unmasked Default · Optional Scene Swap)

Beyond pure reference generation (Ref2VA), this skill ships our production-tested **AddGuide Motion Transfer** pipeline (`workflows/05_addguide_motion_transfer.json`) to transfer exact choreography, eye micro-expressions, hand gestures, and camera framing onto your own character:

- **`MiniMaxH3ReferenceToVideo` (1 required + 1 optional)**
  1. `<Picture 1>` **Character 3/4-View Sheet (required)**: locks face, hairstyle, jewelry, body proportions, and outfit consistency (never feed a separately cropped `face.png`).
  2. `<Picture 2>` **Empty Target Scene (optional)**: **omit it to preserve the source video's original lighting and color temperature**; passing a new plate shifts lighting toward the new background.
- **Unmasked Motion Guide (`MiniMaxH3AddGuide`)**: Injects the unmasked `24 fps` source video (`17n+5` frames) at frame 0 with `minimax_h3_motion_transfer_v1.0_ref2va.safetensors` (requires `motion_transfer:` prefix + explicit **`Subject:`** description) + `10Eros PRISM2` · **`lcm` 4 steps** + `MiniMaxH3MemoryEfficientSageAttentionPatch` (`SageAttention`), then **drops `<Video 1>` in pass 2** to keep 1:1 micro-expressions while locking the new identity. *(Fall back to a **compact Gaussian-feathered circle head mask** `r ≈ 0.52 × max(bw, bh)`, `sigma ≈ 18` only if large scene swaps or extreme profiles still bleed.)*
- **Audio Lip-Sync**: Keep source audio attached in pass 1 for tight lip-sync; detach only when changing dialogue, keeping lips closed, or avoiding singing mouth motion (remux original audio losslessly via `ffmpeg` at the end).
- **Direct 4K48 Upgrade**: After Stage 1 review, run `--stage hd4k` to execute **3D Latent Upscale → no-`<Video 1>` INT8 2nd Pass → `RIFE v4.26` 48fps → `Tela` native `RelayVSR ×2` → `0.1s` lossless sRGB remux**.

### Full-Width 16:9 Showcase: Reference Inputs · Original Video · Flichara 4K48 Output

https://github.com/user-attachments/assets/de503609-e2fe-4cb8-84e9-a32ff26fd568

*Left: Flichara character four-view + target empty scene · Center: Raw source video · Right: Character & scene swapped via AddGuide + 4K48 pipeline — every finger, wrist twist, and beat stays tightly locked.*

---

## Need Cloud GPU Power or Turnaround Character Sheets?

Skip local VRAM headaches and try [**Flichara AI (`flichara.com`)**](#flichara-studio) — featuring **free `MiniMax H3 Turbo` 480P · 4s slow queue**, ultra-low pricing from **¥0.069/s**, **35 top models** in one studio, and built-in character consistency tools with 5 reusable asset libraries.

---

## What the Outputs Look Like

Running `scripts/run_pipeline.py` keeps every artifact cleanly organized in your chosen `--out` folder:

```text
my_shot_output/
├── 01_first_1088x608.mp4          # Stage 1 fast preview (review before upscaling!)
├── 02_latent_1920x1088.mp4        # Stage 2 3D latent upscale decode
├── 03_second_1920x1088.mp4        # Stage 3B 1088p chunked low-noise second pass
├── 04_final_4K.mp4                # Stage 4 RelayVSR x2 4K final delivery
└── pipeline_state.json            # Saved latent checkpoint names & SHA256 hashes
```

Example **Ref2VA 6-section prompt** (`examples/sample_prompt_tokyo_16x9.txt`):

```text
subject_definitions:
<Subject 1> is the adult East Asian woman shown in <Picture 1>, preserving her exact face, dark wavy chestnut-brown hair, grey ribbed knit long-sleeve midi dress, small silver hoop earrings, fine silver necklace, black structured handbag and black pointed heels.
<Picture 2> is the empty rain-slicked Tokyo shopping alley at blue hour...

detailed_description:
Photorealistic, East Asian realism, natural lighting, realistic textures. Cool blue-hour twilight with warm amber ambient spill... Natural matte skin with fine real texture, no oily shine. Depth of field follows each shot as described. Avoid beauty filter, waxy or glossy skin, extra people, subtitles, captions, readable extra text, extra fingers.

[Shot 1]
Medium-full tracking shot at 47° angle. Only one person is in frame: <Subject 1> walks slowly forward...

At 00:03.500 [Shot 2]
Static close-up portrait at 29° angle. Only one person is in frame: <Subject 1> pauses near the right side of the alley...
```

---

## How to Customize It for Your Own Workflow

Everything is plain Markdown, JSON, and standard-library Python — edit any layer and your agent picks up the change immediately:

| Layer | File(s) to Edit | What Changes |
| :--- | :--- | :--- |
| **Prompt Rules** | `templates/ref2va-prompt-template.md`<br>`templates/addguide-prompt-template.md` | Visual style prefix, lighting rules, camera vocabulary, blacklist words, dialogue format |
| **Workflow Parameters** | `workflows/*.json` | Default seed, step count, temporal window (`85/17`), second-pass `denoise` (`0.30`), RelayVSR `detail` (`0.1`) |
| **Model & Node Manifest** | `scripts/check_env.py`<br>`scripts/install_missing.py` | Swap base checkpoints, add custom LoRAs (e.g., 20-step V2 hybrid for heavy combat/water), or pin specific Hugging Face repos |
| **Agent Behavior** | `SKILL.md` | Review gates, automatic asset prep instructions, Flichara MCP integration steps |

### Three Common Customizations
1. **Switch Aspect Ratio (9:16 Vertical / 4:3 Landscape)**: Pass `--aspect 9:16` (`608×1088 → 1088×1920 → 2176×3840`) or `--aspect 4:3` (`896×672 → 1664×1248 → 3328×2496`) to `scripts/run_pipeline.py`.
2. **Heavy Action / Combat / Rain Shots**: Swap the Stage 1 model in `workflows/01_ref2va_first_pass.json` to Singularity V2 Hybrid + Turbo 20 steps for crisp water droplets and fast martial arts motion.
3. **Add Hard-Cut-Safe RIFE 48fps**: Before Stage 4 RelayVSR, run `RIFE 4.26` 2× interpolation per shot (split at hard-cut frame numbers) so cut boundaries never produce ghosted blended frames.

---

<a id="supported-platforms"></a>
## Supported Platforms, Hardware Tiers & Required Models

### Supported Platforms
| OS | Local NVIDIA GPU | Remote ComfyUI (`--comfy-url`) | Practical Notes |
| :--- | :---: | :---: | :--- |
| **Windows 10/11** | ✅ Full Support | ✅ Supported | **Put models on NVMe SSD**: 19.3 GB checkpoint loads in `~17s` on NVMe vs. `~115s` on mechanical HDD |
| **Linux / Colab / Cloud** | ✅ Full Support | ✅ Supported | Verified on NVIDIA L4 (24 GB), A100, and RTX 4090 / 5070 Ti |
| **macOS (Apple Silicon)** | — | ✅ Full Support | Runs agent orchestration locally while dispatching GPU jobs to Windows/Linux/Colab over SSH tunnel |

<a id="hardware-tiers"></a>
### Hardware Tiers
| VRAM Tier | Recommended Profile | What You Can Run |
| :--- | :--- | :--- |
| **24 GB+ VRAM** (`3090 / 4090 / 5090 / L4 / A100`) | High-Speed Full Pipeline | All 4 stages + AddGuide Motion Transfer + 4K48 smoothly |
| **16 GB VRAM** (`4070 Ti Super / 5070 Ti`) | **16G-Safe Profile (Default)** | Full 4 stages via `SolAttn int8` + `LowVRAMAttention(8)` + `full_clip_safe` temporal chunking + split save/decode |
| **< 16 GB VRAM** (`8G / 12G`) | Preview / Cloud Hybrid | Stage 1 preview locally; point `--comfy-url` to a cloud/Colab GPU for 1088p/4K |

### Engines, Custom Nodes & LoRA Matrix (By Profile)

| Type | Name / Node / Env Var | Profiles | Role & Notes |
| :--- | :--- | :---: | :--- |
| **External Engine** | **`Tela`** (`TELA_BIN` or `PATH`) | `recommended` / `fast` | Pure C++ MiniMax H3 inference & native `RelayVSR ×2` 4K48 upscaler. `recommended` uses Tela for final 4K48 only; `fast` uses it for Pass 1 and 4K48 (close ComfyUI first to free VRAM) |
| **External Pruning Module** | **`CodecOPSD`** (`CODECOPSD_PATH`) | **`fast`** only | Prunes redundant reference video tokens inside Tela Pass 1 (with `Spark` sparse attention, drops Pass 1 to ~`2m13s`); **NOT required** for `recommended` or `original` |
| **Custom Node Pack** | **`comfyui-minimax-h3-audio-T8`**<br>`MiniMaxH3AudioConditioningT8`, `MiniMaxH3AddGuide`, `MiniMaxH3MemoryEfficientSageAttentionPatch`, `NativeLatentCheckpoint`, `LearnedLatentUpscale`, `ChunkedTwoPassUpscale` | All | Core H3 A/V conditioning, latent checkpoints, 3D latent upscale, 16G chunked 2nd pass, motion guide, and SageAttention patch (requires compatible `sageattention` Python package) |
| **Custom Node Pack** | **`ComfyUI-SolAttn_triton`** (`SolAttnPatch`) | All | 16G-safe sparse quantized attention patch used alongside `LowVRAMAttention(8)` and `ChunkFeedForward(8)` |
| **ComfyUI Core Nodes** | **`FrameInterpolationModelLoader` + `FrameInterpolate`** / **`RelayVSRConditioning` + `VSRDecode`** | All | Built into latest ComfyUI Core: `RIFE v4.26` 24→48fps interpolation and native `RelayVSR ×2` upscale |
| **Motion Transfer LoRA** | **`minimax_h3_motion_transfer_v1.0_ref2va.safetensors`** (~0.6 GB, `loras/`) | All (Motion) | Enables `AddGuide` pose/expression transfer; **prompt must begin with `motion_transfer:`** (`strength=1.0`) |
| **Fast Video VAE** | **`minimax_h3_video_vae_int8_convrot.safetensors`** (~2.5 GB, `vae/`) | `recommended` / `fast` | Speeds up 1088p decode; skin tone/micro-texture differs slightly from `FP16 VAE` (fall back to `original` for zero diff) |

### Required Models (~46 GB Base, Auto-Installed by `install_missing.py`)
| Target Folder & Filename | Size | Role |
| :--- | :---: | :--- |
| `diffusion_models/`<br>`10Eros_Max_SingularityV2_PRISM2_PikaFlex_0.85_int8HQ.safetensors` | ~19.3 GB | Main H3 PRISM2 4/6-step video-audio model |
| `text_encoders/`<br>`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | ~15.0 GB | Qwen3VL-32B multimodal text encoder |
| `vae/`<br>`minimax_h3_video_vae_fp16.safetensors` | ~5.0 GB | MiniMax H3 Video VAE (`original` default) |
| `vae/` *(recommended / fast)*<br>`minimax_h3_video_vae_int8_convrot.safetensors` | ~2.5 GB | MiniMax H3 INT8 ConvRot fast video VAE |
| `vae/`<br>`minimax_h3_audio_vae_fp32.safetensors` | ~0.6 GB | MiniMax H3 Audio VAE |
| `latent_upscale_models/`<br>`minimax_h3_latent_upscaler_3d_fp16.safetensors` | ~0.7 GB | 3D Latent Upscaler (608p → 1088p) |
| `diffusion_models/`<br>`relayvsr_x2_lightx2v_int8_convrot.safetensors` | ~5.2 GB | RelayVSR ×2 4K super-resolution |
| `vae/`<br>`relayvsr_flash_vae_x2_fp32.safetensors` | ~0.13 GB | RelayVSR Flash VAE |
| `loras/` *(Motion Transfer)*<br>`minimax_h3_motion_transfer_v1.0_ref2va.safetensors` | ~0.6 GB | AddGuide Motion Transfer LoRA (`motion_transfer:` prefix) |
| `frame_interpolation/` *(48fps)*<br>`rife_v4.26.safetensors` | ~0.05 GB | RIFE v4.26 2× frame interpolation (24 → 48 fps) |

---

## Repository Structure

```text
flichara-motion-transfer/
├── SKILL.md                                # Agent skill instructions (3-phase guided state machine)
├── README.md                               # English master README (+ zh-CN / ja / ko / es)
├── docs/
│   ├── 使用教程_图文版.md                   # Step-by-step illustrated Chinese user guide
│   └── images/                             # Pipeline visuals, Flichara UI captures & 4K comparisons
├── scripts/
│   ├── check_env.py                        # Zero-dependency cross-platform environment self-check
│   ├── install_missing.py                  # Auto-installer for missing nodes & Hugging Face models
│   └── run_pipeline.py                     # Unified runner for Ref2VA 4K & AddGuide Motion Transfer
├── workflows/
│   ├── 01_ref2va_first_pass.json           # Stage 1: 10Eros PRISM2 LCM 6-step + save latent
│   ├── 02_latent_upscale_3d.json           # Stage 2: 3D Latent Upscaler (1088p)
│   ├── 03a_hd_second_pass_save.json        # Stage 3A: Chunked HD 2nd pass (save latent only)
│   ├── 03b_hd_second_pass_decode.json      # Stage 3B: Standalone low-RAM 1088p VAE decode
│   ├── 03a_hd_second_pass_save_fast.json   # Stage 3A (recommended & fast): no-<Video 1> INT8 ConvRot 2nd pass
│   ├── 04_relayvsr_4k.json                 # Stage 4: RelayVSR x2 4K upscale (detail=0.1)
│   └── 05_addguide_motion_transfer.json    # AddGuide swap-character & swap-scene motion transfer
├── templates/
│   ├── ref2va-prompt-template.md           # 6-section Ref2VA prompt template & anti-drift rules
│   └── addguide-prompt-template.md         # AddGuide timed expression & motion transfer template
└── examples/
    ├── sample_character_4view_16x9.png     # Sample 16:9 four-view character sheet
    ├── sample_scene_tokyo_alley_16x9.png   # Sample 16:9 empty twilight scene
    └── sample_prompt_tokyo_16x9.txt        # Ready-to-run sample prompt
```

---

## Boundaries & Honest Trade-Offs

- **No bundled model weights**: This repo does not ship the ~46 GB weights; `scripts/install_missing.py` downloads them directly from upstream Hugging Face repositories (with `--hf-mirror` support) only after your confirmation.
- **System RAM matters on 1088p decode**: On 32–52 GB RAM machines, start ComfyUI with `--cache-none` and always use our split `03a` (save latent) → `/free` → `03b` (standalone decode) flow so the 35 GB diffusion/CLIP models are evicted before 1088p VAE decoding.
- **NVMe SSD strongly recommended**: Keeping the 19.3 GB checkpoint on a mechanical HDD adds ~100 seconds per load; moving it to an NVMe SSD drops load time to ~17 seconds.
- **Safe by design**: Never deletes user files, never overwrites already-downloaded models, and queues cleanly without interrupting other running ComfyUI jobs.

---

<a id="license"></a>
## License

Workflow configurations, scripts, and documentation are released under the **MIT License**. Third-party model weights (MiniMax H3, 10Eros PRISM2, Latent Upscaler 3D, RelayVSR, RIFE) remain subject to their respective upstream licenses on Hugging Face.

---
