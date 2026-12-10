<div align="center">

# Flichara Motion Transfer · MiniMax H3 4K 에이전트 스킬

**AI 코딩 에이전트를 로컬 MiniMax H3 4K 영상 제작 및 모션 전이 스튜디오로 활용하세요. 16 GB VRAM에서도 실행됩니다.**

설치형 에이전트 스킬 · 자동 환경 진단 및 모델 설정 · 4단계 1088p/4K 파이프라인 · AddGuide 캐릭터·장면 교체 모션 전이

[![Platform](https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-2563EB?style=flat-square)](#supported-platforms)
[![VRAM](https://img.shields.io/badge/VRAM-16GB%20%7C%2024GB%2B-10B981?style=flat-square)](#hardware-tiers)
[![Pipeline](https://img.shields.io/badge/Pipeline-4%20Stages%20%C2%B7%201088p%20%E2%86%92%204K48-0F172A?style=flat-square)](#how-it-works)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-7C3AED?style=flat-square)](#quick-install)
[![Powered by Flichara AI](https://img.shields.io/badge/Character%20Studio%20%26%20MCP-Flichara%20AI-EF4444?style=flat-square)](https://flichara.com)
[![License](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)](#license)

![Flichara MiniMax H3 4K 파이프라인](docs/images/01_hero_pipeline.png)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

[중국어 그림 가이드](docs/使用教程_图文版.md) · [Flichara AI Studio](https://flichara.com) · [워크플로 JSON](workflows/) · [프롬프트 템플릿](templates/)

</div>

---

## 어떤 스킬인가요?

ComfyUI에서 **MiniMax H3**를 로컬로 실행할 때 크리에이터의 90%는 쓸 만한 장면을 하나 얻기도 전에 다음과 같은 문제에 부딪힙니다.
- 커스텀 노드(`T8`, `SolAttn`, `RelayVSR`)가 누락되어 캔버스에 원인을 알기 어려운 빨간 상자가 표시됩니다.
- 46 GB에 달하는 모델이 여러 Hugging Face 저장소에 흩어져 있어 하위 디렉터리를 잘못 지정하기 쉽습니다.
- VRAM 16 GB, 시스템 RAM 32 GB인 머신에서 1080p나 4K를 디코딩하는 순간 메모리 부족(OOM)으로 실행이 중단됩니다.
- Ref2VA에 조건에 맞지 않는 인물 사진 한 장을 입력하면 캐릭터가 몸을 돌릴 때 얼굴이 바뀌거나 배경에 붙여 놓은 듯 보입니다.

**`flichara-motion-transfer`**는 실제 제작에서 검증한 **16 GB VRAM용 4단계 4K 파이프라인**과 **AddGuide 캐릭터·장면 교체 모션 전이**를 표준 **에이전트 스킬**로 패키징해 전체 작업을 지원합니다. `SKILL.md`, 외부 의존성 없는 Python 스크립트, 정리된 ComfyUI API 그래프, 프롬프트 템플릿으로 구성됩니다.

AI 에이전트(**Claude Code**, **Cursor**, **Codex**, **Antigravity**)에 설치하면 다음 네 가지 작업을 맡길 수 있습니다.

1. **자동 환경 진단(`scripts/check_env.py`)** — 운영체제, NVIDIA GPU 및 VRAM 용량, 시스템 RAM, 여유 디스크 공간, ComfyUI 경로와 API 상태, 커스텀 노드, 필수 모델을 확인합니다. **별도의 pip 패키지가 필요 없습니다**.
2. **누락된 구성 요소 자동 설치(`scripts/install_missing.py`)** — 사용자 확인을 받은 뒤 누락된 커스텀 노드를 복제하고 Hugging Face 가중치를 올바른 ComfyUI 디렉터리에 다운로드합니다. 중단된 다운로드를 안전하게 이어받을 수 있으며, 중국 본토에서는 `--hf-mirror`로 다운로드 속도를 높일 수 있습니다.
3. **4단계 4K 생성 안내(`scripts/run_pipeline.py`)** — 6스텝 미리보기를 빠르게 생성하고 네이티브 잠재 표현 체크포인트를 저장한 뒤, 사용자가 영상을 확인할 때까지 대기합니다. 승인 후 **3D 잠재 공간에서 1088p로 업스케일 → 16 GB VRAM용 저노이즈 분할 2차 처리(저장과 디코딩 분리) → RelayVSR 4K**를 자동으로 실행합니다.
4. **AddGuide 캐릭터·장면 교체 모션 전이** — 소스 영상의 안무, 손가락 동작, 카메라 프레이밍을 새 장면 속 내 캐릭터에 그대로 옮긴 뒤 동일한 4K 파이프라인으로 처리합니다.

---

<a id="quick-install"></a>
## 60초 설치(AI 에이전트에 복사해 붙여넣기)

노드를 찾아다니거나 JSON을 편집하거나 모델 폴더를 추측할 필요가 없습니다. 아래 프롬프트를 **Claude Code**, **Cursor**, **Codex**, **Antigravity** 중 하나에 그대로 붙여넣으세요.

```text
https://github.com/vampierk/flichara-motion-transfer 에서 에이전트 스킬 `flichara-motion-transfer`를 설치하고 활성화해 주세요.
설치가 끝나면 바로 SKILL.md의 1단계에 따라 `python3 scripts/check_env.py`를 실행해 제 컴퓨터와 ComfyUI 환경을 점검해 주세요. 준비된 항목과 누락된 항목을 목록으로 알려 주고, 누락된 노드나 모델을 설치하기 전에 제 확인을 받아 주세요. 준비가 모두 끝나면 첫 테스트 실행을 안내해 주세요.
```

### 수동 설치(선택 사항)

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
## 작동 방식(16 GB VRAM용 4단계 4K 파이프라인)

<p align="center">
  <img src="docs/images/02_architecture_vertical.png" alt="4-Stage MiniMax H3 4K48 Pipeline Architecture" width="680" />
</p>

각 단계의 역할은 명확합니다. **1단계에서는 반드시 일시 정지해 사용자가 미리보기를 검토합니다**. 결과가 좋지 않은 시드에 1088p나 4K GPU 처리 시간을 쓰지 않아도 됩니다.

| 단계 및 해상도 | 워크플로 | 주요 설정 | 용도 |
| :--- | :--- | :--- | :--- |
| **1 · 1차 생성**<br>`1088×608` · `608×1088` | [01_ref2va](workflows/01_ref2va_first_pass.json)<br>[05_addguide](workflows/05_addguide_motion_transfer.json) | 10Eros PRISM2 (int8HQ) · LCM 6스텝 · 네이티브 잠재 체크포인트 저장 | 약 100초 만에 미리보기를 생성해 업스케일 전에 구도, 연기, 얼굴 일관성 확인 |
| **2 · 3D 잠재 공간 업스케일**<br>`1920×1088` · `1088×1920` | [02_latent_3d](workflows/02_latent_upscale_3d.json) | 3D Latent Upscaler (fp16) (`honor_dimensions_exp`) | 3D 잠재 공간에서 직접 해상도를 높여 픽셀 보간으로 인한 흐림 방지 |
| **3A · 분할 HD 2차 처리(저장)**<br>`1920×1088` · `1088×1920` | [03a_hd_save](workflows/03a_hd_second_pass_save.json) | SolAttn (int8) + LowVRAM(8) + ChunkFFN(8) + 시간 창 `85/17` · **공간 방향은 프레임 전체 처리(타일 경계선 없음)** · 3스텝 · `denoise=0.30` · `locked_input_audio` | 16 GB VRAM에서 자연스러운 무광 피부의 모공과 속눈썹, 옷감 질감을 살리고 잠재 표현 체크포인트를 저장해 다음 단계에서 디코딩 |
| **3B · 독립 1088p 디코딩**<br>`1920×1088` · `1088×1920` | [03b_decode](workflows/03b_hd_second_pass_decode.json) | `POST /free`를 호출해 확산 모델과 텍스트 인코더가 쓰던 RAM 약 35 GB를 확보한 뒤 `VAEDecodeTiled`(`temporal_size=16`) 실행 | 시스템 RAM이 32~52 GB인 환경에서 1088p VAE 디코딩 중 발생하는 메모리 부족 오류 방지 |
| **4 · 4K48 최종 출력**<br>`3840×2176` · `2176×3840` | [04_relayvsr](workflows/04_relayvsr_4k.json) | RelayVSR ×2 (`detail=0.1`) + 선택 사항인 `RIFE 4.26` 2배 프레임 보간(`24→48fps`) | 과도한 샤프닝으로 생기는 인공적인 질감 없이 선명하고 자연스러운 4K 영상 출력 |

### 캐릭터 일관성을 유지하는 규칙

1. **프로젝트와 화면비가 같은 4면 레퍼런스 시트** — H3는 화면비가 다른 참조 이미지를 잘라냅니다. `16:9` 프로젝트에는 중성 회색 배경에 정면, 측면, 후면, 얼굴 클로즈업을 담은 `16:9` 시트를 입력해 몸을 돌리거나 얼굴을 클로즈업할 때도 같은 얼굴을 유지합니다.
2. **일관된 환경광과 자연스러운 무광 피부** — 프롬프트 템플릿은 장면 조명을 통일하고 `Natural matte skin with fine real texture, no oily shine`을 지정합니다.
3. **금지어 준수** — 뷰티 표현(`glow`, `porcelain`, `dewy`, `beauty filter`는 얼굴을 번들거리고 인공적으로 만듭니다)과 조명 장비 이름(`softbox`, `reflector`, `light stand`를 쓰면 H3가 장면 안에 장비를 그려 넣습니다)을 피합니다.
4. **화면 안의 인원수 명시** — 각 `[Shot]`에 `Only one person is in frame` 또는 `exactly two people in frame`을 지정합니다. 화면 밖 인물은 시선 방향으로만 표현해 의도치 않게 프레임에 들어오지 않도록 합니다.

### 실제 출력 비교: 608p 1차 생성과 RelayVSR 4K 결과물

![608p와 4K 비교](docs/images/04_quality_comparison_4k.png)

---

## AddGuide 모션 전이(캐릭터·장면 교체)

참조 이미지만 사용하는 Ref2VA와 함께, 실제 제작에 쓰는 **AddGuide 모션 전이** 파이프라인(`workflows/05_addguide_motion_transfer.json`)을 제공합니다. 소스 영상의 안무, 손가락 동작, 손목 각도, 카메라 프레이밍을 **새로운 장면** 속 **내 캐릭터**에 정확히 옮길 수 있습니다.

- **참조 이미지 3장(`MiniMaxH3ReferenceToVideo`)**
  1. `<Picture 1>` **캐릭터 4면 시트** — 의상 질감과 신체 비율, 측면과 후면의 일관성을 유지합니다.
  2. `<Picture 2>` **인물이 없는 대상 장면** — 새 환경과 환경광을 제공해 원본의 복잡한 배경을 깔끔하게 교체합니다.
  3. `<Picture 3>` **캐릭터 얼굴 클로즈업** — 얼굴의 세부 비율을 정확하게 유지합니다.
- **머리를 마스킹한 모션 가이드(`MiniMaxH3AddGuide`)** — 프레임 수를 `17n+5`에 맞춘 `24 fps` 소스 영상에서 머리를 마스킹해 0번 프레임부터 입력합니다. 원본 인물의 얼굴 특징이 섞이는 것을 막으면서 손과 어깨의 움직임, 동작의 리듬을 유지합니다. `minimax_h3_motion_transfer_v1.0_ref2va.safetensors` + `10Eros PRISM2`(LCM 6스텝)를 사용합니다.
- **4K48로 바로 업그레이드** — 1단계 동작을 검토한 뒤 `--stage hd4k`로 저장된 잠재 표현 체크포인트를 재사용해 같은 **3D 잠재 공간 1088p 업스케일 → 16 GB VRAM용 분할 2차 처리 → RIFE 4.26 + RelayVSR 4K48** 파이프라인을 실행합니다.

### 전체 너비 16:9 데모: 참조 입력 · 원본 영상 · Flichara 4K48 출력

https://github.com/user-attachments/assets/de503609-e2fe-4cb8-84e9-a32ff26fd568

*왼쪽: Flichara 캐릭터 4면 시트와 인물이 없는 대상 장면 · 가운데: 원본 영상 · 오른쪽: AddGuide로 캐릭터와 장면을 교체한 4K48 결과. 손가락 동작과 손목 회전, 동작의 박자까지 원본과 일치합니다.*

---

## Flichara AI로 일관된 캐릭터 에셋 준비하기

Ref2VA와 모션 전이에서 캐릭터의 외형을 유지하는 데 가장 큰 영향을 주는 요소는 **캐릭터 시트의 품질과 시점 구성**입니다. **[Flichara AI](https://flichara.com)**는 로컬 AI 영상 파이프라인에 투입할 캐릭터 에셋을 준비하기 위한 스튜디오입니다.

### 1. 캐릭터 합성 스튜디오(`flichara.com/studio`)
얼굴 참조 이미지를 업로드하고 의상을 선택하거나 업로드하면 중성 회색 배경의 **얼굴 클로즈업 + 전신 3면 시트**를 생성해 MiniMax H3에 바로 입력할 수 있습니다.

![Flichara AI 캐릭터 합성 스튜디오](docs/images/flichara_studio_compose.png)

### 2. 이미지 한 장으로 4면 시트 생성(`flichara.com/reference-sheet`)
인물 사진이나 상반신 사진 한 장을 넣으면 얼굴과 신체 비율을 유지한 **2K, 3:2 화면비의 4면 시트**(정면 얼굴 클로즈업과 정면·측면·후면 전신)를 자동으로 생성합니다.

![Flichara AI 이미지 한 장으로 4면 시트 생성](docs/images/flichara_single_to_4view.png)

### 3. 엄선된 의상 라이브러리, 체형·체중 조절, MCP 자동화
**엄선된 의상 약 1,000벌** 중에서 골라 입히고, 같은 얼굴에 **6가지 체형 × 4단계 체중(`45 / 52 / 58 / 66 kg`)**을 적용할 수 있습니다. **포즈 지정용 마네킹 768개**를 둘러보거나 **Flichara MCP**를 Claude Code, Cursor, Codex에 직접 연결해 에셋을 자동으로 일괄 생성할 수 있습니다.

![Flichara AI 의상 라이브러리](docs/images/flichara_outfit_library.png)

### 4. 연동 MCP 플러그인(`flichara-marketplace`) — 이미지 생성 방식 자동 안내
AI 에이전트에 **이미지 생성 기능이 없어도 작업을 이어가고 싶거나**, 채팅에서 바로 **Flichara AI MCP**와 에이전트에 내장된 이미지 생성 도구 중 하나를 선택하고 싶다면 공식 연동 플러그인 [**`vampierk/flichara-marketplace`**](https://github.com/vampierk/flichara-marketplace)을 설치하세요. 원격 HTTP MCP(`https://flichara.com/mcp`)를 사용하므로 로컬에 별도로 설치해야 할 의존성이 없습니다.

```bash
# Codex
codex plugin marketplace add https://github.com/vampierk/flichara-marketplace.git --ref main
codex plugin add flichara@flichara

# Claude Code
/plugin marketplace add vampierk/flichara-marketplace
/plugin install flichara@flichara
```

- **이미지 생성 기능이 없는 에이전트**: 작업을 계속할 수 있도록 `SKILL.md`가 `flichara` MCP 플러그인을 활성화하거나 `flichara.com` 웹 스튜디오를 열도록 자동으로 안내합니다.
- **이미지 생성 기능이 내장된 에이전트**: 새 캐릭터 4면 시트나 장면 이미지가 필요한 단계마다 에이전트가 **Flichara AI MCP**, **내장 이미지 생성 기능**, **로컬 파일** 중 무엇을 사용할지 묻습니다.
- **과금 안내**: Flichara MCP는 유료 크레딧을 사용하는 모델(`GPT Image 2.6` / `Seedream 5.0 Pro`)을 제공하며, 생성에 실패하면 크레딧이 자동으로 환불됩니다. MCP는 무료 모델을 지원하지 않으므로 웹에서 무료 모델을 이용하려면 `open_charaforge`를 호출하거나 [flichara.com](https://flichara.com)에 접속하세요.

---

## 출력 파일 구성

`scripts/run_pipeline.py`를 실행하면 모든 산출물이 `--out`으로 지정한 폴더에 정리됩니다.

```text
my_shot_output/
├── 01_first_1088x608.mp4          # Stage 1 fast preview (review before upscaling!)
├── 02_latent_1920x1088.mp4        # Stage 2 3D latent upscale decode
├── 03_second_1920x1088.mp4        # Stage 3B 1088p chunked low-noise second pass
├── 04_final_4K.mp4                # Stage 4 RelayVSR x2 4K final delivery
└── pipeline_state.json            # Saved latent checkpoint names & SHA256 hashes
```

**6개 섹션으로 구성된 Ref2VA 프롬프트** 예시(`examples/sample_prompt_tokyo_16x9.txt`).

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

## 작업에 맞게 워크플로 수정하기

구성 요소는 Markdown, JSON, 표준 라이브러리만 사용하는 Python으로 작성되어 있습니다. 어느 부분을 수정하든 에이전트에 즉시 반영됩니다.

| 레이어 | 편집할 파일 | 변경 가능한 항목 |
| :--- | :--- | :--- |
| **프롬프트 규칙** | `templates/ref2va-prompt-template.md`<br>`templates/addguide-prompt-template.md` | 시각 스타일 접두부, 조명 규칙, 카메라 용어, 금지어, 대사 형식 |
| **워크플로 매개변수** | `workflows/*.json` | 기본 시드, 스텝 수, 시간 창(`85/17`), 2차 처리의 `denoise`(`0.30`), RelayVSR의 `detail`(`0.1`) |
| **모델 및 노드 목록** | `scripts/check_env.py`<br>`scripts/install_missing.py` | 기본 체크포인트 교체, 커스텀 LoRA 추가(격렬한 전투나 물 표현에 적합한 20스텝 V2 Hybrid 등), 특정 Hugging Face 저장소 고정 |
| **에이전트 동작** | `SKILL.md` | 사용자 검토 시점, 에셋 자동 준비 지시, Flichara MCP 연동 단계 |

### 자주 쓰는 사용자 설정 네 가지
1. **9:16 세로형 숏드라마로 전환** — `scripts/run_pipeline.py`에 `--aspect 9:16`을 전달하면 1단계는 `608×1088`, 2·3단계는 `1088×1920`, 4단계는 `2176×3840`으로 자동 전환됩니다.
2. **격렬한 액션·전투·비 장면** — `workflows/01_ref2va_first_pass.json`의 1단계 모델을 Singularity V2 Hybrid + Turbo 20스텝으로 교체하면 물방울과 빠른 무술 동작이 선명해집니다.
3. **하드 컷을 보존하며 RIFE로 48 fps 보간** — 4단계 RelayVSR 전에 하드 컷 프레임 번호를 기준으로 클립을 나누고, 샷별로 `RIFE 4.26` 2배 보간을 실행해 컷 경계에서 서로 다른 프레임이 섞여 잔상이 생기는 것을 방지합니다.
4. **Flichara MCP로 에셋 일괄 생성 자동화** — [Flichara AI](https://flichara.com) MCP를 에이전트에 연결해 `run_pipeline.py`를 호출하기 전에 캐릭터 4면 시트와 의상 변형을 자동으로 생성합니다.

---

<a id="supported-platforms"></a>
## 지원 플랫폼, 하드웨어 등급, 필수 모델

### 지원 플랫폼
| 운영체제 | 로컬 NVIDIA GPU | 원격 ComfyUI(`--comfy-url`) | 참고 사항 |
| :--- | :---: | :---: | :--- |
| **Windows 10/11** | ✅ 완전 지원 | ✅ 지원 | **모델은 NVMe SSD에 저장**. 19.3 GB 체크포인트 로드 시간은 NVMe에서 `~17s`, 기계식 HDD에서 `~115s` |
| **Linux / Colab / 클라우드** | ✅ 완전 지원 | ✅ 지원 | NVIDIA L4(24 GB), A100, RTX 4090 / 5070 Ti에서 검증 |
| **macOS (Apple Silicon)** | — | ✅ 완전 지원 | 에이전트는 로컬에서 실행하고 GPU 작업은 SSH 터널을 통해 Windows, Linux 또는 Colab으로 전달 |

<a id="hardware-tiers"></a>
### 하드웨어 등급
| VRAM 용량 | 권장 프로필 | 실행 가능한 작업 |
| :--- | :--- | :--- |
| **VRAM 24 GB 이상**(`3090 / 4090 / 5090 / L4 / A100`) | 고속 전체 파이프라인 | 4단계 전체, AddGuide 모션 전이, 4K48 출력을 원활하게 실행 |
| **VRAM 16 GB**(`4070 Ti Super / 5070 Ti`) | **16 GB VRAM용 프로필(기본값)** | `SolAttn int8` + `LowVRAMAttention(8)` + `85/17` 시간 분할, 저장·디코딩 분리로 4단계 전체 실행 |
| **VRAM 16 GB 미만**(`8G / 12G`) | 로컬 미리보기 + 클라우드 | 1단계 미리보기는 로컬에서 생성하고 1088p/4K 작업은 `--comfy-url`로 클라우드 또는 Colab GPU에 연결 |

### 필수 모델(총 약 46 GB, `install_missing.py`로 자동 설치)
| 하위 디렉터리 및 파일 이름 | 크기 | 역할 |
| :--- | :---: | :--- |
| `diffusion_models/`<br>`10Eros_Max_SingularityV2_PRISM2_PikaFlex_0.85_int8HQ.safetensors` | ~19.3 GB | H3 PRISM2 6스텝 영상·음성 생성 메인 모델 |
| `text_encoders/`<br>`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | ~15.0 GB | Qwen3VL-32B 멀티모달 텍스트 인코더 |
| `vae/`<br>`minimax_h3_video_vae_fp16.safetensors` | ~5.0 GB | MiniMax H3 영상 VAE |
| `vae/`<br>`minimax_h3_audio_vae_fp32.safetensors` | ~0.6 GB | MiniMax H3 오디오 VAE |
| `latent_upscale_models/`<br>`minimax_h3_latent_upscaler_3d_fp16.safetensors` | ~0.7 GB | 3D 잠재 공간 업스케일러(608p → 1088p) |
| `diffusion_models/`<br>`relayvsr_x2_lightx2v_int8_convrot.safetensors` | ~5.2 GB | RelayVSR 2배 4K 초해상도 |
| `vae/`<br>`relayvsr_flash_vae_x2_fp32.safetensors` | ~0.13 GB | RelayVSR Flash VAE |
| `loras/` *(모션 전이)*<br>`minimax_h3_motion_transfer_v1.0_ref2va.safetensors` | ~0.6 GB | AddGuide 모션 전이 LoRA |

---

## 저장소 구조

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

## 제약 사항과 트레이드오프

- **모델 가중치는 별도 다운로드** — 약 46 GB의 모델 가중치는 사용자 확인 후 `scripts/install_missing.py`가 Hugging Face 원본 저장소에서 직접 다운로드합니다. `--hf-mirror`도 지원합니다.
- **1088p 디코딩에는 시스템 RAM이 중요** — RAM이 32~52 GB인 머신에서는 ComfyUI를 `--cache-none`으로 시작하고, 항상 `03a`(잠재 표현 저장) → `/free` → `03b`(독립 디코딩) 순서를 사용합니다. 1088p VAE 디코딩 전에 확산 모델과 CLIP 모델이 점유한 약 35 GB의 RAM을 확보할 수 있습니다.
- **NVMe SSD 사용 권장** — 19.3 GB 체크포인트를 기계식 HDD에 두면 로드할 때마다 약 100초 더 걸립니다. NVMe SSD로 옮기면 약 17초 만에 로드할 수 있습니다.
- **안전성을 고려한 설계** — 사용자 파일을 삭제하거나 다운로드한 모델을 덮어쓰지 않으며, 실행 중인 다른 ComfyUI 작업을 중단하지 않고 큐에 작업을 추가합니다.

---

<a id="license"></a>
## 라이선스

워크플로 구성, 스크립트, 문서는 **MIT 라이선스**로 배포됩니다. 서드파티 모델 가중치(MiniMax H3, 10Eros PRISM2, Latent Upscaler 3D, RelayVSR, RIFE)에는 Hugging Face 원본 저장소의 각 라이선스가 적용됩니다.

---

<div align="center">

## 캐릭터의 일관성을 살리는 AI 영상 제작

### **[Flichara AI · flichara.com](https://flichara.com)**

**캐릭터 4면 시트 · 원클릭 의상 1,000벌 이상 · 6가지 체형 × 4단계 체중 · 포즈 마네킹 768개 · MCP 자동화**

`#MiniMaxH3` · `#ComfyUI` · `#MotionTransfer` · `#AIShortDrama` · `#AgentSkill` · `#MCP` · `#FlicharaAI`

<sub>이 워크플로로 ComfyUI 문제를 해결하는 데 드는 시간을 절약했다면, 저장소에 별을 눌러 주세요 ⭐️</sub>

</div>
