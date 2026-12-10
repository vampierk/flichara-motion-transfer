<div align="center">

# Flichara Motion Transfer · MiniMax H3 4K Agent Skill

**An Agent-Ready Local 4K Video & AddGuide Motion Transfer Pipeline for MiniMax H3 (16GB VRAM Friendly)**

[![Platform](https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-blue?style=flat-square)](#supported-platforms)
[![VRAM](https://img.shields.io/badge/VRAM-16GB%20%7C%2024GB%2B-brightgreen?style=flat-square)](#hardware-tiers)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-purple?style=flat-square)](#quick-install)
[![Powered by Flichara AI](https://img.shields.io/badge/Assets%20%26%20MCP-Flichara%20AI-ff4b4b?style=flat-square)](https://flichara.com)

![Flichara MiniMax H3 4K Pipeline](docs/images/01_hero_pipeline.png)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

[中文图文教程](docs/使用教程_图文版.md) · [Flichara AI 官网](https://flichara.com) · [Workflow Templates](workflows/) · [Prompt Guides](templates/)

</div>

---

## Why This Skill Exists

Setting up **MiniMax H3** locally in ComfyUI usually breaks for 90% of creators: missing custom nodes, wrong model folders, 16GB VRAM out-of-memory crashes on 1080p/4K, and face drift whenever characters turn around.

**`flichara-motion-transfer`** packages our battle-tested **4-Stage 16GB-Safe 4K Pipeline** and **AddGuide Swap-Character / Swap-Scene Motion Transfer** into a standard **Agent Skill**:

1. **Auto Self-Check (`scripts/check_env.py`)** — Inspects your OS, NVIDIA GPU/VRAM tier, RAM, disk space, ComfyUI path, installed nodes, and model files with zero pip dependencies.
2. **Auto Install Missing Files (`scripts/install_missing.py`)** — Clones missing custom nodes and downloads missing HuggingFace weights into exact ComfyUI directories (with `--hf-mirror` acceleration for mainland China).
3. **Guided 4K Production (`scripts/run_pipeline.py`)** — Walks you step-by-step from character reference sheets to Stage 1 preview, 3D Latent 1088p upscale, 16GB-safe chunked second pass (with split save/decode to prevent RAM OOM), and RelayVSR 4K output.

---

## Quick Install (Copy-Paste to Your AI Agent)

Paste the prompt below directly into **Claude Code**, **Cursor**, **Codex**, or **Antigravity**:

```text
请帮我安装并使用 GitHub 仓库 https://github.com/vampierk/flichara-motion-transfer 里的 Agent Skill（flichara-motion-transfer）。
安装完成后，请立即按照 SKILL.md 的第一步运行 scripts/check_env.py 对我的电脑和 ComfyUI 环境进行全面自检，列出已就绪和缺失的节点与模型，并在获得我确认后帮我自动安装缺失文件，全部就绪后引导我开始第一步测试。
```

> **Manual Installation**: Clone this repository into your agent's skills directory (e.g. `~/.claude/skills/flichara-motion-transfer` or `.cursor/skills/flichara-motion-transfer`) and ask your agent: *"Run the `flichara-motion-transfer` self-check."*

---

## Architecture Overview

```mermaid
flowchart LR
    A["Reference Assets<br/>(Flichara 4-View + Empty Scene)"] --> B["Stage 1: First Pass<br/>10Eros PRISM2 · LCM 6-Step<br/>(1088×608 / 608×1088)"]
    M["Optional: AddGuide<br/>Masked 24fps Motion Video<br/>+ Motion Transfer LoRA"] --> B
    B -->|"User Review Gate<br/>Save Native Latent"| C["Stage 2: 3D Latent Upscale<br/>latent_upscaler_3d_fp16<br/>(1920×1088 / 1088×1920)"]
    C --> D["Stage 3A: Chunked HD 2nd Pass<br/>SolAttn int8 + LowVRAM(8)<br/>85/17 Window · 3-Step 0.30"]
    D -->|"POST /free<br/>Release 35GB RAM"| E["Stage 3B: Standalone Decode<br/>VAEDecodeTiled 1088p"]
    E --> F["Stage 4: 4K Delivery<br/>RIFE 4.26 (48fps) + RelayVSR x2<br/>(3840×2176 / 2176×3840)"]
```

### Real 608p First Pass vs. 4K RelayVSR Output

![608p vs 4K Comparison](docs/images/04_quality_comparison_4k.png)

---

## AddGuide Motion Transfer (Swap Character & Swap Scene)

Beyond pure reference generation (Ref2VA), this skill includes our production **AddGuide Motion Transfer** workflow (`workflows/05_addguide_motion_transfer.json`) to transfer exact dance/action timing, hand gestures, and camera framing from any source video onto your own character in a brand-new scene:

- **3 Reference Images (`MiniMaxH3ReferenceToVideo`)**:
  1. `<Picture 1>` **Character Four-View Sheet** — locks outfit texture, body proportions, and multi-angle consistency.
  2. `<Picture 2>` **Empty Scene Image** — supplies the brand-new background and ambient lighting (removes messy original backgrounds cleanly).
  3. `<Picture 3>` **Character Face Close-Up** — locks exact facial proportions.
- **Head-Masked Motion Guide (`MiniMaxH3AddGuide`)**: Injects the 24fps (`17n+5` frame-aligned) source video at frame 0 with head masking so original facial features never bleed through while hands, shoulders, and motion rhythm stay tightly locked, driven by `minimax_h3_motion_transfer_v1.0_ref2va.safetensors` + 10Eros PRISM2 (LCM 6-step).
- **Direct 4K Upgrade**: Once Stage 1 motion passes review, reuse its saved latent checkpoint with `--stage hd4k` to run the exact same **3D Latent 1088p → 16G Chunked Second Pass → RIFE 4.26 + RelayVSR 4K48** pipeline.

### Original Source Video vs. Flichara Motion Transfer (4K Output)

<div align="center">

![Original Source Video vs Flichara Motion Transfer 4K](docs/images/05_motion_transfer_demo.gif)

*Left: Raw source video (cluttered background, different performer) · Right: Character & scene swapped via AddGuide + 4K48 pipeline — hand gestures, posture, and timing stay tightly locked.*

</div>

---

## Supported Platforms & Hardware Tiers

### Supported Platforms
| OS | Local NVIDIA GPU | Remote ComfyUI (`--comfy-url`) | Notes |
| :--- | :---: | :---: | :--- |
| **Windows 10/11** | ✅ Full Support | ✅ Supported | Recommended: put models on NVMe SSD (`~17s` load vs `~115s` on HDD) |
| **Linux / Colab / Cloud** | ✅ Full Support | ✅ Supported | Tested on NVIDIA L4 (24G), A100, RTX 4090/5070 Ti |
| **macOS (Apple Silicon)** | — | ✅ Full Support | Connects cleanly to Windows/Linux/Colab ComfyUI over SSH tunnel |

### Hardware Tiers
| VRAM Tier | Recommended Profile | Capabilities |
| :--- | :--- | :--- |
| **24 GB+ VRAM** (`3090 / 4090 / 5090 / L4 / A100`) | High-Speed Full Pipeline | All 4 stages + AddGuide Motion Transfer + 4K48 |
| **16 GB VRAM** (`4070 Ti Super / 5070 Ti`) | **16G-Safe Profile (Default)** | Full 4 stages via `SolAttn int8` + `LowVRAMAttention(8)` + `85/17` chunked second pass + split decode |
| **< 16 GB VRAM** (`8G / 12G`) | Preview / Cloud Hybrid | Stage 1 preview locally; use `--comfy-url` with a cloud/Colab GPU for 1088p/4K |

---

## Character Consistency Powered by Flichara AI

MiniMax H3 Ref2VA and AddGuide Motion Transfer rely heavily on clean, same-aspect reference sheets. Feeding a single mismatched portrait causes face drift on turns and cutouts against backgrounds.

With **[Flichara AI](https://flichara.com)** you can prepare production-ready upstream assets in seconds:
- **Character Four-View & Turnaround Sheets** — Lock front/side/back/close-up proportions in matching `16:9` or `9:16` aspect ratios.
- **One-Click Outfit Swaps** — Nearly 1,000 curated outfits while keeping exact facial identity.
- **Body Type & Weight Control** — 6 body types × 4 weight tiers (`45 / 52 / 58 / 66 kg`) on the exact same face.
- **768 Pose Mannequins** — Ready-to-use pose & motion transfer references.
- **Native MCP Integration** — Connect Flichara AI directly to Claude Code, Cursor, or Codex for automated batch asset generation.

---

## Repository Structure

```text
flichara-motion-transfer/
├── SKILL.md                                # Agent skill instructions (3-phase guided workflow)
├── README.md                               # Project overview & quick start
├── docs/
│   ├── 使用教程_图文版.md                   # Step-by-step illustrated Chinese user guide
│   └── images/                             # Visual diagrams & real 608p-vs-4K comparisons
├── scripts/
│   ├── check_env.py                        # Zero-dependency cross-platform self-check
│   ├── install_missing.py                  # Auto-installer for nodes & HuggingFace models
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

## License

Workflow configurations, scripts, and documentation are released under the **MIT License**. Third-party model weights (MiniMax H3, 10Eros PRISM2, Latent Upscaler 3D, RelayVSR, RIFE) remain subject to their respective upstream licenses on Hugging Face.
