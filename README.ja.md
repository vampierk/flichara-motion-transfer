<div align="center">

# Flichara Motion Transfer · MiniMax H3 4K エージェントスキル

**AI エージェントで使える MiniMax H3 のローカル 4K 動画生成・AddGuide モーション転写パイプライン（VRAM 16 GB 対応）**

[![Platform](https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-blue?style=flat-square)](#supported-platforms)
[![VRAM](https://img.shields.io/badge/VRAM-16GB%20%7C%2024GB%2B-brightgreen?style=flat-square)](#hardware-tiers)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-purple?style=flat-square)](#quick-install)
[![Powered by Flichara AI](https://img.shields.io/badge/Assets%20%26%20MCP-Flichara%20AI-ff4b4b?style=flat-square)](https://flichara.com)

![Flichara MiniMax H3 4K Pipeline](docs/images/01_hero_pipeline.png)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

[中国語の図解ガイド](docs/使用教程_图文版.md) · [Flichara AI 公式サイト](https://flichara.com) · [ワークフローテンプレート](workflows/) · [プロンプトガイド](templates/)

</div>

---

## このスキルを開発した理由

ComfyUI で **MiniMax H3** をローカルにセットアップする際、約 9 割のクリエイターがつまずきます。カスタムノードの不足、モデルの配置先の間違い、1080p や 4K 処理時の 16 GB VRAM 不足、キャラクターが振り向いたときに顔立ちが変わるといった問題が起きがちです。

**`flichara-motion-transfer`** は、実制作で検証した **VRAM 16 GB 対応の 4 段階 4K パイプライン**と、**AddGuide によるキャラクター・シーンの差し替えを伴うモーション転写**を、標準形式の **Agent Skill** にまとめたものです。

1. **環境の自動チェック（`scripts/check_env.py`）** — pip で追加パッケージを導入することなく、OS、NVIDIA GPU と VRAM 容量、RAM、ディスクの空き容量、ComfyUI のパス、導入済みのノードとモデルファイルを確認します。
2. **不足ファイルの自動インストール（`scripts/install_missing.py`）** — 不足しているカスタムノードのリポジトリをクローンし、Hugging Face から必要なモデルの重みを取得して ComfyUI の所定のディレクトリに配置します（中国本土では `--hf-mirror` でダウンロードを高速化できます）。
3. **4K 動画制作のステップガイド（`scripts/run_pipeline.py`）** — キャラクターの参照シートを用意するところから、第 1 段階のプレビュー、3D 潜在表現の 1088p アップスケール、VRAM 16 GB 対応の分割 2 パス目処理（保存とデコードを分けて RAM 不足を防止）、RelayVSR による 4K 出力まで順に案内します。

---

<a id="quick-install"></a>

## クイックインストール（AI エージェントにコピー＆ペースト）

以下のプロンプトを **Claude Code**、**Cursor**、**Codex**、**Antigravity** のいずれかにそのまま貼り付けてください。

```text
GitHub リポジトリ https://github.com/vampierk/flichara-motion-transfer の Agent Skill（flichara-motion-transfer）をインストールして使えるようにしてください。
インストールが完了したら、すぐに SKILL.md の最初の手順に従って scripts/check_env.py を実行し、この PC と ComfyUI の環境を一通りチェックしてください。ノードとモデルについて、利用できるものと不足しているものを一覧にしてください。私の確認を待ってから不足ファイルを自動でインストールし、すべての準備が整ったら最初のテストを案内してください。
```

> **手動インストール** — このリポジトリをエージェントのスキル用ディレクトリ（例：`~/.claude/skills/flichara-motion-transfer` または `.cursor/skills/flichara-motion-transfer`）にクローンし、エージェントに *「`flichara-motion-transfer` の環境チェックを実行してください」* と指示します。

---

## アーキテクチャの概要

```mermaid
flowchart LR
    A["Reference Assets<br/>(Flichara 4-View + Empty Scene)"] --> B["Stage 1: First Pass<br/>10Eros PRISM2 · LCM 6-Step<br/>(1088×608 / 608×1088)"]
    M["Optional: AddGuide<br/>Masked 24fps Motion Video<br/>+ Motion Transfer LoRA"] --> B
    B -->|"User Review Gate<br/>Save Native Latent"| C["Stage 2: 3D Latent Upscale<br/>latent_upscaler_3d_fp16<br/>(1920×1088 / 1088×1920)"]
    C --> D["Stage 3A: Chunked HD 2nd Pass<br/>SolAttn int8 + LowVRAM(8)<br/>85/17 Window · 3-Step 0.30"]
    D -->|"POST /free<br/>Release 35GB RAM"| E["Stage 3B: Standalone Decode<br/>VAEDecodeTiled 1088p"]
    E --> F["Stage 4: 4K Delivery<br/>RIFE 4.26 (48fps) + RelayVSR x2<br/>(3840×2176 / 2176×3840)"]
```

### 実際の出力比較：608p の初回生成と RelayVSR による 4K 出力

![608p と 4K の画質比較](docs/images/04_quality_comparison_4k.png)

---

## AddGuide によるモーション転写（キャラクターとシーンの差し替え）

このスキルには、参照素材のみを使う生成（Ref2VA）に加え、実制作向けの **AddGuide モーション転写**ワークフロー（`workflows/05_addguide_motion_transfer.json`）が含まれています。任意の元動画から、ダンスやアクションのタイミング、手の動き、カメラのフレーミングを正確に再現し、新しいシーンで自分のキャラクターに適用できます。

- **3 枚の参照画像（`MiniMaxH3ReferenceToVideo`）**：
  1. `<Picture 1>` **キャラクターの四面図** — 衣装の質感と体の比率を固定し、どの角度でも見た目の一貫性を保ちます。
  2. `<Picture 2>` **人物のいないシーン画像** — 新しい背景と環境光を指定し、元動画の雑然とした背景をきれいに差し替えます。
  3. `<Picture 3>` **キャラクターの顔のアップ** — 顔の各パーツの比率を正確に固定します。
- **頭部をマスクしたモーションガイド（`MiniMaxH3AddGuide`）**：フレーム数を `17n+5` にそろえた 24 fps の元動画をフレーム 0 から入力します。頭部をマスクして元の演者の顔立ちが出力に混ざるのを防ぎつつ、手や肩の動きと動作のリズムを正確に保ちます。`minimax_h3_motion_transfer_v1.0_ref2va.safetensors` + 10Eros PRISM2（LCM 6 ステップ）を使用します。
- **そのまま 4K にアップグレード**：第 1 段階の動きがレビューを通過したら、保存した潜在表現のチェックポイントを `--stage hd4k` で再利用し、同じ **3D 潜在表現での 1088p 生成 → VRAM 16 GB 対応の分割処理による 2 回目の生成 → RIFE 4.26 + RelayVSR 4K48** パイプラインを実行します。

### 元動画と Flichara のモーション転写の比較（4K 出力）

<div align="center">

![元動画と Flichara の 4K モーション転写の比較](docs/images/05_motion_transfer_demo.gif)

*左：未加工の元動画（背景が雑然としており、演者も異なる） · 右：AddGuide + 4K48 パイプラインでキャラクターとシーンを差し替えた結果。手の動き、姿勢、タイミングは元動画に正確にそろっています。*

</div>

---

## 対応プラットフォームと推奨ハードウェア構成

<a id="supported-platforms"></a>

### 対応プラットフォーム
| OS | ローカルの NVIDIA GPU | リモート ComfyUI（`--comfy-url`） | 備考 |
| :--- | :---: | :---: | :--- |
| **Windows 10/11** | ✅ 完全対応 | ✅ 対応 | モデルは NVMe SSD への配置を推奨（読み込み `~17s`、HDD は `~115s`） |
| **Linux / Colab / クラウド** | ✅ 完全対応 | ✅ 対応 | NVIDIA L4（24G）、A100、RTX 4090/5070 Ti で動作確認済み |
| **macOS（Apple シリコン）** | — | ✅ 完全対応 | SSH トンネル経由で Windows、Linux、Colab 上の ComfyUI に接続可能 |

<a id="hardware-tiers"></a>

### VRAM 容量別の構成
| VRAM 容量 | 推奨プロファイル | 利用できる機能 |
| :--- | :--- | :--- |
| **VRAM 24 GB 以上**（`3090 / 4090 / 5090 / L4 / A100`） | 全工程を高速処理 | 全 4 段階、AddGuide モーション転写、4K・48 fps 出力 |
| **VRAM 16 GB**（`4070 Ti Super / 5070 Ti`） | **VRAM 16 GB 対応プロファイル（既定）** | `SolAttn int8`、`LowVRAMAttention(8)`、`85/17` の分割 2 パス目処理、独立したデコードで全 4 段階を実行 |
| **VRAM 16 GB 未満**（`8G / 12G`） | ローカルプレビューとクラウドの併用 | 第 1 段階はローカルでプレビューし、1088p／4K 処理は `--comfy-url` でクラウドや Colab の GPU に接続して実行 |

---

## Flichara AI でキャラクターの一貫性を保つ

MiniMax H3 Ref2VA と AddGuide のモーション転写では、余計な要素がなく、アスペクト比のそろった参照シートが重要です。アスペクト比の合わないポートレートを 1 枚だけ入力すると、振り向いたときに顔立ちが変わったり、人物が背景に貼り付けた切り抜きのように見えたりします。

**[Flichara AI](https://flichara.com)** を使えば、制作にそのまま使える参照素材を数秒で用意できます。
- **キャラクターの 4 ビュー・ターンアラウンドシート** — 正面、側面、背面、アップの比率を、統一した `16:9` または `9:16` の画面比率でそろえます。
- **ワンクリックで衣装変更** — 厳選された約 1,000 種類の衣装から選び、キャラクターの顔立ちを保ったまま着せ替えられます。
- **体型と体重の調整** — 同じ顔立ちのまま、6 種類の体型と 4 段階の体重（`45 / 52 / 58 / 66 kg`）を組み合わせられます。
- **768 種類のポーズ用マネキン** — ポーズやモーション転写の参照素材としてそのまま使えます。
- **MCP のネイティブ統合** — Flichara AI を Claude Code、Cursor、Codex に直接接続し、素材を自動で一括生成できます。

---

## リポジトリ構成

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

## ライセンス

ワークフロー設定、スクリプト、ドキュメントは **MIT ライセンス**で公開しています。サードパーティのモデルの重み（MiniMax H3、10Eros PRISM2、Latent Upscaler 3D、RelayVSR、RIFE）には、Hugging Face の各配布元が定めるライセンスが適用されます。
