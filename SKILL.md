---
name: flichara-motion-transfer
description: End-to-end MiniMax H3 local 4K video & AddGuide motion transfer workflow skill (v3.0). Automatically inspects the user's computer (Windows / Linux / macOS + remote ComfyUI), checks/installs ComfyUI custom nodes (T8, SolAttn, SageAttention), Tela/CodecOPSD engines, LoRA, and MiniMax H3 / RelayVSR models, and guides users through three verified profiles — recommended (12m05s unmasked AddGuide 4-step + SageAttention + no-ref INT8 2nd pass + Tela 4K48), original (28m19s pure ComfyUI FP16), and fast (8m43s Tela Spark + CodecOPSD).
---

# Flichara Motion Transfer & MiniMax H3 4K Studio · v3.0

## 一句话让 Agent 一键安装

> 请从 https://github.com/vampierk/flichara-motion-transfer 加载 SKILL.md，自动检测我的环境后让我在 `recommended`（推荐定版）、`original` 和 `fast` 中选择，再自动完成节点与模型配置。

用户已选档时沿用其选择；未选档时先自检，等用户选择后再下载或安装。安装请求不包含视频生成授权。

---

## Phase 1 · 自动环境自检（必执行第一步）

运行零依赖自检脚本（默认同时检测三档）：

```bash
python3 scripts/check_env.py --profile all
```

自定义目录或远程 GPU（如 macOS 通过 SSH 隧道连接 Windows/Linux/Colab ComfyUI）：
- `--comfy-dir /path/to/ComfyUI`
- `--comfy-url http://127.0.0.1:8188`
- `--profile recommended|original|fast|all`

