<div align="center">

# Flichara Motion Transfer · MiniMax H3 4K エージェントスキル

**AI コーディングエージェントが、ローカルで動く MiniMax H3 4K 動画制作・モーション転写スタジオに。VRAM 16 GB に対応**

インストールできるエージェントスキル · 環境の自動診断とモデルのセットアップ · 4 段階の 1088p/4K パイプライン · AddGuide によるキャラクター・シーンの差し替え

[![Platform](https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-2563EB?style=flat-square)](#supported-platforms)
[![VRAM](https://img.shields.io/badge/VRAM-16GB%20%7C%2024GB%2B-10B981?style=flat-square)](#hardware-tiers)
[![Pipeline](https://img.shields.io/badge/Pipeline-4%20Stages%20%C2%B7%201088p%20%E2%86%92%204K48-0F172A?style=flat-square)](#how-it-works)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-7C3AED?style=flat-square)](#quick-install)
[![Powered by Flichara AI](https://img.shields.io/badge/Character%20Studio%20%26%20MCP-Flichara%20AI-EF4444?style=flat-square)](https://flichara.com)
[![License](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)](#license)

![Flichara MiniMax H3 4K パイプライン](docs/images/01_hero_pipeline.png)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

[中国語の図解チュートリアル](docs/使用教程_图文版.md) · [Flichara AI Studio](https://flichara.com) · [ワークフロー JSON](workflows/) · [プロンプトテンプレート](templates/)

</div>

---

## このスキルでできること

ComfyUI で **MiniMax H3** をローカル実行しようとすると、クリエイターの 90% は使えるカットを得る前につまずきます。
- カスタムノード（`T8`、`SolAttn`、`RelayVSR`）が不足し、キャンバス上に原因の分かりにくい赤い枠が表示される。
- 合計 46 GB のモデルが複数の Hugging Face リポジトリに分散し、配置先のサブディレクトリを間違えやすい。
- VRAM 16 GB、システム RAM 32 GB のマシンでは、1080p や 4K をデコードしようとするとメモリ不足（OOM）で落ちる。
- Ref2VA に相性の悪いポートレートを 1 枚だけ渡すと、振り向くたびに顔が変わったり、人物が背景に貼り付けたように見えたりする。

**`flichara-motion-transfer`** は、制作現場で検証した **VRAM 16 GB 対応の 4 段階 4K パイプライン**と **AddGuide によるキャラクター・シーン差し替えとモーション転写**を、標準の**エージェントスキル**（`SKILL.md`、外部依存関係のない Python スクリプト、整理済みの ComfyUI API グラフ、プロンプトテンプレート）として提供します。

AI エージェント（**Claude Code**、**Cursor**、**Codex**、**Antigravity**）にインストールすると、次の 4 つを任せられます。

1. **環境の自動診断（`scripts/check_env.py`）** — OS、NVIDIA GPU と VRAM 容量、システム RAM、空きディスク容量、ComfyUI のパスと API の稼働状況、カスタムノード、必要なモデルを確認します。**pip による依存パッケージのインストールは不要**です。
2. **不足コンポーネントの自動インストール（`scripts/install_missing.py`）** — 確認を得てから不足ノードをクローンし、Hugging Face の重みを ComfyUI の所定のディレクトリにダウンロードします。中断後の再開と、中国本土向けの `--hf-mirror` による高速化に対応します。
3. **ガイド付きの 4 段階 4K 生成（`scripts/run_pipeline.py`）** — 6 ステップのプレビューを素早く生成し、ネイティブ形式で潜在表現のチェックポイントを保存します。映像の確認後、**3D 潜在空間で 1088p に拡大 → VRAM 16 GB に収まる分割・低ノイズの第 2 パス（保存とデコードを分離）→ RelayVSR で 4K 化**します。
4. **AddGuide によるキャラクター・シーン差し替えとモーション転写** — 任意の元動画の振り付け、指の動き、カメラのフレーミングを、新しいシーンに配置した自分のキャラクターに正確に転写し、そのまま同じ 4K パイプラインに渡します。

---

<a id="quick-install"></a>
## 60 秒でインストール（AI エージェントにコピー＆ペースト）

ノード探し、JSON の編集、モデルの配置先の確認はエージェントに任せられます。次のプロンプトを **Claude Code**、**Cursor**、**Codex**、**Antigravity** のいずれかに貼り付けてください。

```text
https://github.com/vampierk/flichara-motion-transfer のエージェントスキル `flichara-motion-transfer` をインストールして有効にしてください。
インストールが終わったら、すぐに SKILL.md のフェーズ 1 に従い、`python3 scripts/check_env.py` を実行して私のマシンと ComfyUI 環境を確認してください。利用できるものと不足しているものを一覧にし、不足しているノードやモデルをインストールする前に私の確認を取ってください。準備が整ったら、初回のテスト実行を案内してください。
```

### 手動インストール（任意）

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
## 仕組み（VRAM 16 GB 対応の 4 段階 4K パイプライン）

<p align="center">
  <img src="docs/images/02_architecture_vertical.png" alt="4-Stage MiniMax H3 4K48 Pipeline Architecture" width="680" />
</p>

各段階の役割は明確です。**ステージ 1 では必ず停止し、人がプレビューを確認します**。仕上がりの悪いシードに 1088p や 4K の GPU 処理時間を費やさずに済みます。

| ステージと解像度 | ワークフロー | 主な設定 | 目的 |
| :--- | :--- | :--- | :--- |
| **1 · 第 1 パス**<br>`1088×608` · `608×1088` | [01_ref2va](workflows/01_ref2va_first_pass.json)<br>[05_addguide](workflows/05_addguide_motion_transfer.json) | 10Eros PRISM2 (int8HQ) · LCM 6 ステップ · ネイティブ形式のチェックポイントを保存 | 約 100 秒でプレビューを生成し、拡大前に構図、演技、顔の一貫性を確認 |
| **2 · 3D 潜在空間で拡大**<br>`1920×1088` · `1088×1920` | [02_latent_3d](workflows/02_latent_upscale_3d.json) | 3D Latent Upscaler (fp16) (`honor_dimensions_exp`) | 3D 潜在空間で直接拡大し、画素補間によるぼけを回避 |
| **3A · 分割 HD 第 2 パス（保存）**<br>`1920×1088` · `1088×1920` | [03a_hd_save](workflows/03a_hd_second_pass_save.json) | SolAttn (int8) + LowVRAM(8) + ChunkFFN(8) + 時間窓 `85/17` · **空間方向はフレーム全体を処理（タイルの継ぎ目なし）** · 3 ステップ · `denoise=0.30` · `locked_input_audio` | VRAM 16 GB で自然なマット肌の毛穴、まつ毛、布地の質感を復元し、潜在表現のチェックポイントを保存して後段のデコードに渡す |
| **3B · 独立した 1088p デコード**<br>`1920×1088` · `1088×1920` | [03b_decode](workflows/03b_hd_second_pass_decode.json) | `POST /free` で拡散モデルとテキストエンコーダーが使用する約 35 GB の RAM を解放してから `VAEDecodeTiled`（`temporal_size=16`）を実行 | システム RAM 32～52 GB のマシンで 1088p の VAE デコード時に起こるメモリ不足を解消 |
| **4 · 4K48 書き出し**<br>`3840×2176` · `2176×3840` | [04_relayvsr](workflows/04_relayvsr_4k.json) | RelayVSR ×2（`detail=0.1`）+ 任意で `RIFE 4.26` による 2 倍のフレーム補間（`24→48fps`） | 過度なシャープ処理でプラスチックのように見えるのを防ぎ、鮮明で自然な 4K 映像に仕上げる |

### キャラクターの一貫性を保つルール

1. **プロジェクトと同じアスペクト比の 4 ビュー参照シート** — H3 は比率の合わない参照画像を切り抜きます。`16:9` のプロジェクトでは、ニュートラルグレーの背景に正面、側面、背面、顔のアップを並べた `16:9` のシートを使用し、振り向きやアップで顔が変わるのを防ぎます。
2. **環境光を統一し、肌を自然なマット質感に** — テンプレートでシーン内の照明を統一し、`Natural matte skin with fine real texture, no oily shine` を指定します。
3. **禁止ワードを徹底** — 美肌系の用語（`glow`、`porcelain`、`dewy`、`beauty filter` は顔に脂っぽい光沢やプラスチック感が出る原因）や照明機材名（`softbox`、`reflector`、`light stand` を書くと H3 が機材自体を描画）を避けます。
4. **画面内の人数を明示** — 各 `[Shot]` に `Only one person is in frame` または `exactly two people in frame` を指定します。画面外の人物は視線の方向だけで示し、意図しない映り込みを防ぎます。

### 実際の出力比較：608p の第 1 パスと RelayVSR の 4K 出力

![608p と 4K の比較](docs/images/04_quality_comparison_4k.png)

---

## AddGuide モーション転写（キャラクターとシーンの差し替え）

参照画像のみで生成する Ref2VA に加え、制作向けの **AddGuide モーション転写**（`workflows/05_addguide_motion_transfer.json`）を同梱しています。任意の元動画の振り付け、指の動き、手首の角度、フレーミングを、**新しいシーン**の**自分のキャラクター**に正確に転写します。

- **3 枚の参照画像（`MiniMaxH3ReferenceToVideo`）**
  1. `<Picture 1>` **キャラクターの 4 ビューシート** — 衣装の質感、体の比率、側面と背面の一貫性を保ちます。
  2. `<Picture 2>` **人物のいない差し替え先シーン** — 新しい環境と環境光を指定し、元動画の雑然とした背景をきれいに置き換えます。
  3. `<Picture 3>` **キャラクターの顔のアップ** — 顔の各部の比率を正確に保ちます。
- **頭部をマスクしたモーションガイド（`MiniMaxH3AddGuide`）** — 頭部をマスクした `24 fps` の元動画（フレーム数を `17n+5` に調整）をフレーム 0 から入力します。元の顔立ちが混ざるのを防ぎつつ、手や肩の動き、動作のリズムを忠実に保ちます。`minimax_h3_motion_transfer_v1.0_ref2va.safetensors` + `10Eros PRISM2`（LCM 6 ステップ）を使用します。
- **そのまま 4K48 にアップグレード** — ステージ 1 の動きを確認したら、`--stage hd4k` で保存済みの潜在チェックポイントを再利用し、同じ **3D 潜在空間で 1088p に拡大 → VRAM 16 GB 向けの分割第 2 パス → RIFE 4.26 + RelayVSR 4K48** パイプラインを実行します。

### 全幅 16:9 デモ：参照素材 · 元動画 · Flichara の 4K48 出力

https://github.com/user-attachments/assets/de503609-e2fe-4cb8-84e9-a32ff26fd568

*左：Flichara のキャラクター 4 ビューと人物のいない背景 · 中央：元動画 · 右：AddGuide でキャラクターとシーンを差し替えた 4K48 出力。指先や手首のひねり、動きのタイミングまで元動画に揃えています。*

---

## Flichara AI で一貫性のあるキャラクター素材を用意する

Ref2VA とモーション転写で外見のぶれを抑えるうえで最も重要なのは、**キャラクターシートの品質と収録するアングル**です。**[Flichara AI](https://flichara.com)** は、ローカル AI 動画制作の前工程でキャラクター素材を用意するためのスタジオです。

### 1. キャラクター合成スタジオ（`flichara.com/studio`）
顔の参照画像をアップロードし、衣装を選択またはアップロードすると、MiniMax H3 にそのまま渡せるニュートラルグレー背景の**顔アップ＋全身三面図**を生成できます。

![Flichara AI キャラクター合成スタジオ](docs/images/flichara_studio_compose.png)

### 2. 画像 1 枚から 4 ビューの参照シートへ（`flichara.com/reference-sheet`）
ポートレートや上半身の写真を 1 枚追加するだけで、顔立ちと体の比率を保った **2K・3:2 の 4 ビューシート**（正面の顔アップと、全身の正面・側面・背面）に自動で展開できます。

![Flichara AI で画像 1 枚から 4 ビューを生成](docs/images/flichara_single_to_4view.png)

### 3. 厳選衣装ライブラリ、体型・体重の調整、MCP による自動化
**約 1,000 着の厳選衣装**から着せ替え、同じ顔のまま **6 種の体型 × 4 段階の体重（`45 / 52 / 58 / 66 kg`）**を指定できます。**768 種のポーズ指定用マネキン**を閲覧でき、Claude Code、Cursor、Codex に **Flichara MCP** を直接接続して素材を一括生成することもできます。

![Flichara AI の衣装ライブラリ](docs/images/flichara_outfit_library.png)

### 4. 連携 MCP プラグイン（`flichara-marketplace`）— 画像生成手段の自動案内
AI エージェントに**画像生成機能がなくても作業を続けたい場合**や、チャット内で **Flichara AI MCP** とエージェント内蔵の画像生成ツールを選びたい場合は、公式の連携プラグイン [**`vampierk/flichara-marketplace`**](https://github.com/vampierk/flichara-marketplace) をインストールしてください。リモート HTTP MCP（`https://flichara.com/mcp`）を利用するため、ローカルに依存関係はありません。

```bash
# Codex
codex plugin marketplace add https://github.com/vampierk/flichara-marketplace.git --ref main
codex plugin add flichara@flichara

# Claude Code
/plugin marketplace add vampierk/flichara-marketplace
/plugin install flichara@flichara
```

- **画像生成機能がないエージェント**：パイプラインを続行できるよう、`SKILL.md` が `flichara` MCP プラグインを有効にするか、`flichara.com` のウェブスタジオを開くよう自動で案内します。
- **画像生成機能を内蔵したエージェント**：キャラクターの 4 ビュー参照シートやシーン画像が新たに必要になるたびに、エージェントは **Flichara AI MCP**、**内蔵の画像生成機能**、**ローカルファイル**のどれを使うか確認します。
- **クレジットについて**：Flichara MCP は有料クレジット制のモデル（`GPT Image 2.6` / `Seedream 5.0 Pro`）を使用します。生成に失敗した場合、クレジットは自動で返還されます。MCP は無料モデルに対応していないため、ウェブで無料モデルを使うには `open_charaforge` を呼び出すか、[flichara.com](https://flichara.com) を開いてください。

---

## 出力ファイル

`scripts/run_pipeline.py` を実行すると、各生成物が `--out` で指定したフォルダーに整理されます。

```text
my_shot_output/
├── 01_first_1088x608.mp4          # Stage 1 fast preview (review before upscaling!)
├── 02_latent_1920x1088.mp4        # Stage 2 3D latent upscale decode
├── 03_second_1920x1088.mp4        # Stage 3B 1088p chunked low-noise second pass
├── 04_final_4K.mp4                # Stage 4 RelayVSR x2 4K final delivery
└── pipeline_state.json            # Saved latent checkpoint names & SHA256 hashes
```

**Ref2VA の 6 セクション構成プロンプト**の例（`examples/sample_prompt_tokyo_16x9.txt`）。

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

## ワークフローをカスタマイズする

構成ファイルは Markdown、JSON、標準ライブラリのみを使う Python で記述されています。どの層を編集しても、変更はすぐにエージェントに反映されます。

| レイヤー | 編集対象ファイル | 変更できる内容 |
| :--- | :--- | :--- |
| **プロンプトルール** | `templates/ref2va-prompt-template.md`<br>`templates/addguide-prompt-template.md` | 映像スタイルの接頭部、照明ルール、カメラ用語、禁止ワード、台詞の形式 |
| **ワークフローの設定** | `workflows/*.json` | 既定のシード、ステップ数、時間窓（`85/17`）、第 2 パスの `denoise`（`0.30`）、RelayVSR の `detail`（`0.1`） |
| **モデル・ノードの一覧** | `scripts/check_env.py`<br>`scripts/install_missing.py` | ベースチェックポイントの差し替え、カスタム LoRA の追加（激しい格闘や水の表現向けの 20 ステップ V2 Hybrid など）、Hugging Face リポジトリの固定 |
| **エージェントの動作** | `SKILL.md` | 人による確認のタイミング、素材の自動準備の指示、Flichara MCP の連携手順 |

### よくある 4 つのカスタマイズ
1. **9:16 の縦型ショートドラマに切り替える** — `scripts/run_pipeline.py` に `--aspect 9:16` を渡すと、ステージ 1 は `608×1088`、ステージ 2/3 は `1088×1920`、ステージ 4 は `2176×3840` に自動で切り替わります。
2. **激しいアクション、格闘、雨のカットに対応する** — `workflows/01_ref2va_first_pass.json` のステージ 1 のモデルを Singularity V2 Hybrid + Turbo 20 ステップに差し替えると、水滴や素早い格闘動作を鮮明に描写できます。
3. **ハードカットをまたがず RIFE で 48 fps に補間する** — ステージ 4 の RelayVSR の前に、ハードカットのフレーム番号で分割し、カットごとに `RIFE 4.26` で 2 倍補間します。切り替わりで前後の映像が混ざり、残像が出るのを防ぎます。
4. **Flichara MCP で素材の一括生成を自動化する** — [Flichara AI](https://flichara.com) の MCP をエージェントに接続し、`run_pipeline.py` を呼び出す前にキャラクターの 4 ビューと衣装バリエーションを自動で生成します。

---

<a id="supported-platforms"></a>
## 対応プラットフォーム、ハードウェア構成、必要なモデル

### 対応プラットフォーム
| OS | ローカルの NVIDIA GPU | リモート ComfyUI（`--comfy-url`） | 運用メモ |
| :--- | :---: | :---: | :--- |
| **Windows 10/11** | ✅ 完全対応 | ✅ 対応 | **モデルは NVMe SSD に配置**。19.3 GB のチェックポイントの読み込みは NVMe で `~17s`、HDD で `~115s` |
| **Linux / Colab / クラウド** | ✅ 完全対応 | ✅ 対応 | NVIDIA L4（24 GB）、A100、RTX 4090 / 5070 Ti で動作確認済み |
| **macOS (Apple Silicon)** | — | ✅ 完全対応 | エージェントはローカルで実行し、GPU ジョブは SSH トンネル経由で Windows、Linux、Colab に送信 |

<a id="hardware-tiers"></a>
### VRAM 容量別の構成
| VRAM 容量 | 推奨構成 | 実行できる処理 |
| :--- | :--- | :--- |
| **VRAM 24 GB 以上**（`3090 / 4090 / 5090 / L4 / A100`） | 高速フルパイプライン | 全 4 段階、AddGuide モーション転写、4K48 出力をスムーズに実行 |
| **VRAM 16 GB**（`4070 Ti Super / 5070 Ti`） | **16 GB 対応構成（既定）** | `SolAttn int8` + `LowVRAMAttention(8)` + `85/17` の時間分割と、保存・デコードの分離により全 4 段階を実行 |
| **VRAM 16 GB 未満**（`8G / 12G`） | ローカルプレビューとクラウドの併用 | ステージ 1 はローカルでプレビューし、1088p/4K には `--comfy-url` でクラウドまたは Colab の GPU を指定 |

### 必要なモデル（合計約 46 GB、`install_missing.py` で自動インストール）
| サブディレクトリとファイル名 | 容量 | 用途 |
| :--- | :---: | :--- |
| `diffusion_models/`<br>`10Eros_Max_SingularityV2_PRISM2_PikaFlex_0.85_int8HQ.safetensors` | ~19.3 GB | H3 PRISM2 の 6 ステップ映像・音声生成メインモデル |
| `text_encoders/`<br>`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | ~15.0 GB | Qwen3VL-32B マルチモーダルテキストエンコーダー |
| `vae/`<br>`minimax_h3_video_vae_fp16.safetensors` | ~5.0 GB | MiniMax H3 映像用 VAE |
| `vae/`<br>`minimax_h3_audio_vae_fp32.safetensors` | ~0.6 GB | MiniMax H3 音声用 VAE |
| `latent_upscale_models/`<br>`minimax_h3_latent_upscaler_3d_fp16.safetensors` | ~0.7 GB | 3D 潜在表現アップスケーラー（608p → 1088p） |
| `diffusion_models/`<br>`relayvsr_x2_lightx2v_int8_convrot.safetensors` | ~5.2 GB | RelayVSR の 2 倍超解像による 4K 化 |
| `vae/`<br>`relayvsr_flash_vae_x2_fp32.safetensors` | ~0.13 GB | RelayVSR Flash VAE |
| `loras/` *（モーション転写）*<br>`minimax_h3_motion_transfer_v1.0_ref2va.safetensors` | ~0.6 GB | AddGuide モーション転写 LoRA |

---

## リポジトリ構成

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

## 制約とトレードオフ

- **モデルの重みは別途ダウンロード** — 約 46 GB の重みは、ユーザーの確認後に `scripts/install_missing.py` が Hugging Face の配布元リポジトリから直接取得します。`--hf-mirror` にも対応しています。
- **1088p デコードではシステム RAM が重要** — RAM 32～52 GB のマシンでは ComfyUI を `--cache-none` で起動し、必ず `03a`（潜在表現を保存）→ `/free` → `03b`（単独デコード）の順で処理します。1088p の VAE デコード前に、拡散モデルと CLIP が使用する約 35 GB の RAM を解放できます。
- **NVMe SSD を強く推奨** — 19.3 GB のチェックポイントを HDD に置くと、読み込みに毎回約 100 秒余計にかかります。NVMe SSD なら約 17 秒で読み込めます。
- **安全性を考慮した設計** — ユーザーファイルの削除や取得済みモデルの上書きは行いません。ジョブをキューに追加するため、実行中の他の ComfyUI ジョブも継続できます。

---

<a id="license"></a>
## ライセンス

ワークフロー設定、スクリプト、ドキュメントは **MIT ライセンス**で公開しています。サードパーティーのモデルの重み（MiniMax H3、10Eros PRISM2、Latent Upscaler 3D、RelayVSR、RIFE）には、Hugging Face の各配布元のライセンスが適用されます。

---

<div align="center">

## キャラクターの一貫性を保つ AI 動画制作に

### **[Flichara AI · flichara.com](https://flichara.com)**

**キャラクターの 4 ビュー · ワンクリックで着せ替えられる 1,000 種以上の衣装 · 6 種の体型 × 4 段階の体重 · 768 種のポーズ用マネキン · MCP 自動化**

`#MiniMaxH3` · `#ComfyUI` · `#MotionTransfer` · `#AIShortDrama` · `#AgentSkill` · `#MCP` · `#FlicharaAI`

<sub>ComfyUI のトラブルシューティングにかかる時間を減らせたら、リポジトリにスターを付けていただけるとうれしいです ⭐️</sub>

</div>
