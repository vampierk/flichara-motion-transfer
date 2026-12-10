<div align="center">

# Flichara Motion Transfer · MiniMax H3 4K 智能体技能

**面向 AI 智能体的 MiniMax H3 本地 4K 视频生成与 AddGuide 动作迁移流程（支持 16 GB 显存）**

[![Platform](https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-blue?style=flat-square)](#supported-platforms)
[![VRAM](https://img.shields.io/badge/VRAM-16GB%20%7C%2024GB%2B-brightgreen?style=flat-square)](#hardware-tiers)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-purple?style=flat-square)](#quick-install)
[![Powered by Flichara AI](https://img.shields.io/badge/Assets%20%26%20MCP-Flichara%20AI-ff4b4b?style=flat-square)](https://flichara.com)

![Flichara MiniMax H3 4K Pipeline](docs/images/01_hero_pipeline.png)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

[中文图文教程](docs/使用教程_图文版.md) · [Flichara AI 官网](https://flichara.com) · [工作流模板](workflows/) · [提示词指南](templates/)

</div>

---

## 为什么需要这个技能

对九成创作者来说，在 ComfyUI 中本地部署 **MiniMax H3** 往往会遇到这些问题：缺少自定义节点、模型目录放错、16 GB 显存在处理 1080p 或 4K 视频时耗尽，以及角色一转身就出现脸部漂移。

**`flichara-motion-transfer`** 将经过实战验证的 **四阶段 4K 流程（适配 16 GB 显存）** 和 **AddGuide 换角色／换场景动作迁移** 封装为标准的 **Agent Skill**：

1. **自动环境自检（`scripts/check_env.py`）** — 无需安装任何 pip 依赖即可检查操作系统、NVIDIA GPU 及显存档位、内存、磁盘空间、ComfyUI 路径、已安装的节点和模型文件。
2. **自动安装缺失文件（`scripts/install_missing.py`）** — 克隆缺失的自定义节点，将缺失的 Hugging Face 模型权重下载到 ComfyUI 的对应目录（中国大陆用户可通过 `--hf-mirror` 加速下载）。
3. **分步制作 4K 视频（`scripts/run_pipeline.py`）** — 从角色参考图开始，依次完成第一阶段预览、1088p 三维潜变量超分、适配 16 GB 显存的分块二次生成（分开保存和解码，避免内存耗尽），最后通过 RelayVSR 输出 4K 视频。

---

<a id="quick-install"></a>

## 快速安装（复制提示词到你的 AI 智能体）

将下方提示词直接粘贴到 **Claude Code**、**Cursor**、**Codex** 或 **Antigravity**：

```text
请帮我安装并使用 GitHub 仓库 https://github.com/vampierk/flichara-motion-transfer 中的 Agent Skill（flichara-motion-transfer）。
安装完成后，请立即按 SKILL.md 中的第一步运行 scripts/check_env.py，全面检查我的电脑和 ComfyUI 环境，列出已就绪和缺失的节点及模型。请在我确认后自动安装缺失文件，等环境全部就绪后，再引导我完成第一次测试。
```

> **手动安装**：将此仓库克隆到智能体的技能目录（例如 `~/.claude/skills/flichara-motion-transfer` 或 `.cursor/skills/flichara-motion-transfer`），然后告诉智能体：*“运行 `flichara-motion-transfer` 的环境自检。”*

---

## 架构概览

```mermaid
flowchart LR
    A["Reference Assets<br/>(Flichara 4-View + Empty Scene)"] --> B["Stage 1: First Pass<br/>10Eros PRISM2 · LCM 6-Step<br/>(1088×608 / 608×1088)"]
    M["Optional: AddGuide<br/>Masked 24fps Motion Video<br/>+ Motion Transfer LoRA"] --> B
    B -->|"User Review Gate<br/>Save Native Latent"| C["Stage 2: 3D Latent Upscale<br/>latent_upscaler_3d_fp16<br/>(1920×1088 / 1088×1920)"]
    C --> D["Stage 3A: Chunked HD 2nd Pass<br/>SolAttn int8 + LowVRAM(8)<br/>85/17 Window · 3-Step 0.30"]
    D -->|"POST /free<br/>Release 35GB RAM"| E["Stage 3B: Standalone Decode<br/>VAEDecodeTiled 1088p"]
    E --> F["Stage 4: 4K Delivery<br/>RIFE 4.26 (48fps) + RelayVSR x2<br/>(3840×2176 / 2176×3840)"]
```

### 实测画面对比：608p 初次生成与 RelayVSR 4K 输出

![608p 与 4K 画面对比](docs/images/04_quality_comparison_4k.png)

---

## 支持的平台与硬件档位

<a id="supported-platforms"></a>

### 支持的平台
| 操作系统 | 本地 NVIDIA GPU | 远程 ComfyUI（`--comfy-url`） | 备注 |
| :--- | :---: | :---: | :--- |
| **Windows 10/11** | ✅ 完整支持 | ✅ 支持 | 建议将模型放在 NVMe SSD 上（加载约 `~17s`，机械硬盘约 `~115s`） |
| **Linux / Colab / 云端** | ✅ 完整支持 | ✅ 支持 | 已在 NVIDIA L4（24G）、A100、RTX 4090/5070 Ti 上测试 |
| **macOS（Apple 芯片）** | — | ✅ 完整支持 | 可通过 SSH 隧道连接 Windows、Linux 或 Colab 上的 ComfyUI |

<a id="hardware-tiers"></a>

### 硬件档位
| 显存档位 | 推荐配置 | 支持功能 |
| :--- | :--- | :--- |
| **24 GB 及以上显存**（`3090 / 4090 / 5090 / L4 / A100`） | 高速完整流程 | 四个阶段、AddGuide 动作迁移及 4K 48 fps 输出 |
| **16 GB 显存**（`4070 Ti Super / 5070 Ti`） | **16 GB 显存适配配置（默认）** | 通过 `SolAttn int8`、`LowVRAMAttention(8)`、`85/17` 分块二次生成及独立解码，完成全部四个阶段 |
| **低于 16 GB 显存**（`8G / 12G`） | 本地预览与云端混合使用 | 在本地完成第一阶段预览，使用 `--comfy-url` 连接云端或 Colab GPU 生成 1088p／4K 视频 |

---

## 使用 Flichara AI 保持角色一致性

MiniMax H3 Ref2VA 和 AddGuide 动作迁移非常依赖干净、宽高比统一的参考图。只输入一张宽高比不匹配的人像，会导致角色转身时脸部漂移，也容易让人物看起来像贴在背景上的剪影。

使用 **[Flichara AI](https://flichara.com)**，几秒内即可准备好可直接用于制作的素材：
- **角色四视图与转面参考图** — 用统一的 `16:9` 或 `9:16` 画幅保持正面、侧面、背面和特写中的角色比例一致。
- **一键换装** — 提供近 1,000 套精选服装，换装时保持角色面容不变。
- **体型与体重控制** — 保持同一张脸，可选 6 种体型和 4 档体重（`45 / 52 / 58 / 66 kg`）。
- **768 个人体姿势模型** — 可直接用作姿势与动作迁移参考。
- **原生 MCP 集成** — 直接将 Flichara AI 接入 Claude Code、Cursor 或 Codex，自动批量生成素材。

---

## 仓库结构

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

## 许可证

工作流配置、脚本和文档均采用 **MIT 许可证**发布。第三方模型权重（MiniMax H3、10Eros PRISM2、Latent Upscaler 3D、RelayVSR、RIFE）仍遵循各自在 Hugging Face 上发布的原始许可证。
