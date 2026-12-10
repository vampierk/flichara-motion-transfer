<div align="center">

# Flichara Motion Transfer · MiniMax H3 4K 에이전트 스킬

**AI 에이전트에서 바로 사용할 수 있는 MiniMax H3 로컬 4K 영상 제작 및 AddGuide 모션 전이 파이프라인(VRAM 16 GB 지원)**

[![Platform](https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-blue?style=flat-square)](#supported-platforms)
[![VRAM](https://img.shields.io/badge/VRAM-16GB%20%7C%2024GB%2B-brightgreen?style=flat-square)](#hardware-tiers)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-purple?style=flat-square)](#quick-install)
[![Powered by Flichara AI](https://img.shields.io/badge/Assets%20%26%20MCP-Flichara%20AI-ff4b4b?style=flat-square)](https://flichara.com)

![Flichara MiniMax H3 4K Pipeline](docs/images/01_hero_pipeline.png)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

[중국어 그림 가이드](docs/使用教程_图文版.md) · [Flichara AI 공식 사이트](https://flichara.com) · [워크플로 템플릿](workflows/) · [프롬프트 가이드](templates/)

</div>

---

## 이 스킬을 만든 이유

ComfyUI에서 **MiniMax H3**를 로컬로 설정할 때 제작자의 약 90%가 어려움을 겪습니다. 커스텀 노드가 빠져 있거나 모델 폴더 경로가 잘못되어 실행이 막히고, 16 GB VRAM으로 1080p나 4K를 처리하다 메모리 부족으로 중단되거나 캐릭터가 몸을 돌릴 때마다 얼굴이 달라지기도 합니다.

**`flichara-motion-transfer`**는 실전에서 검증한 **16 GB VRAM 대응 4단계 4K 파이프라인**과 **AddGuide를 활용한 캐릭터·장면 교체 및 모션 전이**를 표준 **Agent Skill**로 제공합니다.

1. **자동 환경 점검(`scripts/check_env.py`)** — pip 패키지 설치 없이 운영체제, NVIDIA GPU 및 VRAM 용량, RAM, 디스크 여유 공간, ComfyUI 경로, 설치된 노드와 모델 파일을 확인합니다.
2. **누락 파일 자동 설치(`scripts/install_missing.py`)** — 빠진 커스텀 노드의 저장소를 복제하고, 필요한 Hugging Face 모델 가중치를 ComfyUI의 지정된 디렉터리에 내려받습니다(중국 본토에서는 `--hf-mirror`로 다운로드 속도를 높일 수 있습니다).
3. **단계별 4K 영상 제작(`scripts/run_pipeline.py`)** — 캐릭터 레퍼런스 시트 준비부터 1단계 미리보기, 3D 잠재 표현의 1088p 업스케일, 16 GB VRAM에 맞춘 분할 2차 처리(저장과 디코딩을 분리해 RAM 부족 방지), RelayVSR 4K 출력까지 차례로 안내합니다.

---

<a id="quick-install"></a>

## 빠른 설치(AI 에이전트에 복사해 붙여넣기)

아래 프롬프트를 **Claude Code**, **Cursor**, **Codex**, **Antigravity** 중 사용하는 도구에 그대로 붙여넣으세요.

```text
GitHub 저장소 https://github.com/vampierk/flichara-motion-transfer 에서 제공하는 Agent Skill(flichara-motion-transfer)을 설치하고 사용할 수 있게 설정해 주세요.
설치가 끝나면 바로 SKILL.md의 첫 번째 단계에 따라 scripts/check_env.py를 실행해 제 컴퓨터와 ComfyUI 환경을 전반적으로 점검해 주세요. 준비된 노드와 모델, 누락된 노드와 모델을 각각 목록으로 보여 주세요. 제가 확인한 뒤에 누락된 파일을 자동으로 설치하고, 준비가 모두 끝나면 첫 테스트를 진행할 수 있도록 안내해 주세요.
```

> **수동 설치** — 이 저장소를 에이전트의 스킬 디렉터리(예: `~/.claude/skills/flichara-motion-transfer` 또는 `.cursor/skills/flichara-motion-transfer`)에 복제하고, 에이전트에게 *“`flichara-motion-transfer` 환경 점검을 실행해 주세요.”*라고 요청하세요.

---

## 아키텍처 개요

```mermaid
flowchart LR
    A["Reference Assets<br/>(Flichara 4-View + Empty Scene)"] --> B["Stage 1: First Pass<br/>10Eros PRISM2 · LCM 6-Step<br/>(1088×608 / 608×1088)"]
    M["Optional: AddGuide<br/>Masked 24fps Motion Video<br/>+ Motion Transfer LoRA"] --> B
    B -->|"User Review Gate<br/>Save Native Latent"| C["Stage 2: 3D Latent Upscale<br/>latent_upscaler_3d_fp16<br/>(1920×1088 / 1088×1920)"]
    C --> D["Stage 3A: Chunked HD 2nd Pass<br/>SolAttn int8 + LowVRAM(8)<br/>85/17 Window · 3-Step 0.30"]
    D -->|"POST /free<br/>Release 35GB RAM"| E["Stage 3B: Standalone Decode<br/>VAEDecodeTiled 1088p"]
    E --> F["Stage 4: 4K Delivery<br/>RIFE 4.26 (48fps) + RelayVSR x2<br/>(3840×2176 / 2176×3840)"]
```

### 실제 출력 비교: 608p 1차 생성과 RelayVSR 4K 출력

![608p와 4K 화질 비교](docs/images/04_quality_comparison_4k.png)

---

## AddGuide 모션 전이(캐릭터와 장면 교체)

이 스킬은 레퍼런스만 사용하는 생성 방식(Ref2VA)과 함께 실전 제작용 **AddGuide 모션 전이** 워크플로(`workflows/05_addguide_motion_transfer.json`)를 제공합니다. 어떤 원본 영상이든 춤이나 액션의 타이밍, 손동작, 카메라 구도를 정확히 재현해 완전히 새로운 장면에서 원하는 캐릭터에 적용할 수 있습니다.

- **레퍼런스 이미지 3장(`MiniMaxH3ReferenceToVideo`)**:
  1. `<Picture 1>` **캐릭터 4면도** — 의상 질감과 신체 비율을 고정해 여러 각도에서 일관된 모습을 유지합니다.
  2. `<Picture 2>` **인물이 없는 장면 이미지** — 새로운 배경과 주변 조명을 지정해 원본의 어수선한 배경을 깔끔하게 교체합니다.
  3. `<Picture 3>` **캐릭터 얼굴 클로즈업** — 얼굴의 비율을 정밀하게 고정합니다.
- **머리를 마스킹한 모션 가이드(`MiniMaxH3AddGuide`)**: 프레임 수를 `17n+5`에 맞춘 24 fps 원본 영상을 0번 프레임부터 입력합니다. 머리를 마스킹해 원본 출연자의 얼굴 특징이 결과에 섞이지 않도록 하면서 손과 어깨의 움직임, 동작의 리듬을 정확히 유지합니다. `minimax_h3_motion_transfer_v1.0_ref2va.safetensors` + 10Eros PRISM2(LCM 6스텝)를 사용합니다.
- **4K로 바로 업그레이드**: 1단계에서 생성한 동작이 검토를 통과하면 저장된 잠재 표현 체크포인트를 `--stage hd4k`로 불러와 동일한 **3D 잠재 표현 기반 1088p 생성 → VRAM 16 GB 대응 분할 2차 생성 → RIFE 4.26 + RelayVSR 4K48** 파이프라인을 실행합니다.

### 원본 영상과 Flichara 모션 전이 비교(4K 출력)

<div align="center">

![원본 영상과 Flichara 4K 모션 전이 비교](docs/images/05_motion_transfer_demo.gif)

*왼쪽: 가공하지 않은 원본 영상(어수선한 배경, 다른 출연자) · 오른쪽: AddGuide + 4K48 파이프라인으로 캐릭터와 장면을 교체한 결과. 손동작, 자세, 타이밍이 원본과 정확히 일치합니다.*

</div>

---

## 지원 플랫폼 및 하드웨어 사양

<a id="supported-platforms"></a>

### 지원 플랫폼
| 운영체제 | 로컬 NVIDIA GPU | 원격 ComfyUI(`--comfy-url`) | 참고 |
| :--- | :---: | :---: | :--- |
| **Windows 10/11** | ✅ 완전 지원 | ✅ 지원 | 모델은 NVMe SSD에 저장하는 것을 권장합니다(로드 시간 `~17s`, HDD는 `~115s`) |
| **Linux / Colab / 클라우드** | ✅ 완전 지원 | ✅ 지원 | NVIDIA L4(24G), A100, RTX 4090/5070 Ti에서 테스트 완료 |
| **macOS(Apple Silicon)** | — | ✅ 완전 지원 | SSH 터널을 통해 Windows, Linux 또는 Colab에서 실행 중인 ComfyUI에 연결 가능 |

<a id="hardware-tiers"></a>

### VRAM 용량별 구성
| VRAM 용량 | 권장 프로필 | 사용 가능한 기능 |
| :--- | :--- | :--- |
| **VRAM 24 GB 이상**(`3090 / 4090 / 5090 / L4 / A100`) | 전체 공정 고속 처리 | 전체 4단계, AddGuide 모션 전이, 4K 48 fps 출력 |
| **VRAM 16 GB**(`4070 Ti Super / 5070 Ti`) | **16 GB VRAM 대응 프로필(기본값)** | `SolAttn int8`, `LowVRAMAttention(8)`, `85/17` 분할 2차 처리 및 별도 디코딩으로 전체 4단계 실행 |
| **VRAM 16 GB 미만**(`8G / 12G`) | 로컬 미리보기와 클라우드 병행 | 1단계는 로컬에서 미리 보고, 1088p/4K 처리에는 `--comfy-url`로 클라우드 또는 Colab GPU에 연결 |

---

## Flichara AI로 캐릭터 일관성 유지

MiniMax H3 Ref2VA와 AddGuide 모션 전이에서는 깔끔하고 화면 비율이 통일된 레퍼런스 시트가 중요합니다. 화면 비율이 맞지 않는 인물 사진 한 장만 사용하면 캐릭터가 몸을 돌릴 때 얼굴이 달라지거나, 배경 위에 오려 붙인 것처럼 보일 수 있습니다.

**[Flichara AI](https://flichara.com)**를 사용하면 실제 제작에 바로 투입할 수 있는 레퍼런스 자료를 몇 초 만에 준비할 수 있습니다.
- **캐릭터 4면도 및 턴어라운드 시트** — 정면, 측면, 후면, 클로즈업에서 캐릭터의 비율을 일관되게 유지하고, 화면 비율을 `16:9` 또는 `9:16`으로 통일합니다.
- **원클릭 의상 교체** — 엄선된 의상 약 1,000벌 중에서 선택해 캐릭터의 얼굴을 그대로 유지하면서 옷을 바꿀 수 있습니다.
- **체형 및 체중 조절** — 동일한 얼굴을 유지한 채 6가지 체형과 4단계 체중(`45 / 52 / 58 / 66 kg`)을 조합할 수 있습니다.
- **포즈 마네킹 768종** — 포즈와 모션 전이의 레퍼런스로 바로 쓸 수 있습니다.
- **기본 MCP 연동** — Flichara AI를 Claude Code, Cursor 또는 Codex에 직접 연결해 제작용 자료를 자동으로 일괄 생성할 수 있습니다.

---

## 저장소 구조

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

## 라이선스

워크플로 구성, 스크립트, 문서는 **MIT 라이선스**로 배포됩니다. 서드파티 모델 가중치(MiniMax H3, 10Eros PRISM2, Latent Upscaler 3D, RelayVSR, RIFE)에는 Hugging Face에서 각 배포자가 명시한 라이선스가 적용됩니다.
