<div align="center">

# Flichara Motion Transfer · MiniMax H3 4K 智能体技能

**把任意 AI 编程智能体变成你的本地 MiniMax H3 4K 视频与动作迁移工作室，16 GB 显存也能运行**

可安装的智能体技能 · 自动环境自检与模型配置 · 四阶段 1088p/4K 流程 · AddGuide 换人换景动作迁移

[![Platform](https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-2563EB?style=flat-square)](#supported-platforms)
[![VRAM](https://img.shields.io/badge/VRAM-16GB%20%7C%2024GB%2B-10B981?style=flat-square)](#hardware-tiers)
[![Pipeline](https://img.shields.io/badge/Pipeline-4%20Stages%20%C2%B7%201088p%20%E2%86%92%204K48-0F172A?style=flat-square)](#how-it-works)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-7C3AED?style=flat-square)](#quick-install)
[![Powered by Flichara AI](https://img.shields.io/badge/Character%20Studio%20%26%20MCP-Flichara%20AI-EF4444?style=flat-square)](https://flichara.com)
[![License](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)](#license)

![Flichara MiniMax H3 4K 工作流程](docs/images/01_hero_pipeline_zh.png)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

[中文图文教程](docs/使用教程_图文版.md) · [Flichara AI 工作室](https://flichara.com) · [工作流 JSON](workflows/) · [提示词模板](templates/)

</div>

---

## 这是什么？

对 90% 的创作者来说，在 ComfyUI 本地运行 **MiniMax H3** 时，往往还没生成一个可用镜头就遇到了问题：
- 缺少自定义节点（`T8`、`SolAttn`、`RelayVSR`），画布上出现难以排查的红框；
- 46 GB 模型分散在多个 Hugging Face 仓库，下载后容易放错子目录；
- 16 GB 显存、32 GB 内存的机器一解码 1080p 或 4K 就因内存不足（OOM）而崩溃；
- 给 Ref2VA 输入不匹配的单张肖像，导致角色转身时变脸，或看起来像是贴在背景上。

**`flichara-motion-transfer`** 把经过实际制作验证的 **16 GB 显存四阶段 4K 流程**和 **AddGuide 换人换景动作迁移**打包成标准**智能体技能**，覆盖完整流程（`SKILL.md`、零依赖 Python 脚本、经清理的 ComfyUI API 工作流和提示词模板）。

安装到 AI 智能体（**Claude Code**、**Cursor**、**Codex** 或 **Antigravity**）后，智能体可以完成四件事：

1. **自动环境自检（`scripts/check_env.py`）**：检查操作系统、NVIDIA GPU 和显存档位、系统内存、可用磁盘空间、ComfyUI 路径与 API 状态、自定义节点及所需模型，**无需安装任何 pip 依赖**。
2. **自动补齐缺失组件（`scripts/install_missing.py`）**：经你确认后，克隆缺失的自定义节点，并将 Hugging Face 权重下载到对应的 ComfyUI 目录。支持断点续传，中国大陆用户可用 `--hf-mirror` 加速。
3. **引导式四阶段 4K 生成（`scripts/run_pipeline.py`）**：先用 6 步快速生成预览并保存原生潜变量检查点，等待你审片确认，再自动执行 **3D 潜空间放大至 1088p → 16 GB 显存分块低噪二次处理（保存与解码分离）→ RelayVSR 4K**。
4. **AddGuide 换人换景动作迁移**：把任意源视频的编排、手指动作和取景准确迁移到全新场景中的自有角色，再接入同一套 4K 流程。

---

<a id="quick-install"></a>
## 60 秒安装（复制给你的 AI 智能体）

无需手动找节点、改 JSON 或猜测模型目录。把下面的提示词直接粘贴到 **Claude Code**、**Cursor**、**Codex** 或 **Antigravity**：

```text
请从 https://github.com/vampierk/flichara-motion-transfer 安装并启用智能体技能 `flichara-motion-transfer`。
安装完成后，请立即按 SKILL.md 中的第一阶段操作，运行 `python3 scripts/check_env.py`，检查我的电脑和 ComfyUI 环境，列出已就绪和缺失的项目。安装缺失的节点或模型前请先征得我的同意，全部就绪后请引导我完成首次试跑。
```

### 手动安装（可选）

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
## 工作原理（适配 16 GB 显存的四阶段 4K 架构）

<p align="center">
  <img src="docs/images/02_architecture_vertical_zh.png" alt="MiniMax H3 四阶段 4K48 架构" width="680" />
</p>

各阶段分工明确。**阶段 1 始终会暂停，等待人工审片**，以免在效果不佳的种子上浪费 1088p 或 4K 的 GPU 算力：

| 阶段与分辨率 | 工作流 | 核心配置 | 用途 |
| :--- | :--- | :--- | :--- |
| **1 · 首轮生成**<br>`1088×608` · `608×1088` | [01_ref2va](workflows/01_ref2va_first_pass.json)<br>[05_addguide](workflows/05_addguide_motion_transfer.json) | 10Eros PRISM2 (int8HQ) · LCM 6 步 · 保存原生 Latent 检查点 | 约 100 秒生成预览，放大前先确认构图、表演和脸部一致性 |
| **2 · 3D 潜空间放大**<br>`1920×1088` · `1088×1920` | [02_latent_3d](workflows/02_latent_upscale_3d.json) | 3D Latent Upscaler (fp16) · `honor_dimensions_exp` | 直接在 3D 潜空间提高分辨率，避免像素插值带来的模糊 |
| **3A · 分块高清二次处理**<br>`1920×1088` · `1088×1920` | [03a_hd_save](workflows/03a_hd_second_pass_save.json) | SolAttn (int8) + LowVRAM(8) + ChunkFFN(8) · 85/17 时间窗 · 整帧无接缝 · 3 步 `denoise=0.30` | 16 GB 显存恢复哑光肌肤毛孔、睫毛与织物纹理，先存潜变量不解码 |
| **3B · 独立 1088p 解码**<br>`1920×1088` · `1088×1920` | [03b_decode](workflows/03b_hd_second_pass_decode.json) | 先调用 `POST /free` 释放约 35 GB 内存，再执行 `VAEDecodeTiled`（`temporal_size=16`） | 避免 32–52 GB 内存机器在 1088p VAE 解码时发生 OOM 崩溃 |
| **4 · 输出 4K48**<br>`3840×2176` · `2176×3840` | [04_relayvsr](workflows/04_relayvsr_4k.json) | RelayVSR ×2（`detail=0.1`）+ 可选 RIFE 4.26 2 倍补帧（`24→48fps`） | 输出清晰自然的 4K48 成片，避免过度锐化带来的塑料感 |

### 如何保持角色一致（防漂移规则）

1. **四视图参考板与项目画幅一致**：H3 会裁切宽高比不匹配的参考图。`16:9` 项目须使用 `16:9` 的四视图参考板，在中性灰背景上呈现正面、侧面、背面和脸部特写，确保转身和特写时还是同一张脸。
2. **统一环境光与真实哑光肤质**：提示词模板统一场景光线，并使用 `Natural matte skin with fine real texture, no oily shine`。
3. **严格遵守禁用词清单**：避免美颜用语（`glow`、`porcelain`、`dewy`、`beauty filter` 会让人脸显得油亮、有塑料感）和摄影棚器材名称（`softbox`、`reflector`、`light stand` 会让 H3 把器材直接画进场景）。
4. **明确画内人数**：每个 `[Shot]` 都用 `Only one person is in frame` 或 `exactly two people in frame` 锁定人数。只用视线方向交代画外人物，防止其意外入画。

### 实际输出对照：608p 首轮生成与 RelayVSR 4K 输出

![608p 与 4K 画质对比](docs/images/04_quality_comparison_4k.png)

---

## AddGuide 动作迁移（换人换景）

除了纯参考生成（Ref2VA），本技能还提供用于实际制作的 **AddGuide 动作迁移**流程（`workflows/05_addguide_motion_transfer.json`），可将任意源视频的动作编排、手指动作、手腕角度和取景准确迁移到**全新场景**中的**自有角色**：

- **三张参考图（`MiniMaxH3ReferenceToVideo`）**：
  1. `<Picture 1>` **角色四视图**：锁定服装纹理、身体比例和侧面、背面的一致性。
  2. `<Picture 2>` **目标场景空镜**：提供新环境及环境光，干净地替换原本杂乱的背景。
  3. `<Picture 3>` **角色脸部特写**：准确锁定五官比例。
- **头部遮罩动作引导（`MiniMaxH3AddGuide`）**：从第 0 帧接入带头部遮罩的 `24 fps` 源视频（帧数对齐到 `17n+5`），隔离原人物五官，同时保留手部和肩部动作及节奏。使用 `minimax_h3_motion_transfer_v1.0_ref2va.safetensors` + `10Eros PRISM2`（LCM 6 步）。
- **直接升级到 4K48**：阶段 1 动作通过审片后，使用 `--stage hd4k` 复用已保存的潜变量检查点，继续执行同一套 **3D 潜空间放大至 1088p → 16 GB 显存分块二次处理 → RIFE 4.26 + RelayVSR 4K48** 流程。

### 全宽 16:9 演示：输入参考 · 原视频 · Flichara 4K48 输出

https://github.com/user-attachments/assets/de503609-e2fe-4cb8-84e9-a32ff26fd568

*左：Flichara 角色四视图和目标场景空镜 · 中：原始视频 · 右：经 AddGuide 换人换景并输出为 4K48，手指动作、手腕转动和节拍均与原片对齐。*

---

## 用 Flichara AI 准备一致的角色资产

Ref2VA 和动作迁移能否保持角色一致，最取决于**角色参考板的质量和覆盖角度**。我们专为本地 AI 视频制作打造了上游角色资产工作室 **[Flichara AI](https://flichara.com)**：

### 1. 角色合成工作室（`flichara.com/studio`）
上传脸部参考图，再选择或上传服装，即可生成中性灰背景的干净**脸部特写 + 全身三视图**，直接用于 MiniMax H3：

![Flichara AI 角色合成工作室](docs/images/flichara_studio_compose.png)

### 2. 单图转四视图（`flichara.com/reference-sheet`）
上传任意单张肖像或半身照，即可自动扩展成匹配的 **2K、3:2 四视图**（正脸特写及正、侧、背面全身图），保持脸部身份与身体比例一致：

![Flichara AI 单图转四视图](docs/images/flichara_single_to_4view.png)

### 3. 精选服装库、体型与体重调节及 MCP 自动化
可在**近 1,000 套精选服装**中换装，为同一张脸调节 **6 种体型 × 4 个体重档（`45 / 52 / 58 / 66 kg`）**，浏览 **768 个姿势控制人偶**，也可将 **Flichara MCP** 直接接入 Claude Code、Cursor 或 Codex，自动批量生成资产：

![Flichara AI 服装库](docs/images/flichara_outfit_library.png)

### 4. 配套 MCP 插件（`flichara-marketplace`）——智能生图分流不中断
如果你的 AI 智能体**没有自带生图工具**，或者你想在生图环节自由选择用 **Flichara MCP** 还是 **Agent 自带生图工具**，可直接安装我们的官方配套插件 [**`vampierk/flichara-marketplace`**](https://github.com/vampierk/flichara-marketplace)（远程 HTTP MCP：`https://flichara.com/mcp`，零本地依赖）：

```bash
# Codex
codex plugin marketplace add https://github.com/vampierk/flichara-marketplace.git --ref main
codex plugin add flichara@flichara

# Claude Code
/plugin marketplace add vampierk/flichara-marketplace
/plugin install flichara@flichara
```

- **Agent 无自带生图工具时**：`SKILL.md` 会自动引导启动并接入 `flichara` MCP 插件（或打开 `flichara.com` 网页端），确保工作流绝不中断。
- **Agent 有自带生图工具时**：每次需要生成角色四视图、换装或场景空镜前，都会先弹出选项让你决定用 **Flichara MCP**、**Agent 自带生图工具**，还是使用本地图片。
- **计费说明**：Flichara MCP 仅支持付费积分模型（`GPT Image 2.6` / `Seedream 5.0 Pro`，生成失败自动全额退还积分），不支持免费模型；如需体验免费模型或姿势/体重白模调节，可直接调用 `open_charaforge` 前往 [flichara.com](https://flichara.com) 网页工作台。

---

## 输出文件一览

运行 `scripts/run_pipeline.py` 后，所有产物都会归档到 `--out` 指定的目录：

```text
my_shot_output/
├── 01_first_1088x608.mp4          # Stage 1 fast preview (review before upscaling!)
├── 02_latent_1920x1088.mp4        # Stage 2 3D latent upscale decode
├── 03_second_1920x1088.mp4        # Stage 3B 1088p chunked low-noise second pass
├── 04_final_4K.mp4                # Stage 4 RelayVSR x2 4K final delivery
└── pipeline_state.json            # Saved latent checkpoint names & SHA256 hashes
```

**Ref2VA 六段式提示词**示例（`examples/sample_prompt_tokyo_16x9.txt`）：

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

## 如何按需定制工作流

内容均采用普通 Markdown、JSON 和仅使用标准库的 Python。修改任一层，智能体即可使用最新配置：

| 层级 | 可编辑文件 | 可调整内容 |
| :--- | :--- | :--- |
| **提示词规则** | `templates/ref2va-prompt-template.md`<br>`templates/addguide-prompt-template.md` | 视觉风格前缀、光线规则、镜头术语、禁用词、对白格式 |
| **工作流参数** | `workflows/*.json` | 默认种子、步数、时间窗口（`85/17`）、二次处理降噪强度 `denoise`（`0.30`）、RelayVSR 细节参数 `detail`（`0.1`） |
| **模型与节点清单** | `scripts/check_env.py`<br>`scripts/install_missing.py` | 更换基础检查点、添加自定义 LoRA（例如适合激烈打斗或大量水体的 20 步 V2 Hybrid），或锁定指定的 Hugging Face 仓库 |
| **智能体行为** | `SKILL.md` | 人工审核环节、自动准备资产的指令、Flichara MCP 接入步骤 |

### 四种常见改法
1. **切换为 9:16 竖屏短剧**：给 `scripts/run_pipeline.py` 传入 `--aspect 9:16`，阶段 1 自动切换为 `608×1088`，阶段 2/3 为 `1088×1920`，阶段 4 为 `2176×3840`。
2. **激烈动作、打斗或雨景**：把 `workflows/01_ref2va_first_pass.json` 中的阶段 1 模型换成 Singularity V2 Hybrid + Turbo 20 步，让水滴和快速武打动作更清晰。
3. **用 RIFE 补帧至 48 fps，避免硬切重影**：在阶段 4 的 RelayVSR 处理前，按硬切帧号拆分镜头，逐镜使用 `RIFE 4.26` 进行 2 倍补帧，避免切点产生混合重影帧。
4. **用 Flichara MCP 批量生成资产**：将 [Flichara AI](https://flichara.com) MCP 接入智能体，让它调用 `run_pipeline.py` 前自动生成角色四视图和服装变体。

---

<a id="supported-platforms"></a>
## 支持的平台、硬件档位与所需模型

### 支持的平台
| 操作系统 | 本地 NVIDIA GPU | 远程 ComfyUI（`--comfy-url`） | 使用说明 |
| :--- | :---: | :---: | :--- |
| **Windows 10/11** | ✅ 完整支持 | ✅ 支持 | **将模型存放在 NVMe SSD 上**：19.3 GB 检查点在 NVMe 上加载耗时 `~17s`，机械硬盘上耗时 `~115s` |
| **Linux / Colab / 云端** | ✅ 完整支持 | ✅ 支持 | 已在 NVIDIA L4（24 GB）、A100、RTX 4090 和 5070 Ti 上验证 |
| **macOS (Apple Silicon)** | — | ✅ 完整支持 | 在本地运行智能体，通过 SSH 隧道把 GPU 任务发送到 Windows、Linux 或 Colab |

<a id="hardware-tiers"></a>
### 硬件档位
| 显存档位 | 推荐配置 | 可运行内容 |
| :--- | :--- | :--- |
| **24 GB 及以上显存**（`3090 / 4090 / 5090 / L4 / A100`） | 高速完整流程 | 流畅运行全部 4 个阶段、AddGuide 动作迁移和 4K48 输出 |
| **16 GB 显存**（`4070 Ti Super / 5070 Ti`） | **16 GB 显存适配配置（默认）** | 通过 `SolAttn int8` + `LowVRAMAttention(8)` + `85/17` 时间分块及保存、解码分离运行全部 4 个阶段 |
| **低于 16 GB 显存**（`8G / 12G`） | 本地预览与云端混合 | 本地生成阶段 1 预览，用 `--comfy-url` 连接云端或 Colab GPU 处理 1088p/4K |

### 所需模型（合计约 46 GB，由 `install_missing.py` 自动安装）
| 目标目录与文件名 | 大小 | 用途 |
| :--- | :---: | :--- |
| `diffusion_models/`<br>`10Eros_Max_SingularityV2_PRISM2_PikaFlex_0.85_int8HQ.safetensors` | ~19.3 GB | H3 PRISM2 6 步音视频主模型 |
| `text_encoders/`<br>`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | ~15.0 GB | Qwen3VL-32B 多模态文本编码器 |
| `vae/`<br>`minimax_h3_video_vae_fp16.safetensors` | ~5.0 GB | MiniMax H3 视频 VAE |
| `vae/`<br>`minimax_h3_audio_vae_fp32.safetensors` | ~0.6 GB | MiniMax H3 音频 VAE |
| `latent_upscale_models/`<br>`minimax_h3_latent_upscaler_3d_fp16.safetensors` | ~0.7 GB | 3D 潜空间放大器（608p → 1088p） |
| `diffusion_models/`<br>`relayvsr_x2_lightx2v_int8_convrot.safetensors` | ~5.2 GB | RelayVSR 2 倍 4K 超分辨率 |
| `vae/`<br>`relayvsr_flash_vae_x2_fp32.safetensors` | ~0.13 GB | RelayVSR Flash VAE |
| `loras/` *（动作迁移）*<br>`minimax_h3_motion_transfer_v1.0_ref2va.safetensors` | ~0.6 GB | AddGuide 动作迁移 LoRA |

---

## 仓库结构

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

## 使用边界与实际取舍

- **模型权重单独下载**：约 46 GB 权重由 `scripts/install_missing.py` 在你确认后直接从 Hugging Face 上游仓库下载，支持 `--hf-mirror`。
- **1088p 解码依赖系统内存**：在配备 32–52 GB 内存的机器上，用 `--cache-none` 启动 ComfyUI，并始终采用 `03a`（保存潜变量）→ `/free` → `03b`（独立解码）流程，确保在 1088p VAE 解码前卸载占用约 35 GB 内存的扩散模型和 CLIP 模型。
- **强烈推荐 NVMe SSD**：将 19.3 GB 检查点放在机械硬盘上，每次加载会多耗时约 100 秒。移到 NVMe SSD 后，加载时间约为 17 秒。
- **安全设计**：不会删除用户文件或覆盖已下载的模型，任务正常进入队列，正在运行的其他 ComfyUI 任务可照常执行。

---

<a id="license"></a>
## 许可证

工作流配置、脚本和文档采用 **MIT 许可证**发布。第三方模型权重（MiniMax H3、10Eros PRISM2、Latent Upscaler 3D、RelayVSR、RIFE）各自适用 Hugging Face 上游仓库中的许可证。

---

<div align="center">

## 为保持角色一致的 AI 视频制作而打造

### **[Flichara AI · flichara.com](https://flichara.com)**

**角色四视图 · 1,000 多套一键换装服饰 · 6 种体型 × 4 个体重档 · 768 个姿势人偶 · MCP 自动化**

`#MiniMaxH3` · `#ComfyUI` · `#MotionTransfer` · `#AIShortDrama` · `#AgentSkill` · `#MCP` · `#FlicharaAI`

<sub>如果这套工作流帮你省下了排查 ComfyUI 问题的时间，欢迎给仓库点个 Star ⭐️</sub>

</div>