### 自检报告必含项
1. **系统与硬件档位**：OS、GPU 型号、显存、系统内存、可用磁盘（完整模型 suite 需 `≥ 55 GB`）。
   - **≥ 24 GB VRAM**（RTX 3090 / 4090 / 5090 / L4 / A100）：全速运行三档全流程。
   - **16 GB VRAM**（RTX 4070 Ti Super / 5070 Ti）：通过 **16G 安全配置**（`SolAttn int8` + `LowVRAMAttention(8)` + `ChunkFeedForward(8)` + `full_clip_safe` + 保存/解码分离）稳定跑通全流程。
   - **< 16 GB VRAM**（8G / 12G）：建议仅本地跑 Stage 1 预览，或用 `--comfy-url` 接云端 GPU，或直接使用 [Flichara AI 云端工作台](https://flichara.com)。
2. **自定义节点清单**：
   - `comfyui-minimax-h3-audio-T8`（含 `MiniMaxH3AudioConditioningT8`、`MiniMaxH3NativeLatentCheckpointSaveT8Advanced`、`MiniMaxH3LearnedLatentUpscaleT8Advanced`、`MiniMaxH3ChunkedTwoPassUpscaleT8Advanced`、`MiniMaxH3AddGuide`、`MiniMaxH3MemoryEfficientSageAttentionPatch`；`AddGuide` 4 步加速另需 Python 环境安装 `sageattention`）
   - `ComfyUI-SolAttn_triton`（`SolAttnPatch`）
   - `ComfyUI Core`（最新内核，含 `FrameInterpolationModelLoader`、`FrameInterpolate`、`RelayVSRConditioning`、`VSRDecode`）
3. **外部加速引擎与环境变量（按档位要求）**：
   - **`Tela`（`TELA_BIN` 或加入 `PATH`）**：纯 C++ MiniMax H3 推理与原生 `RelayVSR ×2` 4K48 超分引擎。`recommended` 仅用 `Tela` 做最后的 4K48 超分；`fast` 同时用 `Tela` 做一采和 4K48 超分。
   - **`CodecOPSD`（`CODECOPSD_PATH` 指向已安装模块）**：仅 **`fast`** 档需要，在 `Tela` 一采中剪枝冗余参考视频 token；`recommended` 与 `original` 均**不需要**。
4. **核心模型与 LoRA 清单**：
   - `diffusion_models/10Eros_Max_SingularityV2_PRISM2_PikaFlex_0.85_int8HQ.safetensors`（~19.3 GB）
   - `text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`（~15.0 GB）
   - `vae/minimax_h3_video_vae_fp16.safetensors`（~5.0 GB，`original` 默认；其他档也可随时回退）
   - `vae/minimax_h3_video_vae_int8_convrot.safetensors`（~2.62 GB，`recommended` / `fast` 加速视频 VAE；肤色与极微纹理略区别于 FP16）
   - `vae/minimax_h3_audio_vae_fp32.safetensors`（~0.6 GB）
   - `latent_upscale_models/minimax_h3_latent_upscaler_3d_fp16.safetensors`（~0.7 GB）
   - `diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors`（~5.2 GB）
   - `vae/relayvsr_flash_vae_x2_fp32.safetensors`（~0.13 GB）
   - `loras/minimax_h3_motion_transfer_v1.0_ref2va.safetensors`（~0.6 GB，**动作迁移必装**，提示词开头必带 `motion_transfer:` 激活）
   - `loras/codecopsd_minimax_h3_ref2va.safetensors`（~2.44 GB，**仅 `fast` 档必装**，供 `Tela` 一采 CodecOPSD 剪枝加速使用）
   - `frame_interpolation/rife_v4.26.safetensors`（~0.05 GB，24fps → 48fps 插帧）
   - **总容量**：`original` 约 `46.6 GB`、`recommended` 约 `49.2 GB`、全三档配齐约 `51.6 GB`（`Tela` 通过 `COMFYUI_MODELS` 复用同一份 ComfyUI 模型目录，无需重复下载）。

---

## Phase 1.5 · 三档方案选择门（`recommended` vs `original` vs `fast`）

以下为 **RTX 5070 Ti 16GB** 同段 `9.42s` 竖屏视频出 **4K48** 的实测耗时（相对传统原版 FP16 `28m19s`）：

| 档位 | 4K48 耗时 | 引擎与节点链路 | 依赖差异 | 画质与适用场景 |
| :--- | :--- | :--- | :--- | :--- |
| **`recommended`（默认推荐）** | **12m05s · 2.35×** | ComfyUI `MiniMaxH3AddGuide` 4 步 + `motion_transfer LoRA` + `SageAttention` → 3D 放大 → **去 `<Video 1>`** `INT8 ConvRot VAE` 二采 → `RIFE v4.26` 48fps → **`Tela`** 原生 `RelayVSR ×2` → `0.1s` 无损 sRGB | 需 `Tela` + `INT8 ConvRot VAE` + `SageAttention`；**无需 `CodecOPSD`** | **不遮脸 1:1 复刻微表情且稳锁新脸**，画质追平 6 步 FP16，速度与肤质最佳甜点 |
| **`original`（纯 ComfyUI 原版）** | `28m19s` (FP16) / `26m56s` (INT8) | 纯 ComfyUI `Ref2VA` / `AddGuide` → 3D 放大 → 带参考视频二采（`FP16 VAE`）→ `RIFE` 48fps → ComfyUI `RelayVSR ×2` | 仅需 ComfyUI；**无需 `Tela` 或 `CodecOPSD`** | 100% 原版 FP16 肤色与毛孔细节，长期对比或绝对零色差需求时使用 |
| **`fast`（极速稀疏）** | **8m43s · 3.25×** | **`Tela`**（`Spark` 稀疏 + **`CodecOPSD`** 剪枝）一采 → ComfyUI 3D 放大 → **去 `<Video 1>`** `INT8 ConvRot VAE` 二采 → `RIFE` 48fps → **`Tela`** 原生 `RelayVSR ×2` → `0.1s` 无损 sRGB | 需 `Tela` + `CodecOPSD` + `INT8 ConvRot VAE` | 速度最快；极近景特写脸颊肤质略偏柔偏滑 |

> **色彩标注**：`recommended` 与 `fast` 的二采使用 `minimax_h3_video_vae_int8_convrot.safetensors`，皮肤色彩和极微纹理与原版 `FP16 VAE` 有细微区别；需要绝对零色差可随时切回 `original` 档。

---

## Phase 2 · 按所选档安装与复检

先汇报缺项与磁盘空间，经用户确认后执行对应命令（中国大陆用户可追加 `--hf-mirror`）：

```bash
python3 scripts/install_missing.py --profile recommended --comfy-dir "<COMFYUI_DIR>"
python3 scripts/install_missing.py --profile original --comfy-dir "<COMFYUI_DIR>"
python3 scripts/install_missing.py --profile fast --comfy-dir "<COMFYUI_DIR>"
```

安装完成后重启 ComfyUI，并用相同 `--profile` 与 `--comfy-dir` 复检。说明：
- **`Tela` 与 `CodecOPSD` 为独立引擎**，脚本只做路径探测与安装指引，不会强行覆盖已有二进制文件。
- **`INT8 ConvRot VAE`**（`models/vae/minimax_h3_video_vae_int8_convrot.safetensors`）若脚本未在仓库命中，按提示手动放置即可。
- **`AddGuide` 4 步加速**需要节点 `MiniMaxH3MemoryEfficientSageAttentionPatch`（`3140`）与兼容当前 PyTorch/CUDA 的 `sageattention`。

---

## v3.0 实战三大铁律（必读避坑）

1. **不遮脸 + `Subject:` 锁脸（核心机制）**：
   - 传统遮头会丢失原视频微表情与眼神；想 **1:1 复刻原片表情**请**默认不遮脸**直接喂 `24 fps` 原视频。
   - 锁脸靠三点组合：**一采只跑 `lcm` 4 步**（`1.0, 0.923077, 0.8, 0.571429, 0.0`）→ **二采彻底去掉 `<Video 1>`** → 提示词必写 `motion_transfer:` 前缀 + 完整 **`Subject:`**（脸型、发型/刘海、饰品、服装）+ `the original person's face from the reference video must not appear.`。
   - **仅在回退场景启用遮头**：只有在大跨度换全新背景或极端大侧脸仍串脸时，才启用**紧凑高斯羽化软边圆遮头**（只遮五官 `r ≈ 0.52 × max(bw, bh)`，`sigma ≈ 18`，不要糊死头发/耳朵/脖颈）+ `<Picture 2>` 空镜图。
2. **光影对齐法则**：
   - 想保留原片光影与色温，**不要重生成或上传 `<Picture 2>` 背景图**。实测背景图光影权重最大，一旦换背景，人物光影会跟着新背景走，单靠提示词基本无法拉回原片光影。
3. **音频锁口型法则**：
   - 需要口型与原片严丝合缝，**推荐一采带入原视频音频**；只有在明确想改台词、做闭唇静音表演，或参考视频 BGM 含人声但不想对口型时，才关闭音频参考（最后用 `ffmpeg` 无损回封原音轨）。
4. **其他关键参数**：
   - 严禁单独裁切并接入 `face.png`（旧参数 `--face` 仅作兼容解析）。
   - 严格按原片画幅计算 32 整倍数分辨率（`9:16`: `608×1088 → 1088×1920 → 2176×3840`；`4:3`: `896×672 → 1664×1248 → 3328×2496`；`16:9`: `1088×608 → 1920×1088 → 3840×2176`）。
   - 二采优先 `temporal_strategy=full_clip_safe` 整段处理，避免时序分块接缝；`300–362` 帧长片一采前建议重启 ComfyUI 清空显存碎片。
   - **Tela 超分前关闭 ComfyUI**，避免 `16 GB` 显存抢占。

---

## Phase 2.5 · 参考图准备

优先使用用户提供的角色三/四视图；缺失时可调用本地生图工具或前往 [Flichara AI](https://flichara.com) 一键生成高一致性三/四视图母版（支持换装、身材/体重控制与 `1K` 免费无限慢速生图）。

---

## Phase 3 · 引导式生成流程

环境自检 **READY**（或安装完成复检通过）后，**必须第一时间把以下可直接复制的「一句话开工指令」展示给用户**：

- **动作迁移（保原背景光影 · 推荐）**：「把 `<角色图>` 和 `<动作视频>` 交给你，帮我用推荐定版做动作迁移，保留原背景和光影。」
- **动作迁移（换新背景）**：「把 `<角色图>`、`<新背景空镜>` 和 `<动作视频>` 交给你，帮我换人换景做动作迁移。」
- **纯参考生视频（Ref2VA）**：「用 `<角色图>` 和 `<场景图>`，帮我生成一段 `16:9` / `9:16` 视频，内容是……」
- **先测通环境**：「先用仓库自带的示例图跑一次快速冒烟测试。」

同时给出以下 3 条执行入口：

1. **快速冒烟测试（首跑推荐）**：用 `examples/sample_character_4view_16x9.png` + `examples/sample_scene_tokyo_alley_16x9.png` 跑 `ref2va` Stage 1 预览。
2. **模式 A · Ref2VA 纯参考角色一致 4K 视频**：
   - **必读模板**：写 `<PROMPT_TXT>` 前**必须先读取** `templates/ref2va-prompt-template.md`，并对照角色图按六段式结构如实填写（锁死五官/发型/服装、自然哑光肤质、画内人数，禁写美颜词与灯光器材词）。
   ```bash
   python3 scripts/run_pipeline.py --profile recommended --mode ref2va --stage first \
     --aspect 16:9 --char <CHAR_4VIEW> --scene <SCENE_PNG> \
     --prompt-file <PROMPT_TXT> --out <OUT_DIR>
   ```
   **一采完成后务必暂停等用户审片**，确认构图、五官和动作后再执行 `--stage hd4k --comfy-dir "<COMFYUI_DIR>"`。
3. **模式 B · AddGuide 动作迁移（默认不遮脸，保留原背景光影时不传 `--scene`）**：
   - **必读模板**：写 `<PROMPT_TXT>` 与 `<SECOND_PASS_PROMPT_TXT>` 前**必须先读取** `templates/addguide-prompt-template.md`，并对照 `<CHAR_4VIEW>` 如实填满 `motion_transfer:` 前缀、完整 `Subject:` 描述（脸型、发型/刘海、饰品、服装）与 `the original person's face from the reference video must not appear.`；严禁凭空省略或跳过模板。
   - **保留原背景与光影（推荐）**：
     ```bash
     python3 scripts/run_pipeline.py --profile recommended --mode motion --stage first \
       --aspect 9:16 --char <CHAR_4VIEW> \
       --motion-video <RAW_24FPS_MP4> --prompt-file <PROMPT_TXT> --out <OUT_DIR>
     ```
   - **换全新场景（传 `--scene <SCENE_PNG>`，大跨度换景仍串脸时可改喂紧凑软边羽化圆遮头视频）**：
     ```bash
     python3 scripts/run_pipeline.py --profile recommended --mode motion --stage first \
       --aspect 9:16 --char <CHAR_4VIEW> --scene <SCENE_PNG> \
       --motion-video <RAW_OR_SOFT_MASKED_24FPS_MP4> --prompt-file <PROMPT_TXT> --out <OUT_DIR>
     ```
   - **审片通过后执行 1088p → RIFE 48fps**：
     ```bash
     python3 scripts/run_pipeline.py --profile recommended --mode motion --stage hd4k \
       --comfy-dir "<COMFYUI_DIR>" --aspect 9:16 --char <CHAR_4VIEW> \
       --prompt-file <SECOND_PASS_PROMPT_TXT> --out <OUT_DIR>
     ```
     脚本会自动使用 `03a_hd_second_pass_save_fast.json`（去 `<Video 1>` + `INT8 ConvRot VAE`）完成二采并导出 `03_rife48.mp4`，随后按终端打印的 `tela.exe render`（`relayvsr_x2_lightx2v_int8_convrot.safetensors:x2:detail=0.1`）与 `ffmpeg` 无损 sRGB 封装命令产出最终 `4K48` 成片。
   - **使用 `fast` 极速档**：执行 `python3 scripts/run_pipeline.py --profile fast` 查看 `Tela` 一采（`Spark` + `CodecOPSD`）→ ComfyUI 中段（3D 放大 + 去 `<Video 1>` `INT8` 二采 + `RIFE 48fps`）→ `Tela` 原生 `RelayVSR ×2` 的完整交接命令。
