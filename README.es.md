<div align="center">

# Flichara Motion Transfer · Habilidad de agente para MiniMax H3 en 4K

**Convierte cualquier agente de programación con IA en tu estudio local de vídeo 4K y transferencia de movimiento con MiniMax H3, compatible con 16 GB de VRAM**

Habilidad instalable para agentes · Diagnóstico del entorno y configuración automática de modelos · Flujo de 4 etapas en 1088p/4K · Transferencia de movimiento con AddGuide para sustituir personajes y escenas

[![Platform](https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-2563EB?style=flat-square)](#supported-platforms)
[![VRAM](https://img.shields.io/badge/VRAM-16GB%20%7C%2024GB%2B-10B981?style=flat-square)](#hardware-tiers)
[![Pipeline](https://img.shields.io/badge/Pipeline-4%20Stages%20%C2%B7%201088p%20%E2%86%92%204K48-0F172A?style=flat-square)](#how-it-works)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-7C3AED?style=flat-square)](#quick-install)
[![Powered by Flichara AI](https://img.shields.io/badge/Character%20Studio%20%26%20MCP-Flichara%20AI-EF4444?style=flat-square)](https://flichara.com)
[![License](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)](#license)

![Flujo de trabajo 4K de Flichara con MiniMax H3](docs/images/01_hero_pipeline.png)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

[Guía ilustrada en chino](docs/使用教程_图文版.md) · [Flichara AI Studio](https://flichara.com) · [Flujos de trabajo en JSON](workflows/) · [Plantillas de prompts](templates/)

</div>

---

## ¿Qué es?

Al ejecutar **MiniMax H3** en local con ComfyUI, el 90 % de los creadores se topa con problemas antes de conseguir un plano aprovechable:
- Faltan nodos personalizados (`T8`, `SolAttn`, `RelayVSR`) y aparecen recuadros rojos difíciles de interpretar en el lienzo.
- Los 46 GB de modelos están repartidos entre varios repositorios de Hugging Face y es fácil colocarlos en subdirectorios equivocados.
- Los equipos con 16 GB de VRAM y 32 GB de RAM fallan por falta de memoria (OOM) en cuanto intentan decodificar a 1080p o 4K.
- Al usar en Ref2VA un único retrato que no encaja con el proyecto, los personajes cambian de cara al girar o parecen pegados sobre el fondo.

**`flichara-motion-transfer`** cubre todo el proceso al reunir nuestro **flujo 4K de 4 etapas compatible con 16 GB de VRAM** y la **transferencia de movimiento con AddGuide para sustituir personajes y escenas** en una **habilidad de agente** estándar. Ambos flujos se han probado en producción. La habilidad incluye `SKILL.md`, scripts de Python sin dependencias externas, grafos depurados para la API de ComfyUI y plantillas de prompts.

Una vez instalada la habilidad en tu agente de IA (**Claude Code**, **Cursor**, **Codex** o **Antigravity**), puedes delegar cuatro tareas:

1. **Diagnóstico automático (`scripts/check_env.py`)** — Comprueba el sistema operativo, la GPU NVIDIA y su capacidad de VRAM, la RAM del sistema, el espacio libre en disco, la ruta y el estado de la API de ComfyUI, los nodos personalizados y los modelos requeridos, **sin instalar dependencias con pip**.
2. **Instalación automática de componentes faltantes (`scripts/install_missing.py`)** — Con tu confirmación, clona los nodos que falten y descarga los pesos de Hugging Face en los directorios correctos de ComfyUI. Permite reanudar descargas de forma segura y acelerarlas en China continental con `--hf-mirror`.
3. **Generación 4K guiada en 4 etapas (`scripts/run_pipeline.py`)** — Genera vistas previas rápidas en 6 pasos y guarda checkpoints latentes en formato nativo. Tras tu aprobación visual, ejecuta automáticamente **escalado latente 3D a 1088p → segunda pasada de bajo ruido por bloques para 16 GB de VRAM (guardado y decodificación separados) → RelayVSR a 4K**.
4. **Transferencia de movimiento con AddGuide para sustituir personajes y escenas** — Traslada fielmente la coreografía, los gestos de los dedos y el encuadre de cualquier vídeo de origen a tu propio personaje en una escena nueva y pasa el resultado directamente al mismo flujo 4K.

---

<a id="quick-install"></a>
## Instalación en 60 segundos (copia y pega en tu agente de IA)

El agente se encarga de buscar los nodos, editar los JSON y localizar las carpetas de los modelos. Copia este prompt y pégalo directamente en **Claude Code**, **Cursor**, **Codex** o **Antigravity**:

```text
Usa el repositorio https://github.com/vampierk/flichara-motion-transfer para instalar y activar la habilidad de agente `flichara-motion-transfer`.
En cuanto termine la instalación, sigue la fase 1 de SKILL.md y ejecuta `python3 scripts/check_env.py` para revisar mi equipo y mi entorno de ComfyUI. Enumera qué está listo y qué falta, pídeme confirmación antes de instalar los nodos o modelos que falten y guíame en la primera prueba cuando todo esté preparado.
```

### Instalación manual (opcional)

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
## Cómo funciona (arquitectura 4K de 4 etapas para 16 GB de VRAM)

<p align="center">
  <img src="docs/images/02_architecture_vertical.png" alt="4-Stage MiniMax H3 4K48 Pipeline Architecture" width="680" />
</p>

Cada etapa tiene una función definida. **La etapa 1 siempre se detiene para que revises la vista previa**, así evitas gastar tiempo de GPU en procesar a 1088p o 4K una semilla que dio un mal resultado.

| Etapa y resolución | Flujo de trabajo | Configuración clave | Finalidad |
| :--- | :--- | :--- | :--- |
| **1 · Primera pasada**<br>`1088×608` · `608×1088` | [01_ref2va](workflows/01_ref2va_first_pass.json)<br>[05_addguide](workflows/05_addguide_motion_transfer.json) | 10Eros PRISM2 (int8HQ) · LCM en 6 pasos · Guarda el checkpoint latente en formato nativo | Genera una vista previa en unos 100 segundos para confirmar la composición, la interpretación y la coherencia del rostro antes de escalar |
| **2 · Escalado latente 3D**<br>`1920×1088` · `1088×1920` | [02_latent_3d](workflows/02_latent_upscale_3d.json) | 3D Latent Upscaler (fp16) (`honor_dimensions_exp`) | Aumenta la resolución directamente en el espacio latente 3D para evitar la pérdida de nitidez de la interpolación de píxeles |
| **3A · Segunda pasada HD por bloques (guardado)**<br>`1920×1088` · `1088×1920` | [03a_hd_save](workflows/03a_hd_second_pass_save.json) | SolAttn (int8) + LowVRAM(8) + ChunkFFN(8) + ventana temporal `85/17` · **Procesamiento espacial del fotograma completo (sin juntas entre mosaicos)** · 3 pasos · `denoise=0.30` · `locked_input_audio` | Recupera los poros de la piel mate, las pestañas y la textura del tejido con 16 GB de VRAM y guarda el checkpoint latente para decodificarlo más adelante |
| **3B · Decodificación independiente a 1088p**<br>`1920×1088` · `1088×1920` | [03b_decode](workflows/03b_hd_second_pass_decode.json) | Llama a `POST /free` para liberar unos 35 GB de RAM ocupados por el modelo de difusión y el codificador de texto. Después ejecuta `VAEDecodeTiled` (`temporal_size=16`) | Evita los fallos por falta de memoria durante la decodificación VAE a 1088p en equipos con 32–52 GB de RAM |
| **4 · Salida final en 4K48**<br>`3840×2176` · `2176×3840` | [04_relayvsr](workflows/04_relayvsr_4k.json) | RelayVSR ×2  (`detail=0.1`) + interpolación 2× opcional con `RIFE 4.26` (`24→48fps`) | Entrega un vídeo 4K nítido y natural, sin el aspecto plástico de un enfoque excesivo |

### Cómo mantener la coherencia de los personajes

1. **Hojas de referencia de cuatro vistas con la misma relación de aspecto** — H3 recorta las referencias que tienen otra proporción. Un proyecto en `16:9` debe usar una hoja en `16:9` con vistas frontal, lateral y posterior y un primer plano del rostro sobre fondo gris neutro. Así el rostro se mantiene al girar y en los primeros planos.
2. **Iluminación ambiental coherente y piel mate natural** — Las plantillas unifican la iluminación de la escena e incluyen la indicación `Natural matte skin with fine real texture, no oily shine`.
3. **Lista estricta de términos prohibidos** — Evita los términos de retoque estético (`glow`, `porcelain`, `dewy`, `beauty filter` dan a los rostros un aspecto graso y plástico) y los nombres de equipos de iluminación (`softbox`, `reflector`, `light stand` hacen que H3 dibuje los equipos en la escena).
4. **Número explícito de personas en cuadro** — Cada `[Shot]` fija el número con `Only one person is in frame` o `exactly two people in frame`. Indica la presencia de personas fuera de cuadro únicamente con la dirección de la mirada para que no entren por error.

### Comparación real: primera pasada a 608p y salida 4K de RelayVSR

![Comparación de 608p y 4K](docs/images/04_quality_comparison_4k.png)

---

## Transferencia de movimiento con AddGuide (sustitución de personaje y escena)

Además de la generación basada solo en referencias (Ref2VA), esta habilidad incluye nuestro flujo de producción de **transferencia de movimiento con AddGuide** (`workflows/05_addguide_motion_transfer.json`). Permite trasladar con precisión la coreografía, los gestos de los dedos, los ángulos de las muñecas y el encuadre de cualquier vídeo de origen a **tu propio personaje** en **una escena totalmente nueva**:

- **3 imágenes de referencia (`MiniMaxH3ReferenceToVideo`)**:
  1. `<Picture 1>` **Hoja de cuatro vistas del personaje** — Mantiene la textura del vestuario, las proporciones corporales y la coherencia de las vistas lateral y posterior.
  2. `<Picture 2>` **Escena de destino vacía** — Aporta el nuevo entorno y su luz ambiental para sustituir limpiamente un fondo de origen recargado.
  3. `<Picture 3>` **Primer plano del rostro del personaje** — Fija las proporciones exactas del rostro.
- **Guía de movimiento con máscara en la cabeza (`MiniMaxH3AddGuide`)** — Introduce desde el fotograma 0 el vídeo de origen a `24 fps`, ajustado a `17n+5` fotogramas y con la cabeza enmascarada. Así evita que se filtren rasgos del rostro original y conserva el movimiento de manos y hombros y su ritmo. Usa `minimax_h3_motion_transfer_v1.0_ref2va.safetensors` + `10Eros PRISM2` (LCM en 6 pasos).
- **Escalado directo a 4K48** — Tras aprobar el movimiento de la etapa 1, reutiliza el checkpoint latente con `--stage hd4k` para ejecutar el mismo flujo: **escalado latente 3D a 1088p → segunda pasada por bloques para 16 GB de VRAM → RIFE 4.26 + RelayVSR a 4K48**.

### Demostración 16:9 a ancho completo: referencias · vídeo original · salida 4K48 de Flichara

https://github.com/user-attachments/assets/de503609-e2fe-4cb8-84e9-a32ff26fd568

*Izquierda: hoja de cuatro vistas de Flichara y escena de destino vacía · Centro: vídeo original · Derecha: personaje y escena sustituidos con AddGuide y salida en 4K48. Se mantienen los movimientos de los dedos, los giros de muñeca y el ritmo del original.*

---

## Preparar referencias de personaje coherentes con Flichara AI

El factor que más influye en la coherencia visual de Ref2VA y de la transferencia de movimiento es **la calidad de la hoja del personaje y la variedad de ángulos que cubre**. Diseñamos **[Flichara AI](https://flichara.com)** para preparar los recursos de personaje que necesitan los flujos locales de vídeo con IA:

### 1. Estudio de composición de personajes (`flichara.com/studio`)
Sube una referencia del rostro y elige o sube un atuendo para generar una **hoja con un primer plano y tres vistas de cuerpo entero** sobre fondo gris neutro, lista para usar en MiniMax H3:

![Estudio de composición de personajes de Flichara AI](docs/images/flichara_studio_compose.png)

### 2. De una imagen a una hoja de cuatro vistas (`flichara.com/reference-sheet`)
Arrastra un retrato o una foto de medio cuerpo para generar automáticamente una **hoja de cuatro vistas en 2K con relación 3:2**: un primer plano frontal y tres vistas de cuerpo entero (frontal, lateral y posterior), conservando los rasgos faciales y las proporciones:

![De una imagen a cuatro vistas con Flichara AI](docs/images/flichara_single_to_4view.png)

### 3. Biblioteca de atuendos seleccionados, control de complexión y peso, y automatización con MCP
Cambia de vestuario con **casi 1.000 atuendos seleccionados**, configura **6 tipos de complexión × 4 niveles de peso (`45 / 52 / 58 / 66 kg`)** manteniendo el mismo rostro, explora **768 maniquíes de referencia para poses** o conecta **Flichara MCP** directamente a Claude Code, Cursor o Codex para generar recursos por lotes:

![Biblioteca de atuendos de Flichara AI](docs/images/flichara_outfit_library.png)

### 4. Complemento MCP (`flichara-marketplace`) — Selección guiada del método de generación de imágenes
Si tu agente de IA **no tiene un generador de imágenes integrado** y quieres que el flujo de trabajo siga adelante, o si prefieres elegir entre **Flichara AI MCP** y el generador integrado de tu agente directamente desde el chat, instala nuestro complemento oficial [**`vampierk/flichara-marketplace`**](https://github.com/vampierk/flichara-marketplace). Se conecta por HTTP al servidor MCP remoto (`https://flichara.com/mcp`) y no requiere dependencias locales.

```bash
# Codex
codex plugin marketplace add https://github.com/vampierk/flichara-marketplace.git --ref main
codex plugin add flichara@flichara

# Claude Code
/plugin marketplace add vampierk/flichara-marketplace
/plugin install flichara@flichara
```

- **Agente sin generación de imágenes**: `SKILL.md` te pide automáticamente que actives el complemento MCP `flichara` o que abras el estudio web de `flichara.com` para que puedas continuar.
- **Agente con generación de imágenes integrada**: cada vez que un paso requiere una nueva hoja de cuatro vistas de un personaje o una imagen de escena, el agente te pide que elijas entre **Flichara AI MCP**, el **generador de imágenes integrado** o **archivos locales**.
- **Facturación**: Flichara MCP usa modelos que consumen créditos de pago (`GPT Image 2.6` / `Seedream 5.0 Pro`). Si la generación falla, los créditos se devuelven automáticamente. MCP no admite modelos gratuitos. Para usar los modelos gratuitos de la web, llama a `open_charaforge` o visita [flichara.com](https://flichara.com).

---

## Archivos de salida

Al ejecutar `scripts/run_pipeline.py`, todos los archivos generados se organizan en la carpeta que indiques con `--out`:

```text
my_shot_output/
├── 01_first_1088x608.mp4          # Stage 1 fast preview (review before upscaling!)
├── 02_latent_1920x1088.mp4        # Stage 2 3D latent upscale decode
├── 03_second_1920x1088.mp4        # Stage 3B 1088p chunked low-noise second pass
├── 04_final_4K.mp4                # Stage 4 RelayVSR x2 4K final delivery
└── pipeline_state.json            # Saved latent checkpoint names & SHA256 hashes
```

Ejemplo de **prompt Ref2VA de 6 secciones** (`examples/sample_prompt_tokyo_16x9.txt`):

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

## Cómo adaptar el flujo de trabajo

Todo está escrito en Markdown, JSON y Python con la biblioteca estándar. El agente aplica de inmediato los cambios que hagas en cualquiera de estas capas:

| Capa | Archivos que puedes editar | Qué puedes cambiar |
| :--- | :--- | :--- |
| **Reglas del prompt** | `templates/ref2va-prompt-template.md`<br>`templates/addguide-prompt-template.md` | Prefijo de estilo visual, reglas de iluminación, terminología de cámara, términos prohibidos y formato de los diálogos |
| **Parámetros del flujo** | `workflows/*.json` | Semilla predeterminada, número de pasos, ventana temporal (`85/17`), `denoise` de la segunda pasada (`0.30`) y `detail` de RelayVSR (`0.1`) |
| **Inventario de modelos y nodos** | `scripts/check_env.py`<br>`scripts/install_missing.py` | Sustituir checkpoints base, añadir LoRA personalizados (por ejemplo, V2 Hybrid de 20 pasos para combates intensos o escenas con mucha agua) o fijar repositorios concretos de Hugging Face |
| **Comportamiento del agente** | `SKILL.md` | Puntos de revisión, instrucciones para preparar recursos automáticamente y pasos de integración de Flichara MCP |

### Cuatro personalizaciones habituales
1. **Cambiar al formato vertical 9:16 para series cortas** — Pasa `--aspect 9:16` a `scripts/run_pipeline.py`. La etapa 1 cambia automáticamente a `608×1088`, las etapas 2 y 3 a `1088×1920` y la etapa 4 a `2176×3840`.
2. **Planos con acción intensa, combate o lluvia** — Cambia el modelo de la etapa 1 en `workflows/01_ref2va_first_pass.json` por Singularity V2 Hybrid + Turbo de 20 pasos para definir mejor las gotas y los movimientos rápidos de artes marciales.
3. **Interpolar a 48 fps con RIFE respetando los cortes directos** — Antes de RelayVSR en la etapa 4, separa los planos por los números de fotograma de los cortes directos y aplica interpolación 2× con `RIFE 4.26` plano por plano. Así evitas que se mezclen los fotogramas contiguos al corte y aparezcan imágenes fantasma.
4. **Automatizar la generación por lotes con Flichara MCP** — Conecta el MCP de [Flichara AI](https://flichara.com) a tu agente para que genere automáticamente las hojas de cuatro vistas y las variantes de vestuario antes de invocar `run_pipeline.py`.

---

<a id="supported-platforms"></a>
## Plataformas compatibles, niveles de hardware y modelos requeridos

### Plataformas compatibles
| Sistema operativo | GPU NVIDIA local | ComfyUI remoto (`--comfy-url`) | Notas prácticas |
| :--- | :---: | :---: | :--- |
| **Windows 10/11** | ✅ Compatibilidad completa | ✅ Compatible | **Guarda los modelos en un SSD NVMe**. Un checkpoint de 19.3 GB tarda `~17s` en cargar desde un NVMe y `~115s` desde un disco duro mecánico |
| **Linux / Colab / Nube** | ✅ Compatibilidad completa | ✅ Compatible | Verificado en NVIDIA L4 (24 GB), A100 y RTX 4090 / 5070 Ti |
| **macOS (Apple Silicon)** | — | ✅ Compatibilidad completa | El agente coordina el flujo en local y envía las tareas de GPU a Windows, Linux o Colab mediante un túnel SSH |

<a id="hardware-tiers"></a>
### Niveles de hardware
| Capacidad de VRAM | Perfil recomendado | Qué puedes ejecutar |
| :--- | :--- | :--- |
| **24 GB o más de VRAM** (`3090 / 4090 / 5090 / L4 / A100`) | Flujo completo de alta velocidad | Las 4 etapas, la transferencia de movimiento con AddGuide y la salida 4K48 con fluidez |
| **16 GB de VRAM** (`4070 Ti Super / 5070 Ti`) | **Perfil para 16 GB (predeterminado)** | Las 4 etapas con `SolAttn int8` + `LowVRAMAttention(8)` + división temporal `85/17` y separación del guardado y la decodificación |
| **Menos de 16 GB de VRAM** (`8G / 12G`) | Vista previa local y procesamiento en la nube | Vista previa de la etapa 1 en local. Apunta `--comfy-url` a una GPU en la nube o en Colab para 1088p/4K |

### Modelos requeridos (unos 46 GB en total, instalados automáticamente por `install_missing.py`)
| Subdirectorio y nombre de archivo | Tamaño | Función |
| :--- | :---: | :--- |
| `diffusion_models/`<br>`10Eros_Max_SingularityV2_PRISM2_PikaFlex_0.85_int8HQ.safetensors` | ~19.3 GB | Modelo principal H3 PRISM2 de vídeo y audio en 6 pasos |
| `text_encoders/`<br>`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | ~15.0 GB | Codificador de texto multimodal Qwen3VL-32B |
| `vae/`<br>`minimax_h3_video_vae_fp16.safetensors` | ~5.0 GB | VAE de vídeo de MiniMax H3 |
| `vae/`<br>`minimax_h3_audio_vae_fp32.safetensors` | ~0.6 GB | VAE de audio de MiniMax H3 |
| `latent_upscale_models/`<br>`minimax_h3_latent_upscaler_3d_fp16.safetensors` | ~0.7 GB | Escalador latente 3D (608p → 1088p) |
| `diffusion_models/`<br>`relayvsr_x2_lightx2v_int8_convrot.safetensors` | ~5.2 GB | Superresolución 2× con RelayVSR para salida 4K |
| `vae/`<br>`relayvsr_flash_vae_x2_fp32.safetensors` | ~0.13 GB | VAE Flash de RelayVSR |
| `loras/` *(Transferencia de movimiento)*<br>`minimax_h3_motion_transfer_v1.0_ref2va.safetensors` | ~0.6 GB | LoRA de transferencia de movimiento con AddGuide |

---

## Estructura del repositorio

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

## Límites y compromisos

- **Pesos de los modelos por separado** — Con tu confirmación, `scripts/install_missing.py` descarga los aproximadamente 46 GB de pesos directamente desde los repositorios originales de Hugging Face. Es compatible con `--hf-mirror`.
- **La RAM del sistema importa al decodificar a 1088p** — En equipos con 32–52 GB de RAM, inicia ComfyUI con `--cache-none` y sigue siempre el flujo `03a` (guardado del latente) → `/free` → `03b` (decodificación independiente). Así liberas los aproximadamente 35 GB de RAM que ocupan los modelos de difusión y CLIP antes de la decodificación VAE a 1088p.
- **Se recomienda encarecidamente un SSD NVMe** — Guardar el checkpoint de 19.3 GB en un disco duro mecánico añade unos 100 segundos a cada carga. En un SSD NVMe la carga tarda unos 17 segundos.
- **Diseñado para preservar archivos y tareas** — No elimina archivos de usuario ni sobrescribe modelos descargados. Añade las tareas a la cola sin interrumpir otros trabajos de ComfyUI en curso.

---

<a id="license"></a>
## Licencia

Las configuraciones de los flujos, los scripts y la documentación se publican bajo la **licencia MIT**. Los pesos de modelos de terceros (MiniMax H3, 10Eros PRISM2, Latent Upscaler 3D, RelayVSR y RIFE) se rigen por las licencias de sus respectivos repositorios originales en Hugging Face.

---

<div align="center">

## Para producir vídeos con IA y mantener la coherencia de los personajes

### **[Flichara AI · flichara.com](https://flichara.com)**

**Personajes en cuatro vistas · Más de 1.000 atuendos en un clic · 6 tipos de complexión × 4 niveles de peso · 768 maniquíes de poses · Automatización con MCP**

`#MiniMaxH3` · `#ComfyUI` · `#MotionTransfer` · `#AIShortDrama` · `#AgentSkill` · `#MCP` · `#FlicharaAI`

<sub>Si este flujo te ahorró horas resolviendo problemas de ComfyUI, puedes darle una estrella al repositorio ⭐️</sub>

</div>
