<div align="center">

# Flichara Motion Transfer · MiniMax H3 4K Agent Skill

**Turn Any AI Coding Agent Into Your Local MiniMax H3 4K Video & Motion Transfer Studio (16GB VRAM Friendly)**

One installable Agent Skill · Auto environment self-check & model setup · 4-Stage 1088p/4K Pipeline · AddGuide Swap-Character & Swap-Scene Motion Transfer

[![Platform](https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-2563EB?style=flat-square)](#supported-platforms)
[![VRAM](https://img.shields.io/badge/VRAM-16GB%20%7C%2024GB%2B-10B981?style=flat-square)](#hardware-tiers)
[![Pipeline](https://img.shields.io/badge/Pipeline-4%20Stages%20%C2%B7%201088p%20%E2%86%92%204K48-0F172A?style=flat-square)](#how-it-works)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-7C3AED?style=flat-square)](#quick-install)
[![Powered by Flichara AI](https://img.shields.io/badge/Character%20Studio%20%26%20MCP-Flichara%20AI-EF4444?style=flat-square)](https://flichara.com)
[![License](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)](#license)

![Flichara MiniMax H3 4K Pipeline](docs/images/01_hero_pipeline.png)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

[中文图文教程](docs/使用教程_图文版.md) · [Flichara AI Studio](https://flichara.com) · [Workflow JSONs](workflows/) · [Prompt Templates](templates/)

</div>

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

<a id="quick-install"></a>
## 60-Second Install (Copy-Paste to Your AI Agent)

You do **not** need to manually hunt for nodes, edit JSONs, or guess model folders. Copy this prompt and paste it directly into **Claude Code**, **Cursor**, **Codex**, or **Antigravity**:

```text
Please install and activate the Agent Skill from https://github.com/vampierk/flichara-motion-transfer (`flichara-motion-transfer`).
Once installed, immediately follow Phase 1 in SKILL.md and run `python3 scripts/check_env.py` to inspect my computer and ComfyUI environment, list what is ready vs. missing, ask my confirmation before installing missing nodes/models, and guide me through my first test run once everything is ready.
```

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
| **1 · First Pass**<br>`1088×608` · `608×1088` | [01_ref2va](workflows/01_ref2va_first_pass.json)<br>[05_addguide](workflows/05_addguide_motion_transfer.json) | 10Eros PRISM2 (int8HQ) · LCM 6 steps · Saves native latent checkpoint | Fast ~100s preview to lock composition, acting, and face consistency before upscaling |
| **2 · 3D Latent Upscale**<br>`1920×1088` · `1088×1920` | [02_latent_3d](workflows/02_latent_upscale_3d.json) | 3D Latent Upscaler (fp16) · `honor_dimensions_exp` | Upscales directly in 3D latent space without blurry pixel interpolation |
| **3A · Chunked HD 2nd Pass**<br>`1920×1088` · `1088×1920` | [03a_hd_save](workflows/03a_hd_second_pass_save.json) | SolAttn (int8) + LowVRAM(8) + ChunkFFN(8) · 85/17 window · Full-frame spatial (no seams) · 3 steps · `denoise=0.30` | Restores true matte skin pores, eyelashes, and fabric texture on 16 GB VRAM; saves latent without decoding yet |
| **3B · Standalone Decode**<br>`1920×1088` · `1088×1920` | [03b_decode](workflows/03b_hd_second_pass_decode.json) | `POST /free` to unload ~35 GB RAM first, then `VAEDecodeTiled` (`temporal_size=16`) | Eliminates 32–52 GB system RAM OOM crashes during 1088p VAE decoding |
| **4 · 4K48 Delivery**<br>`3840×2176` · `2176×3840` | [04_relayvsr](workflows/04_relayvsr_4k.json) | RelayVSR ×2 (`detail=0.1`) + optional RIFE 4.26 2× interpolation (`24→48fps`) | Crisp, natural 4K delivery without over-sharpened plastic artifacts |

### Why Characters Stay Consistent (The Anti-Drift Rules)

1. **Aspect-Matched Four-View Reference Sheets**: H3 crops mismatched reference images. A `16:9` project must receive a `16:9` four-view turnaround sheet (front, side, back, and close-up portrait on a neutral grey background) so turns and close-ups never invent a new face.
2. **Shared Ambient Lighting & Real Matte Skin**: Our prompt templates enforce unified scene lighting and `Natural matte skin with fine real texture, no oily shine`.
3. **Strict Blacklist**: Never write beauty buzzwords (`glow`, `porcelain`, `dewy`, `beauty filter` → causes oily plastic faces) or studio lamp names (`softbox`, `reflector`, `light stand` → H3 literally draws lamps inside the scene).
4. **Explicit In-Frame Headcount**: Every `[Shot]` locks `Only one person is in frame` or `exactly two people in frame`; off-screen subjects are referenced by gaze direction only so they never wander into frame.

### Real 608p First Pass vs. 4K RelayVSR Output

![608p vs 4K Comparison](docs/images/04_quality_comparison_4k.png)

---

## AddGuide Motion Transfer (Swap Character & Swap Scene)

Beyond pure reference generation (Ref2VA), this skill ships our production **AddGuide Motion Transfer** pipeline (`workflows/05_addguide_motion_transfer.json`) to transfer exact choreography, finger gestures, wrist angles, and camera framing from any source video onto **your own character** inside a **brand-new scene**:

- **3 Reference Images (`MiniMaxH3ReferenceToVideo`)**:
  1. `<Picture 1>` **Character Four-View Sheet** — locks outfit texture, body proportions, and back/side consistency.
  2. `<Picture 2>` **Empty Target Scene** — supplies the new environment and ambient lighting, cleanly eliminating cluttered original backgrounds.
  3. `<Picture 3>` **Character Face Close-Up** — locks exact facial proportions.
- **Head-Masked Motion Guide (`MiniMaxH3AddGuide`)**: Injects the `24 fps` (`17n+5` frame-aligned) source video at frame 0 with head masking so original facial features never bleed through while hands, shoulders, and motion rhythm stay tightly locked, powered by `minimax_h3_motion_transfer_v1.0_ref2va.safetensors` + `10Eros PRISM2` (LCM 6 steps).
- **Direct 4K48 Upgrade**: Once Stage 1 motion passes review, reuse its saved latent checkpoint via `--stage hd4k` to run the exact same **3D Latent 1088p → 16GB Chunked Second Pass → RIFE 4.26 + RelayVSR 4K48** pipeline.

### Full-Width 16:9 Showcase: Reference Inputs · Original Video · Flichara 4K48 Output

https://github.com/user-attachments/assets/de503609-e2fe-4cb8-84e9-a32ff26fd568

*Left: Flichara character four-view + target empty scene · Center: Raw source video · Right: Character & scene swapped via AddGuide + 4K48 pipeline — every finger, wrist twist, and beat stays tightly locked.*

---

## Preparing Consistent Character Assets with Flichara AI

The single biggest factor behind non-drifting Ref2VA and Motion Transfer outputs is **the quality and angle coverage of your character sheet**. We built **[Flichara AI](https://flichara.com)** specifically as the upstream character asset studio for local AI video pipelines:

### 1. Character Compose Studio (`flichara.com/studio`)
Upload a face reference + pick or upload an outfit → generate a clean, neutral-grey **Close-Up + 3-View Turnaround Sheet** ready to feed directly into MiniMax H3:

![Flichara AI Character Compose Studio](docs/images/flichara_studio_compose.png)

### 2. Single-Image to Four-View Turnaround (`flichara.com/reference-sheet`)
Drop any single portrait or half-body photo → automatically expand it into a matching **2K 3:2 Four-View Sheet** (front close-up + front/side/back full-body) with locked facial identity and proportions:

![Flichara AI Single Image to Four-View](docs/images/flichara_single_to_4view.png)

### 3. Curated Outfit Library, Body/Weight Control & MCP Automation
Swap between **nearly 1,000 curated outfits**, control **6 body types × 4 weight tiers (`45 / 52 / 58 / 66 kg`)** on the exact same face, browse **768 pose control mannequins**, or connect **Flichara MCP** directly to Claude Code / Cursor / Codex for automated batch asset generation:

![Flichara AI Outfit Library](docs/images/flichara_outfit_library.png)

### 4. Companion MCP Plugin (`flichara-marketplace`) — Smart Image-Gen Routing
If your AI agent **lacks a built-in image generator** (so the workflow never stalls), or if you want to choose between **Flichara AI MCP** and your agent's built-in image tool right inside chat, install our official companion plugin [**`vampierk/flichara-marketplace`**](https://github.com/vampierk/flichara-marketplace) (remote HTTP MCP at `https://flichara.com/mcp`, zero local dependencies):

```bash
# Codex
codex plugin marketplace add https://github.com/vampierk/flichara-marketplace.git --ref main
codex plugin add flichara@flichara

# Claude Code
/plugin marketplace add vampierk/flichara-marketplace
/plugin install flichara@flichara
```

- **Agent without image generation**: `SKILL.md` automatically prompts you to enable the `flichara` MCP plugin (or open `flichara.com` web studio) so the pipeline never breaks.
- **Agent with built-in image generation**: Whenever a step needs a new character four-view or scene image, the agent always asks you to choose between **Flichara AI MCP** vs. **built-in image generation** vs. **local files**.
- **Billing note**: Flichara MCP uses paid credit models (`GPT Image 2.6` / `Seedream 5.0 Pro`, auto-refunded on failure) and does not support free models; for free web models, call `open_charaforge` or visit [flichara.com](https://flichara.com).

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

### Four Common Customizations
1. **Switch to 9:16 Vertical Short Drama**: Pass `--aspect 9:16` to `scripts/run_pipeline.py` — automatically switches Stage 1 to `608×1088`, Stage 2/3 to `1088×1920`, and Stage 4 to `2176×3840`.
2. **Heavy Action / Combat / Rain Shots**: Swap the Stage 1 model in `workflows/01_ref2va_first_pass.json` to Singularity V2 Hybrid + Turbo 20 steps for crisp water droplets and fast martial arts motion.
3. **Add Hard-Cut-Safe RIFE 48fps**: Before Stage 4 RelayVSR, run `RIFE 4.26` 2× interpolation per shot (split at hard-cut frame numbers) so cut boundaries never produce ghosted blended frames.
4. **Automate Batch Assets via Flichara MCP**: Connect [Flichara AI](https://flichara.com) MCP to your agent so it generates character four-views and outfit variants automatically before invoking `run_pipeline.py`.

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
| **16 GB VRAM** (`4070 Ti Super / 5070 Ti`) | **16G-Safe Profile (Default)** | Full 4 stages via `SolAttn int8` + `LowVRAMAttention(8)` + `85/17` temporal chunking + split save/decode |
| **< 16 GB VRAM** (`8G / 12G`) | Preview / Cloud Hybrid | Stage 1 preview locally; point `--comfy-url` to a cloud/Colab GPU for 1088p/4K |

### Required Models (~46 GB Total, Auto-Installed by `install_missing.py`)
| Target Folder & Filename | Size | Role |
| :--- | :---: | :--- |
| `diffusion_models/`<br>`10Eros_Max_SingularityV2_PRISM2_PikaFlex_0.85_int8HQ.safetensors` | ~19.3 GB | Main H3 PRISM2 6-step video-audio model |
| `text_encoders/`<br>`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | ~15.0 GB | Qwen3VL-32B multimodal text encoder |
| `vae/`<br>`minimax_h3_video_vae_fp16.safetensors` | ~5.0 GB | MiniMax H3 Video VAE |
| `vae/`<br>`minimax_h3_audio_vae_fp32.safetensors` | ~0.6 GB | MiniMax H3 Audio VAE |
| `latent_upscale_models/`<br>`minimax_h3_latent_upscaler_3d_fp16.safetensors` | ~0.7 GB | 3D Latent Upscaler (608p → 1088p) |
| `diffusion_models/`<br>`relayvsr_x2_lightx2v_int8_convrot.safetensors` | ~5.2 GB | RelayVSR ×2 4K super-resolution |
| `vae/`<br>`relayvsr_flash_vae_x2_fp32.safetensors` | ~0.13 GB | RelayVSR Flash VAE |
| `loras/` *(Motion Transfer)*<br>`minimax_h3_motion_transfer_v1.0_ref2va.safetensors` | ~0.6 GB | AddGuide Motion Transfer LoRA |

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

<div align="center">

## Built for Consistent AI Video Production

### **[Flichara AI · flichara.com](https://flichara.com)**

**Character Four-Views · 1,000+ One-Click Outfits · 6 Body Types × 4 Weight Tiers · 768 Pose Mannequins · MCP Automation**

`#MiniMaxH3` · `#ComfyUI` · `#MotionTransfer` · `#AIShortDrama` · `#AgentSkill` · `#MCP` · `#FlicharaAI`

<sub>If this workflow saved you hours of ComfyUI debugging, consider giving the repo a Star ⭐️</sub>

</div>
