---
name: flichara-motion-transfer
description: End-to-end MiniMax H3 local 4K video & AddGuide motion transfer workflow skill. Automatically inspects the user's computer (Windows / Linux / macOS + remote ComfyUI), installs missing ComfyUI custom nodes and MiniMax H3 / RelayVSR models, and guides the user step-by-step through 16G-VRAM-safe 4-stage 4K generation (Ref2VA & AddGuide swap-character/swap-scene motion transfer). Use when the user installs this skill, asks to check/setup MiniMax H3 locally, or wants to generate 4K character-consistent videos or motion-transfer videos with ComfyUI.
---

# Flichara Motion Transfer & MiniMax H3 4K Studio · v2.0

## 一句话让 Agent 一键安装

> 请从 https://github.com/vampierk/flichara-motion-transfer 加载 SKILL.md，自动检测环境后让我在 original 和 fast 中二选一，再安装所选版本。

指定版本时可直接说“请按 https://github.com/vampierk/flichara-motion-transfer 的 SKILL.md 自检并安装 original（或 fast）”。用户已选档时沿用其选择，未选档时先自检，等用户选择后再下载。安装请求不包含视频生成授权。

## Phase 1 · Automatic Environment Self-Check (Mandatory First Step)

Immediately run the bundled zero-dependency diagnostic script:

```bash
python3 scripts/check_env.py
```

Optional flags if the user specifies a custom ComfyUI location or remote GPU server (e.g., macOS connecting to a Windows/Linux/Colab ComfyUI server via SSH tunnel):
- `--comfy-dir /path/to/ComfyUI`
- `--comfy-url http://127.0.0.1:8188`

### How to Present the Self-Check Report
Show the user a clean, easy-to-read checklist with:
1. **System & Hardware Tier**: OS, GPU model, VRAM, RAM, free disk space (needs `≥ 55 GB` free for full model suite).
   - **≥ 24 GB VRAM** (e.g. RTX 3090 / 4090 / 5090 / L4 / A100): Full speed, all 4 stages supported natively.
   - **16 GB VRAM** (e.g. RTX 4070 Ti Super / 5070 Ti): Fully supported via our **16G-safe profile** (`SolAttn int8` + `LowVRAMAttention head_chunks=8` + `ChunkFeedForward chunks=8` + `full_clip_safe` temporal chunking + split save/decode).
   - **< 16 GB VRAM** (e.g. 8G / 12G): Be transparent! Explain that local 1088p chunked second-pass will OOM; recommend running Stage 1 preview locally or connecting `--comfy-url` to a remote 16G+/Colab L4/A100 ComfyUI server.
