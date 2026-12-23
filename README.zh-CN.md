<div align="center">

# Flichara Motion Transfer · MiniMax H3 4K 智能体技能

**把任意 AI 编程智能体变成你的本地 MiniMax H3 4K 视频与动作迁移工作室，16 GB 显存也能运行**

可安装的智能体技能 · 自动环境自检与模型配置 · 四阶段 1088p/4K 流程 · AddGuide 换人换景动作迁移

[![Platform](https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-2563EB?style=flat-square)](#supported-platforms)
[![VRAM](https://img.shields.io/badge/VRAM-16GB%20%7C%2024GB%2B-10B981?style=flat-square)](#hardware-tiers)
[![Pipeline](https://img.shields.io/badge/Pipeline-4%20Stages%20%C2%B7%201088p%20%E2%86%92%204K48-0F172A?style=flat-square)](#how-it-works)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-7C3AED?style=flat-square)](#quick-install)
[![License](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)](#license)

![Flichara MiniMax H3 4K 工作流程](docs/images/01_hero_pipeline_zh.png)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

[中文图文教程](docs/使用教程_图文版.md) · [Flichara AI 工作室](https://flichara.com) · [工作流 JSON](workflows/) · [提示词模板](templates/)

> **显卡配置不够 / 没有 16G 显存？** 不用硬扛本地部署，直接前往 [**Flichara AI**](https://flichara.com) 云端跑 **MiniMax H3**：`MiniMax H3 Turbo 480P · 4 秒` **慢速免费体验（不限每日次数）**，付费低至 **¥0.069/秒**，`GPT Image 2.6（慢速）1K` 免费无限排队生图 → [查看完整亮点与价格](#flichara-studio)

</div>

## v3.0 · 实测三档模式 + 不遮脸/光影/口型硬规范

| 方案档位 | RTX 5070 Ti → 4K48 | 画质与链路 |
|---|---|---|
| **推荐定版 · 不遮脸全能** `recommended` | **12m05s · 2.35×** (vs FP16) | ComfyUI · `MiniMaxH3AddGuide` 4 步 + `motion_transfer LoRA` + `SageAttention` → 3D 放大 → 去 `<Video 1>` `INT8` 二采 → `RIFE v4.26` 48fps → `Tela` 原生 4K48 (`RelayVSR ×2`) → sRGB 无损封装。**不遮脸 1:1 复刻微表情且稳锁新脸** |
| **原版原汁原味 · 极致肤质** `original` | 28m19s (FP16) / 26m56s (INT8) | 纯 ComfyUI · `Ref2VA` FP16 → 3D 放大 → 带参考视频二采 → `RIFE` 48fps → `RelayVSR ×2`。100% 保留原版 FP16 皮肤毛孔与肤色，无需 Tela 或 CodecOPSD |
| **极速版 · Tela 稀疏** `fast` | **8m43s · 3.25×** (vs FP16) | `Tela` (`Spark` 稀疏 + `CodecOPSD` 剪枝) → ComfyUI 3D 放大 → [INT8 ConvRot VAE](workflows/03a_hd_second_pass_save_fast.json) → `RIFE` 48fps → `Tela` 4K48。速度最快，极近景特写肤质略偏柔 |

### v3.0 新增实战提示词三大铁律（已内置进 `SKILL.md`）
1. **不遮脸 + `Subject:` 锁脸**：遮脸会丢失原视频微表情；想 1:1 复刻原片表情请**不要遮脸**，一采只跑 4 步、二采彻底去掉 `<Video 1>`，并在提示词写清 `Subject:`（脸型、发型/刘海、饰品、服装）+ `the original person's face from the reference video must not appear.`。
2. **光影对齐法则**：想还原原片光影，**不要重生成或替换背景图**；实测背景图光影权重最大，换背景后光影会跟着新背景走，单靠提示词基本无法拉回原片光影。
3. **音频锁口型法则**：需要口型与原片严丝合缝，**推荐一采带入原视频音频**；只有在明确想改台词/做闭唇静音表演时，才关闭音频参考输入。

<a id="flichara-studio"></a>
## ☁️ 显卡配置不够？直接用 Flichara AI 云端跑 MiniMax H3（超低价 + 真免费体验）

> **官网直达：[https://flichara.com](https://flichara.com)** ｜ **MCP 智能体接入：[https://flichara.com/mcp](https://flichara.com/mcp)** ｜ **支持 7 种语言**（简/繁/英/法/日/韩/阿，支持 RTL）

如果你手头没有 **16G 显存显卡**、不想折腾 46 GB 模型下载与 ComfyUI 节点报错，或者想先在云端把角色四视图母版做好再喂给本地 H3，**Flichara AI** 把 **MiniMax H3 生视频、1:1 动作迁移、角色一致性合成台与 35 款主流模型**打包进了一个零门槛工作台：

- **免费体验**：`MiniMax H3 Turbo 480P · 4 秒` 慢速免费生成（不限每日次数）、`GPT Image 2.6（慢速）1K` 免费无限排队生图、新注册即送 **20 永久积分**（无需绑卡）。
- **超低单价**：至尊年付 `MiniMax H3 Turbo 480P` 低至 **¥0.069/秒**、`768P` 低至 **¥0.17/秒**；云端动作迁移 `480P` 3 积分/秒、`768P` 6 积分/秒、`1080P` 二采 9 积分/秒（一键 **60fps 补帧仅 5 积分**）；角色四视图 2K 低至 **10 积分/张**。
- **套餐价格**：新手试用包仅 **$3 / 200 积分**（一次性不自动续费）；年付会员低至 **$8/月**（专业版 1,000 积分）、**$16/月**（旗舰版 2,500 积分 + `H3 Turbo` 无限慢速）、**$24/月**（至尊版 5,000 积分 + **`H3 & H3 Turbo` 双无限慢速**），失败自动全额退分。

![Flichara AI 首页实拍](docs/images/flichara/01-home.png)

### 为什么推荐配置不高的小伙伴直接用 Flichara？

| 核心优势 | 你能直接用到什么 |
| :--- | :--- |
| **真免费 · 零门槛体验** | 网页端 **`MiniMax H3 Turbo` 480P · 4 秒慢速免费体验**（不限每日次数，提交前完成人机验证即可）；**`GPT Image 2.6（慢速）` 1K 免费无限排队生图**（2K 仅 10 积分）；新注册登录即送 **20 永久积分**（无需绑卡） |
| **MiniMax H3 极致低价** | 至尊年付下 1 积分低至 **¥0.035**：`MiniMax H3 Turbo 480P` 低至 **¥0.069/秒**，`768P` 低至 **¥0.17/秒**；新手试用包仅 **$3 / 200 积分**（一次性不自动续费）；旗舰版 `$16/月` 享 `H3 Turbo` 无限慢速，至尊版 `$24/月` 享 **`H3 & H3 Turbo` 双无限慢速**（年付最高省 40%） |
| **1:1 云端动作迁移 & 后处理** | 极简三槽位（角色图 + 动作视频 ≤15s + 可选背景图）：`480P`（3 积分/秒）/ `768P`（6 积分/秒）先预览，满意再升 **`1080P`（9 积分/秒）二采精修**，支持 **5 积分一键 60fps RIFE 补帧**；任务失败**自动全额退分**，付费享完整商业授权与无水印高清下载 |
| **35 款主流模型一站切换** | 无需分别注册充值多家平台，在一个工作台自由切换 **16 款图片模型 + 18 款视频模型 + 1 款动作迁移模型**：覆盖 `MiniMax H3 / Turbo / Max`、`Meta Muse Video 2 & Muse Image 2`、`Sand.ai MAGI-2`、`Wan 4.0 (HappyWan)`（最长 45 秒原生有声）、`Seedream 5.5` / `Seedance 2.6`、`Google Veo 3.1` / `Nano Banana 3`（最高 8K）、`Kling 4.0`、`Grok Imagine 2.0` |
| **全链路角色一致性 + 五大资产库** | 打通「人像工坊 → 角色合成台 → 单图转三/四视图母版 → 控姿生图 → 动作迁移 / 多图参考视频」闭环（母版图也可直接下载喂给本地 H3 零串脸）；内置 **1,449 套男女装穿搭**、**779 组动作姿势（1,439 张单图，含素体与 Depth 深度图）**、**人像库**、**41 款发型**、**10 款妆容** |
| **Remote MCP v3.0 & MCP Apps** | 通过标准 OAuth 远程 MCP 与内置 Skill，两行指令接入 **Codex、Claude Code、Cursor、Antigravity、OpenClaw、Hermes、WorkBuddy**；内置 **12 个远程工具**、预签名直传与交互式媒体预览/动作迁移窗口（注：免费生图/视频仅限网页端，MCP 为付费通道且失败全额退分） |

### 核心界面实拍

| 角色四视图延展实拍（正背身 + 大头，一键去角色迁移） | 免费 AI 视频生成器（MiniMax H3 Turbo 480P · 4s 免费 + 动作迁移） |
| :---: | :---: |
| ![Flichara 角色四视图延展实拍（12 组动漫与写实正背身+大头母版）](docs/images/flichara/02-turnaround-results.jpg) | ![Flichara 免费 AI 视频生成器（MiniMax H3 Turbo 480P 4s 免费体验与动作迁移入口）](docs/images/flichara/04-free-video-generator.jpg) |

<details>
<summary><b>点击展开更多工作台、五大资产库与 MCP 插件生态实拍图（6 张）</b></summary>

| 角色合成台（锁定五官 + 换装 + 身材/体重） | 单图转三/四视图母版（直喂本地 H3） |
| :---: | :---: |
| ![Flichara 角色合成台](docs/images/flichara/05-character-studio.png) | ![Flichara 单图转角色三/四视图](docs/images/flichara/06-reference-sheet.png) |
| **AI 生图工作台（16 款模型 · 1K 免费无限）** | **服装穿搭库（1,449 套男女装全场景分类）** |
| ![Flichara AI 生图工作台](docs/images/flichara/03-image-studio.png) | ![Flichara 服装穿搭库](docs/images/flichara/07-costumes-library.png) |
| **动作姿势库（779 组素体与 Depth 深度图）** | **Remote MCP v3.0 & Plugin 接入页** |
| ![Flichara 动作姿势库](docs/images/flichara/08-poses-library.png) | ![Flichara Remote MCP 与 Plugin 接入页](docs/images/flichara/09-mcp-plugin.png) |

</details>

> 角色合成 / 四视图等创作工具支持双档 2K 方案：`GPT Image 2.6（慢速）` 2K 仅 **10 积分**，直出 2K **22 积分**（失败自动退分）。定价与模型列表采集自 2026-12-24 线上环境（`https://flichara.com`）。

---

<a id="quick-install"></a>
### 一句话发给你的 Agent 一键安装

**推荐定版（12m05s · 不遮脸全能）**

```text
请从 https://github.com/vampierk/flichara-motion-transfer 加载 SKILL.md，自检我的 ComfyUI 环境并一键配置推荐定版工作流（AddGuide 4 步 + SageAttention + 去参考视频 INT8 二采 + Tela 4K48）。
```

**original / fast / recommended 三档自选**

```text
请从 https://github.com/vampierk/flichara-motion-transfer 加载 SKILL.md，自动检测环境后让我在 recommended、original 和 fast 中选择，再自动完成节点与模型配置。
```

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
| **1 · 首轮生成**<br>`1088×608` · `608×1088` | [01_ref2va](workflows/01_ref2va_first_pass.json) | 10Eros PRISM2 (int8HQ) · LCM 6 步 · 保存原生 Latent 检查点 | 约 100 秒生成预览，放大前先确认构图、表演和脸部一致性 |
| **2 · 3D 潜空间放大**<br>`1920×1088` · `1088×1920` | [02_latent_3d](workflows/02_latent_upscale_3d.json) | 3D Latent Upscaler (fp16) · `honor_dimensions_exp` | 直接在 3D 潜空间提高分辨率，避免像素插值带来的模糊 |
| **3A · 分块高清二次处理**<br>`1920×1088` · `1088×1920` | [03a_hd_save](workflows/03a_hd_second_pass_save.json) | SolAttn (int8) + LowVRAM(8) + ChunkFFN(8) · `full_clip_safe` 时间窗 · 整帧无接缝 · 3 步 `denoise=0.30` | 16 GB 显存恢复哑光肌肤毛孔、睫毛与织物纹理，先存潜变量不解码 |
| **3B · 独立 1088p 解码**<br>`1920×1088` · `1088×1920` | [03b_decode](workflows/03b_hd_second_pass_decode.json) | 先调用 `POST /free` 释放约 35 GB 内存，再执行 `VAEDecodeTiled`（`temporal_size=16`） | 避免 32–52 GB 内存机器在 1088p VAE 解码时发生 OOM 崩溃 |
| **4 · 输出 4K48**<br>`3840×2176` · `2176×3840` | [04_relayvsr](workflows/04_relayvsr_4k.json) | RIFE 4.26 ×2 (24 → 48 fps) → RelayVSR ×2 (`detail=0.1`) | 输出清晰自然的 4K48 成片，避免过度锐化带来的塑料感 |

### 如何保持角色一致（防漂移规则）

1. **四视图参考板与项目画幅一致**：H3 会裁切宽高比不匹配的参考图。`16:9` 项目须使用 `16:9` 的四视图参考板，在中性灰背景上呈现正面、侧面、背面和脸部特写，确保转身和特写时还是同一张脸。
2. **统一环境光与真实哑光肤质**：提示词模板统一场景光线，并使用 `Natural matte skin with fine real texture, no oily shine`。
3. **严格遵守禁用词清单**：避免美颜用语（`glow`、`porcelain`、`dewy`、`beauty filter` 会让人脸显得油亮、有塑料感）和摄影棚器材名称（`softbox`、`reflector`、`light stand` 会让 H3 把器材直接画进场景）。
4. **明确画内人数**：每个 `[Shot]` 都用 `Only one person is in frame` 或 `exactly two people in frame` 锁定人数。只用视线方向交代画外人物，防止其意外入画。

### 实际输出对照：608p 首轮生成与 RelayVSR 4K 输出

![608p 与 4K 画质对比](docs/images/04_quality_comparison_4k.png)

---

## AddGuide 动作迁移（默认不遮脸 · 可选换景）

除了纯参考生成（Ref2VA），本技能还提供经过实测验证的 **AddGuide 动作迁移**流程（`workflows/05_addguide_motion_transfer.json`），可将任意源视频的动作编排、眼神微表情、手势和运镜迁移到自有角色：

- **`MiniMaxH3ReferenceToVideo`（1 张必填 + 1 张可选）**
  1. `<Picture 1>` **角色三/四视图（必填）**：锁死五官、发型、饰品、身形与服装一致性（切勿单独裁切接入 `face.png`）。
  2. `<Picture 2>` **目标场景空镜（可选）**：**想保留原视频场景与光影时不要传**；上传新空镜图时，人物光影会跟着新背景走。
- **默认不遮脸引导（`MiniMaxH3AddGuide`）**：从第 0 帧接入 `24 fps` 原视频（帧数对齐 `17n+5`），配合 `minimax_h3_motion_transfer_v1.0_ref2va.safetensors`（提示词开头必带 `motion_transfer:` + 完整 **`Subject:`** 描述）+ `10Eros PRISM2` · **`lcm` 4 步** + `MiniMaxH3MemoryEfficientSageAttentionPatch`（`SageAttention`），在二采阶段**彻底去掉 `<Video 1>`**，实现不遮脸也能 1:1 复刻微表情且稳锁新脸。*（仅在大跨度换全新场景或极端大侧脸仍串脸时，回退为**紧凑高斯羽化软边圆遮头** `r ≈ 0.52 × max(bw, bh)`、`sigma ≈ 18`。）*
- **音频锁口型**：需要口型与原片严丝合缝时一采带入原视频音频；只想改台词、静音闭唇或避免 BGM 人声乱动嘴时关闭音频参考，成片用 `ffmpeg` 无损回封原音轨。
- **直接升级到 4K48**：一采审片通过后，执行 `--stage hd4k` 复用潜变量检查点，继续走 **3D 潜空间放大 → 去 `<Video 1>` INT8 二采 → `RIFE v4.26` 48fps → `Tela` 原生 `RelayVSR ×2` → `0.1s` 无损 sRGB 封装**。

### 全宽 16:9 演示：输入参考 · 原视频 · Flichara 4K48 输出

https://github.com/user-attachments/assets/de503609-e2fe-4cb8-84e9-a32ff26fd568

*左：Flichara 角色四视图和目标场景空镜 · 中：原始视频 · 右：经 AddGuide 换人换景并输出为 4K48，手指动作、手腕转动和节拍均与原片对齐。*

---

## 需要云端算力或角色四视图母版？

不想在本地折腾显存与模型配置，直接访问 [**Flichara AI (`flichara.com`)**](#flichara-studio) —— 支持 **MiniMax H3 Turbo 480P · 4 秒免费体验**、低至 **¥0.069/秒** 超低价视频生成、35 款主流模型一站切换，以及开箱即用的角色合成台与五大资产库。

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

### 三种常见改法
1. **切换画幅（9:16 竖屏 / 4:3 横屏）**：给 `scripts/run_pipeline.py` 传入 `--aspect 9:16`（`608×1088 → 1088×1920 → 2176×3840`）或 `--aspect 4:3`（`896×672 → 1664×1248 → 3328×2496`）。
2. **激烈动作、打斗或雨景**：把 `workflows/01_ref2va_first_pass.json` 中的阶段 1 模型换成 Singularity V2 Hybrid + Turbo 20 步，让水滴和快速武打动作更清晰。
3. **用 RIFE 补帧至 48 fps，避免硬切重影**：在阶段 4 的 RelayVSR 处理前，按硬切帧号拆分镜头，逐镜使用 `RIFE 4.26` 进行 2 倍补帧，避免切点产生混合重影帧。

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
| **16 GB 显存**（`4070 Ti Super / 5070 Ti`） | **16 GB 显存适配配置（默认）** | 通过 `SolAttn int8` + `LowVRAMAttention(8)` + `full_clip_safe` 时间分块及保存、解码分离运行全部 4 个阶段 |
| **低于 16 GB 显存**（`8G / 12G`） | 本地预览与云端混合 | 本地生成阶段 1 预览，用 `--comfy-url` 连接云端或 Colab GPU 处理 1088p/4K |

### 新增引擎、自定义节点与 LoRA 清单（三档依赖对照）

| 组件类型 | 名称 / 节点 / 环境变量 | 适用档位 | 核心作用与说明 |
| :--- | :--- | :---: | :--- |
| **外部推理与超分引擎** | **`Tela`**（设 `TELA_BIN` 或加入 `PATH`） | `recommended` / `fast` | 纯 C++ MiniMax H3 推理与原生 `RelayVSR ×2` 4K48 超分引擎。`recommended` 仅用它做最后的 4K48 超分；`fast` 同时用它做一采与超分（运行前请先关闭 ComfyUI 释放显存） |
| **外部剪枝加速模块** | **`CodecOPSD`**（设 `CODECOPSD_PATH`） | 仅 **`fast`** | 在 `Tela` 一采中剪枝冗余参考视频 token（配合 `Spark` 稀疏注意力将 9.42s 一采压至约 `2m13s`）；`recommended` 与 `original` **不需要** |
| **自定义节点包** | **`comfyui-minimax-h3-audio-T8`**<br>含 `MiniMaxH3AudioConditioningT8` / `MiniMaxH3AddGuide` / `MiniMaxH3MemoryEfficientSageAttentionPatch` / `NativeLatentCheckpoint` / `LearnedLatentUpscale` / `ChunkedTwoPassUpscale` | 全档位 | 提供 H3 音视频条件、原生潜变量断点保存/加载、3D 潜空间放大、16G 安全分块二采、动作引导与 SageAttention 加速补丁（需 Python 安装兼容的 `sageattention`） |
| **自定义节点包** | **`ComfyUI-SolAttn_triton`**（`SolAttnPatch`） | 全档位 | 16G 显存稀疏量化注意力补丁，配合 `LowVRAMAttention(8)` 与 `ChunkFeedForward(8)` 防止 1088p 二采爆显存 |
| **ComfyUI 内核节点** | **`FrameInterpolationModelLoader` + `FrameInterpolate`** / **`RelayVSRConditioning` + `VSRDecode`** | 全档位 | 最新版 ComfyUI Core 自带：负责 `RIFE v4.26` 24→48fps 插帧与原版 `RelayVSR ×2` 超分 |
| **动作迁移 LoRA** | **`minimax_h3_motion_transfer_v1.0_ref2va.safetensors`**（~0.6 GB，`loras/`） | 全档位（动作迁移） | 驱动 `AddGuide` 精准复刻原片肢体/手势/微表情；**提示词开头必须带 `motion_transfer:` 才能激活**（默认 `strength=1.0`） |
| **加速视频 VAE** | **`minimax_h3_video_vae_int8_convrot.safetensors`**（~2.5 GB，`vae/`） | `recommended` / `fast` | 大幅提速 1088p 二采解码；肤色与极微纹理略区别于 `FP16 VAE`，需要绝对零色差可切回 `original` 档 |

### 所需模型（基础合计约 46 GB，由 `install_missing.py` 自动安装）
| 目标目录与文件名 | 大小 | 用途 |
| :--- | :---: | :--- |
| `diffusion_models/`<br>`10Eros_Max_SingularityV2_PRISM2_PikaFlex_0.85_int8HQ.safetensors` | ~19.3 GB | H3 PRISM2 4/6 步音视频主模型 |
| `text_encoders/`<br>`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | ~15.0 GB | Qwen3VL-32B 多模态文本编码器 |
| `vae/`<br>`minimax_h3_video_vae_fp16.safetensors` | ~5.0 GB | MiniMax H3 视频 VAE（`original` 默认） |
| `vae/` *（recommended / fast）*<br>`minimax_h3_video_vae_int8_convrot.safetensors` | ~2.5 GB | MiniMax H3 INT8 ConvRot 加速视频 VAE |
| `vae/`<br>`minimax_h3_audio_vae_fp32.safetensors` | ~0.6 GB | MiniMax H3 音频 VAE |
| `latent_upscale_models/`<br>`minimax_h3_latent_upscaler_3d_fp16.safetensors` | ~0.7 GB | 3D 潜空间放大器（608p → 1088p） |
| `diffusion_models/`<br>`relayvsr_x2_lightx2v_int8_convrot.safetensors` | ~5.2 GB | RelayVSR 2 倍 4K 超分辨率 |
| `vae/`<br>`relayvsr_flash_vae_x2_fp32.safetensors` | ~0.13 GB | RelayVSR Flash VAE |
| `loras/` *（动作迁移）*<br>`minimax_h3_motion_transfer_v1.0_ref2va.safetensors` | ~0.6 GB | AddGuide 动作迁移 LoRA（需 `motion_transfer:` 前缀） |
| `frame_interpolation/` *（补帧）*<br>`rife_v4.26.safetensors` | ~0.05 GB | RIFE v4.26 2× 补帧（24fps → 48fps） |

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
