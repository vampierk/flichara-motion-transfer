# MiniMax H3 AddGuide 动作迁移提示词模板（v3.0 · 默认不遮脸）

## 一、输入分工与三大铁律

- `<Picture 1>`：**角色三/四视图**（负责五官、发型、饰品、身形与服装 — 可在 [Flichara AI](https://flichara.com) 一键生成高一致性母版）
- `<Picture 2>`（**可选 · 仅换景模式使用**）：保留原片场景与光影时**不要上传** `<Picture 2>`；一旦更换背景图，光影会跟着新背景走，单靠提示词基本无法拉回原片光影。
- **AddGuide 视频（第 0 帧注入）**：`24 fps`、帧数对齐 `17n+5`（如 `124` / `175` / `243` / `362`，末尾可用 `tpad=stop_mode=clone` 补齐，交付时裁回）。
  - **默认不遮脸**：一采 `lcm` 只跑 `4` 步 + 二采彻底去掉 `<Video 1>`，保留 1:1 微表情与眼神。
  - **回退方案（软边遮头）**：仅在大跨度换全新场景或极端大侧脸仍串脸时，启用**紧凑高斯羽化软边圆遮头**（只遮五官 `r ≈ 0.52 × max(bw, bh)`，`sigma ≈ 18`）。
- **音频锁口型**：需要口型对齐时一采带入原视频音频；只想改台词、闭唇表演或 BGM 含人声不想对口型时关闭音频参考，成片阶段用 `ffmpeg` 无损回封原音轨。

---

## 二、默认不遮脸 · 保留原背景与光影模板（推荐）

```text
motion_transfer:
<Picture 1> supplies the performer and outfit. Subject: <详细写出脸型、发型/刘海、泪痣/眼镜、耳环、项链、服装款式与材质>. Keep the original video's background, lighting, framing, movement and timing unchanged. Keep the performer's face, features, and outfit strictly matching <Picture 1> from first frame to last; the original person's face from the reference video must not appear. Photorealistic East Asian realism, sharp focus, natural matte skin with fine real pores, crisp hair strands, no plastic smoothing, no text or overlays.
```

> **无对白防乱张嘴**：需要闭唇时补写 `Keep the performer silent throughout with a calm, poised, subtly alluring closed-lip smile—never opening her mouth or speaking.`（避免 `bright smile` / `laughing` / `singing`）。

---

## 三、换全新场景模板（传 `<Picture 2>` 时使用）

```text
motion_transfer:
<Picture 1> supplies the performer, body proportions and outfit. Subject: <详细人物/发型/五官标志/饰品/服装描述>. <Picture 2> supplies the new set and its ambient lighting.
Follow the guide video for full-body movement, hand gestures, framing and timing.
Keep the performer's face, features, and outfit strictly matching <Picture 1> from first frame to last; the original person's face from the reference video must not appear.
Photorealistic, East Asian realism, natural lighting matching <Picture 2>, natural matte skin with fine real texture, no oily shine.
At 00:00.000-00:03.000, the performer faces slightly right with a calm, focused gaze and natural closed-lip smile.
At 00:03.000-00:06.500, she turns smoothly toward the camera, blinking naturally while keeping her lips gently closed.
```

> **二采阶段**：复用同一段 `Subject:` 描述与身份锁定句，**彻底去掉 `<Video 1>`**（`recommended` 与 `fast` 默认使用 `03a_hd_second_pass_save_fast.json` + `INT8 ConvRot VAE` → `RIFE v4.26` 48fps → `Tela RelayVSR ×2`）。
