# MiniMax H3 Ref2VA 六段式提示词模板 & 防崩脸规则

## 一、必须遵守的 5 条铁律（实测防崩脸、去油光、防穿帮）
1. **同画幅参考图**：16:9 横屏输出就配 16:9 角色四视图 + 16:9 空镜；9:16 竖屏就配 9:16。推荐使用 [Flichara AI](https://flichara.com) 生成统一光影与面部锚点的四视图。
2. **人景同光 + 哑光肤质**：明确人物和场景共享同一环境光源和色温，只留 `Natural matte skin with fine real texture, no oily shine.`。
3. **禁用美颜词与灯具词**：
   - ❌ 禁写：`glow / glowing / porcelain / dewy / flawless / beauty filter`（极易出油光塑料脸）
   - ❌ 禁写：`softbox / reflector / bounce / light stand`（H3 会把灯具直接画进画面）
4. **单镜锁死人数与画外方向**：每镜写明 `Only one person is in frame` 或 `exactly two people in frame`；画外对象只写视线方向，不点名，防人物重影或手机乱入。
5. **无配乐留现场声**：`non_diegetic_music:` 填 `N/A`，`overall_soundscape:` 只写具体环境音与动作声，配乐留到后期加。

---

## 二、标准六段填空模板（纯英文撰写，台词保留中文原文）

```text
subject_definitions:
<Subject 1> is the adult East Asian woman/man shown in <Picture 1>, preserving their exact face, hairstyle, outfit texture, accessories and shoes.
<Picture 2> is the empty <scene location and time of day>, with <key environmental anchors and natural light direction>.

summary:
[reference generation] A photorealistic <16:9 or 9:16> sequence of <Subject 1> <concise action summary> in the setting from <Picture 2>.

retention_analysis:
<Picture 1>: preserve <Subject 1>'s exact facial structure, eyebrows, eyes, lips, hairstyle and outfit details across all shots.
<Picture 2>: preserve the spatial layout, background anchors, lighting direction and atmosphere.

detailed_description:
Photorealistic, East Asian realism, natural lighting, realistic textures. <Subject 1> shares the exact same ambient light, color temperature and shadow direction as <Picture 2>, with natural contact shadows and no separate face lighting. Natural matte skin with fine real texture, no oily shine. Depth of field follows each shot as described. Avoid beauty filter, waxy or glossy skin, extra people, subtitles, captions, readable extra text, extra fingers.

[Shot 1]
<Framing & angle, e.g. Medium-full tracking shot at 47° angle>. Only one person is in frame: <Subject 1> <concrete physical action, camera movement, focus behavior>. The shot ends as <clear ending pose/state>.

At 00:03.500 [Shot 2]
<Framing & angle, e.g. Static close-up portrait at 29° angle>. Only one person is in frame: <Subject 1> <restrained and subtle facial micro-action, gaze, blinking>. Shallow depth of field: <Subject 1>'s face and eyelashes are tack-sharp while the background falls softly out of focus. Nobody speaks at all in the whole segment. (Or include dialogue: (S1) <d>[Chinese] 台词原文</d>)

overall_soundscape:
<Concrete ambient sound and action Foley>. Only diegetic sound effects and dialogue, no music.

non_diegetic_music:
N/A
```