2. **ComfyUI Status**: Local path found (`✅`/`❌`), API live (`✅`/`❌`).
3. **Custom Nodes Checklist**: `comfyui-minimax-h3-audio-T8`, `ComfyUI-SolAttn_triton` (and Core FrameInterpolate + RIFE 4.26).
4. **Models Checklist**:
   - `diffusion_models/10Eros_Max_SingularityV2_PRISM2_PikaFlex_0.85_int8HQ.safetensors` (~19.3 GB)
   - `text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (~15.0 GB)
   - `vae/minimax_h3_video_vae_fp16.safetensors` (~5.0 GB)
   - `vae/minimax_h3_audio_vae_fp32.safetensors` (~0.6 GB)
   - `latent_upscale_models/minimax_h3_latent_upscaler_3d_fp16.safetensors` (~0.7 GB)
   - `diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors` (~5.2 GB)
   - `vae/relayvsr_flash_vae_x2_fp32.safetensors` (~0.13 GB)
   - *(For AddGuide Motion Transfer)* `loras/minimax_h3_motion_transfer_v1.0_ref2va.safetensors`

---


## Phase 1.5 · 双模式选择门（original vs fast）

默认自检两档。明确只装原版时用 `python3 scripts/check_env.py --profile original`，不探测 Tela 或 CodecOPSD。两档共用 ComfyUI、T8、SolAttn、上表模型与 RIFE 4.26。以下为 RTX 5070 Ti 的 4K48 实测，3.12× 相对 FP16。

- **original · 原版原汁原味，极致肤质**。纯 ComfyUI AddGuide 4 步 + SageAttention → 3D → FP16 VAE 二采 → RIFE 48fps → RelayVSR 4K48。28m19s（FP16），26m56s（INT8 对照）。默认 FP16 保留原版毛孔和肤色，无需 Tela、CodecOPSD。
- **fast · 极速版 G5-v3**。9m05s，3.12×。Tela 一采关闭 Spark，保持全稠密注意力并启用 CodecOPSD → ComfyUI 3D → 去参考视频的 INT8 ConvRot VAE 二采 → RIFE 48fps → Tela 原生 RelayVSR ×2 → 0.1s 无损 sRGB 标签对齐。肤色和极微纹理与原版 FP16 略有差异。

## Phase 2 · 按所选档安装与复检

仅执行所选行。使用 ComfyUI 的 Python，可追加 `--hf-mirror`。先报告缺项和空间，安装后重启 ComfyUI，带相同目录和档位复检。

```bash
python3 scripts/install_missing.py --profile original --comfy-dir "<COMFYUI_DIR>"
python3 scripts/install_missing.py --profile fast --comfy-dir "<COMFYUI_DIR>"
```

原版按 Phase 3 运行，默认 `--profile original`。极速版在渲染机安装支持 CodecOPSD 的 Tela，将可执行文件加入 PATH 或设 `TELA_BIN`，设 `CODECOPSD_PATH` 指向已安装模块，放入 `models/vae/minimax_h3_video_vae_int8_convrot.safetensors`。路径检测不能验证运行兼容性。执行 `python3 scripts/run_pipeline.py --profile fast` 查看交接步骤。Tela 一采审片后导出 T8 兼容检查点，使用独立标签，二采提示词去掉视频标签。按实际画幅、帧数和种子执行中段，例如：

```bash
python3 scripts/run_pipeline.py --profile fast --mode motion --stage hd4k --comfy-dir "<COMFYUI_DIR>" --run-tag shot01 --char four.png --scene scene.png --prompt-file second.txt --aspect 9:16 --frames 175 --out shot01
```

将 `shot01/03_rife48.mp4` 交给 Tela 超分，再按计划回封。Tela 首尾两段需外部执行。

## 实测避坑与最佳实践

- AddGuide 只喂角色四视图和场景图，另接遮头动作视频。不贴 `face.png`，旧参数 `--face` 仅兼容解析。
- 原版一采必须保留 `5300 → 3140 (MiniMaxH3MemoryEfficientSageAttentionPatch) → 3126`，缺节点先补齐。LCM 四步使用 `1.0, 0.923077, 0.8, 0.571429, 0.0`。
- 二采优先 `temporal_strategy=full_clip_safe` 整段处理，避免时序分块接缝造成雪地或背景突变。显存不足先缩短镜头。原版 JSON 保留旧配置，运行时覆盖。
- 无对白和氛围镜头禁写 `narrow mouth` 等锁死窄嘴宽的指令，让表情自然变化。有对白时保留原版环境音和情绪，仅在视觉层轻微限制下颌开合和唇宽，不改语速或原声。
- 远景小脸可选 CodeFormer ONNX。只处理跟踪到的小脸区域，匹配原帧亮度和色度后羽化回贴，以边缘零色差为验收目标。逐帧检查闪烁，异常时保留原帧。

## Phase 2.5 · Reference images

Use supplied assets first. If images are missing, offer local files or an available image generator. [Flichara AI](https://flichara.com) supports character four-view sheets, outfit changes and consistent identity across views.

## Phase 3 · Guided Production Wizard (Tell the User What to Do Next)

Once `check_env.py` reports **READY**, proactively greet the user and present **3 clear next-step choices**:

1. **Quick Smoke Test (Recommended for First Run)**
   - Run the bundled 16:9 sample (`examples/sample_character_4view_16x9.png` + `examples/sample_scene_tokyo_alley_16x9.png`) through Stage 1 (`1088×608` first pass) so they verify everything works in ~2 minutes before committing to their own project.
2. **Mode A · Ref2VA Character-Consistent 4K Video**
   - **Step A1 (Assets)**: Ask for:
     - **Character Four-View / Reference Sheet** (same aspect ratio as target video, solid neutral grey background, front/side/back + face close-up).
     - **Empty Scene Image** (same aspect ratio, no people, matching desired lighting).
   - **Step A2 (Prompt)**: Read `templates/ref2va-prompt-template.md` and write a compliant 6-section Ref2VA English prompt (natural matte skin, shared scene lighting, NO beauty words like `glow`/`porcelain`, NO lighting equipment words like `softbox`/`reflector`, explicit in-frame person count).
   - **Step A3 (Stage 1 First Pass → Review Gate)**:
     ```bash
     python3 scripts/run_pipeline.py --mode ref2va --stage first \
       --aspect 16:9 --char <CHAR_PNG> --scene <SCENE_PNG> \
       --prompt-file <PROMPT_TXT> --out <OUT_DIR>
     ```
     **Always pause after Stage 1** so the user can inspect framing, face consistency, and motion before spending GPU time on 1088p/4K!
   - **Step A4 (HD 1088p + RelayVSR 4K)**: After user approval, reuse the saved Stage 1 latent checkpoint:
     ```bash
     python3 scripts/run_pipeline.py --mode ref2va --stage hd4k --comfy-dir "<COMFYUI_DIR>" \
       --aspect 16:9 --char <CHAR_PNG> --scene <SCENE_PNG> \
       --prompt-file <PROMPT_TXT> --out <OUT_DIR>
     ```
3. **Mode B · AddGuide Swap-Character & Swap-Scene Motion Transfer**
   - **Step B1 (Assets)**: Ask for:
     - **Character Four-View Sheet** (`<Picture 1>`, outfits & body proportions)
     - **Empty Scene Image** (`<Picture 2>`, new background & lighting)
     - **24fps Motion Guide Video** (head-masked to prevent source-face bleed while preserving hands, shoulders, and dance/action rhythm; frame count aligned to `17n+5`).
   - **Step B2 (Prompt)**: Read `templates/addguide-prompt-template.md` and write timed expression/gaze cues.
   - **Step B3 (First Pass → Review → Same HD 1088p + 4K Pipeline)**:
     ```bash
     python3 scripts/run_pipeline.py --mode motion --stage first \
       --aspect 9:16 --char <CHAR_4VIEW> --scene <SCENE_PNG> --comfy-dir "<COMFYUI_DIR>" \
       --motion-video <MASKED_24FPS_MP4> --prompt-file <PROMPT_TXT> --out <OUT_DIR>
     ```
     Once approved, run `--stage hd4k` to automatically upscale the saved latent to 1088p chunked second pass and RelayVSR 4K!

---

## Safety & Quality Rules
- Never overwrite existing user models or interrupt another running ComfyUI job.
- Always confirm disk space (`≥ 55 GB` for full install) before downloading models.
- Always pause after **Stage 1 (First Pass)** for user visual approval before running **Stage 2–4 (HD 1088p + 4K)**.
- Keep all generated outputs cleanly inside the user's specified `--out` project directory.
