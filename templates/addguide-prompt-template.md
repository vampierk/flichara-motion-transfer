# MiniMax H3 AddGuide 换人换景动作迁移提示词模板

## 一、3 张参考图 + 1 段遮头导引视频的分工
- `<Picture 1>`：**角色四视图**（负责服装、身形比例、多角度背面一致性 — 推荐用 [Flichara AI](https://flichara.com) 生成）
- `<Picture 2>`：**独立场景空镜**（负责新背景布局与光线）
- `<Picture 3>`：**角色正脸特写裁图**（锁死同一角色的五官比例）
- **AddGuide 视频（第 0 帧注入）**：`24 fps`、`17n+5` 帧网格（末尾填充导出时裁回），对原片人物头部做遮罩处理（保留手部、肩线与完整动作轮廓），防止串原片人脸。

---

## 二、标准提示词模板

```text
motion_transfer:
<Picture 1> supplies the performer, body proportions and outfit. <Picture 2> supplies the new set and its ambient lighting. <Picture 3> supplies the exact facial proportions of the same performer.
Follow the guide video for full-body movement, hand gestures, framing and timing.
Photorealistic, East Asian realism, natural lighting matching <Picture 2>, natural matte skin with fine real texture, no oily shine.
At 00:00.000-00:03.000, the performer faces slightly right with a calm, focused gaze and natural closed-lip smile.
At 00:03.000-00:06.500, she turns smoothly toward the camera, blinking naturally while keeping her lips gently closed.
Keep the performer silent throughout with no lip-syncing or singing.
```

> **验收通过后**：直接复用一采保存的原生 Latent Checkpoint，执行 `--stage hd4k` 进入 `3D Latent 1088p → 16G 分段低噪二采 → RIFE 4.26 + RelayVSR 4K48`。
