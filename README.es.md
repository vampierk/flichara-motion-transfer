<div align="center">

# Flichara Motion Transfer · Skill de agente para MiniMax H3 en 4K

**Flujo de trabajo local para generar vídeo en 4K y transferir movimiento con AddGuide en MiniMax H3, listo para usar con agentes de IA (compatible con 16 GB de VRAM)**

[![Platform](https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-blue?style=flat-square)](#supported-platforms)
[![VRAM](https://img.shields.io/badge/VRAM-16GB%20%7C%2024GB%2B-brightgreen?style=flat-square)](#hardware-tiers)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Cursor%20%7C%20Codex%20%7C%20Antigravity-purple?style=flat-square)](#quick-install)
[![Powered by Flichara AI](https://img.shields.io/badge/Assets%20%26%20MCP-Flichara%20AI-ff4b4b?style=flat-square)](https://flichara.com)

![Flichara MiniMax H3 4K Pipeline](docs/images/01_hero_pipeline.png)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

[Guía ilustrada en chino](docs/使用教程_图文版.md) · [Sitio oficial de Flichara AI](https://flichara.com) · [Plantillas de flujos de trabajo](workflows/) · [Guías de prompts](templates/)

</div>

---

## Por qué existe esta skill

Al configurar **MiniMax H3** en local con ComfyUI, cerca del 90 % de los creadores se topan con problemas: faltan nodos personalizados, los modelos están en carpetas incorrectas, los 16 GB de VRAM se agotan al procesar vídeo a 1080p o en 4K, o el rostro del personaje cambia cada vez que se gira.

**`flichara-motion-transfer`** reúne en una **skill de agente** estándar un **flujo de trabajo 4K de cuatro etapas probado con 16 GB de VRAM** y la **transferencia de movimiento con AddGuide para sustituir personajes o escenas**.

1. **Comprobación automática del entorno (`scripts/check_env.py`)** — Revisa el sistema operativo, la GPU NVIDIA y su capacidad de VRAM, la RAM, el espacio en disco, la ruta de ComfyUI, los nodos instalados y los archivos de modelo. No requiere instalar paquetes con pip.
2. **Instalación automática de archivos faltantes (`scripts/install_missing.py`)** — Clona los repositorios de los nodos personalizados que falten y descarga los pesos de Hugging Face en los directorios de ComfyUI correspondientes. La opción `--hf-mirror` acelera las descargas en China continental.
3. **Producción guiada en 4K (`scripts/run_pipeline.py`)** — Te guía desde la preparación de las hojas de referencia del personaje hasta la vista previa de la etapa 1, el escalado del latente 3D a 1088p, la segunda pasada por bloques adaptada a 16 GB de VRAM (con guardado y decodificación por separado para evitar agotar la RAM) y la salida en 4K con RelayVSR.

---

<a id="quick-install"></a>

## Instalación rápida (copia y pega el prompt en tu agente de IA)

Pega este prompt directamente en **Claude Code**, **Cursor**, **Codex** o **Antigravity**.

```text
Ayúdame a instalar y usar la skill de agente flichara-motion-transfer que se encuentra en https://github.com/vampierk/flichara-motion-transfer en GitHub.
En cuanto termine la instalación, sigue el primer paso de SKILL.md y ejecuta scripts/check_env.py para revisar por completo mi equipo y mi entorno de ComfyUI. Indícame qué nodos y modelos están listos y cuáles faltan. Cuando te confirme que puedes continuar, instala automáticamente los archivos que falten. Una vez que todo esté listo, guíame para hacer la primera prueba.
```

> **Instalación manual** — Clona este repositorio en el directorio de skills de tu agente (por ejemplo, `~/.claude/skills/flichara-motion-transfer` o `.cursor/skills/flichara-motion-transfer`) y pídele *«Ejecuta la comprobación del entorno de `flichara-motion-transfer`»*.

---

## Resumen de la arquitectura

```mermaid
flowchart LR
    A["Reference Assets<br/>(Flichara 4-View + Empty Scene)"] --> B["Stage 1: First Pass<br/>10Eros PRISM2 · LCM 6-Step<br/>(1088×608 / 608×1088)"]
    M["Optional: AddGuide<br/>Masked 24fps Motion Video<br/>+ Motion Transfer LoRA"] --> B
    B -->|"User Review Gate<br/>Save Native Latent"| C["Stage 2: 3D Latent Upscale<br/>latent_upscaler_3d_fp16<br/>(1920×1088 / 1088×1920)"]
    C --> D["Stage 3A: Chunked HD 2nd Pass<br/>SolAttn int8 + LowVRAM(8)<br/>85/17 Window · 3-Step 0.30"]
    D -->|"POST /free<br/>Release 35GB RAM"| E["Stage 3B: Standalone Decode<br/>VAEDecodeTiled 1088p"]
    E --> F["Stage 4: 4K Delivery<br/>RIFE 4.26 (48fps) + RelayVSR x2<br/>(3840×2176 / 2176×3840)"]
```

### Comparación real entre la primera pasada a 608p y la salida en 4K con RelayVSR

![Comparación de calidad entre 608p y 4K](docs/images/04_quality_comparison_4k.png)

---

## Transferencia de movimiento con AddGuide (sustitución de personaje y escena)

Además de la generación solo con referencias (Ref2VA), esta skill incluye nuestro flujo de producción de **transferencia de movimiento con AddGuide** (`workflows/05_addguide_motion_transfer.json`). Puedes reproducir con precisión el ritmo del baile o de la acción, los gestos de las manos y el encuadre de cualquier vídeo de origen con tu propio personaje en una escena completamente nueva.

- **3 imágenes de referencia (`MiniMaxH3ReferenceToVideo`)**:
  1. `<Picture 1>` **Hoja de personaje con cuatro vistas** — fija la textura del vestuario y las proporciones del cuerpo, y mantiene la coherencia del personaje desde distintos ángulos.
  2. `<Picture 2>` **Imagen de la escena vacía** — aporta el nuevo fondo y la iluminación ambiental, y permite sustituir limpiamente el fondo recargado del original.
  3. `<Picture 3>` **Primer plano del rostro del personaje** — fija con precisión las proporciones faciales.
- **Guía de movimiento con máscara en la cabeza (`MiniMaxH3AddGuide`)**: introduce el vídeo de origen a 24 fps desde el fotograma 0, con el número de fotogramas ajustado a `17n+5`. La máscara impide que aparezcan los rasgos faciales de la persona del vídeo original y permite conservar con precisión el movimiento de las manos y los hombros, así como el ritmo de la acción. Utiliza `minimax_h3_motion_transfer_v1.0_ref2va.safetensors` + 10Eros PRISM2 (LCM de 6 pasos).
- **Escalado directo a 4K**: una vez aprobado el movimiento de la etapa 1, reutiliza el punto de control latente guardado con `--stage hd4k` para ejecutar el mismo flujo de trabajo **generación a 1088p en el espacio latente 3D → segunda pasada por bloques con 16 GB de VRAM → RIFE 4.26 + RelayVSR 4K48**.

### Comparación del vídeo original con la transferencia de movimiento de Flichara (salida en 4K)

<div align="center">

![Comparación del vídeo original con la transferencia de movimiento de Flichara en 4K](docs/images/05_motion_transfer_demo.gif)

*Izquierda: vídeo original sin procesar (fondo recargado y otra persona en escena) · Derecha: personaje y escena sustituidos con el flujo de trabajo AddGuide + 4K48. Los gestos de las manos, la postura y el ritmo se mantienen fieles al original.*

</div>

---

## Plataformas compatibles y perfiles de hardware

<a id="supported-platforms"></a>

### Plataformas compatibles
| Sistema operativo | GPU NVIDIA local | ComfyUI remoto (`--comfy-url`) | Observaciones |
| :--- | :---: | :---: | :--- |
| **Windows 10/11** | ✅ Compatibilidad completa | ✅ Compatible | Se recomienda guardar los modelos en un SSD NVMe (carga en `~17s` frente a `~115s` en un HDD) |
| **Linux / Colab / nube** | ✅ Compatibilidad completa | ✅ Compatible | Probado con NVIDIA L4 (24G), A100, RTX 4090/5070 Ti |
| **macOS (Apple Silicon)** | — | ✅ Compatibilidad completa | Se conecta por túnel SSH a ComfyUI en Windows, Linux o Colab |

<a id="hardware-tiers"></a>

### Perfiles de hardware
| Capacidad de VRAM | Perfil recomendado | Funciones disponibles |
| :--- | :--- | :--- |
| **24 GB de VRAM o más** (`3090 / 4090 / 5090 / L4 / A100`) | Flujo completo de alta velocidad | Las cuatro etapas, transferencia de movimiento con AddGuide y salida en 4K a 48 fps |
| **16 GB de VRAM** (`4070 Ti Super / 5070 Ti`) | **Perfil para 16 GB de VRAM (predeterminado)** | Las cuatro etapas con `SolAttn int8`, `LowVRAMAttention(8)`, segunda pasada por bloques con ventana `85/17` y decodificación por separado |
| **Menos de 16 GB de VRAM** (`8G / 12G`) | Vista previa local y procesamiento en la nube | Genera la vista previa de la etapa 1 en local y usa `--comfy-url` para conectarte a una GPU en la nube o en Colab para generar vídeo a 1088p o en 4K |

---

## Consistencia de personajes con Flichara AI

MiniMax H3 Ref2VA y la transferencia de movimiento con AddGuide dependen de hojas de referencia limpias y con la misma relación de aspecto. Si solo se usa un retrato con una relación de aspecto que no coincide, el rostro puede cambiar cuando el personaje se gira y la figura puede parecer un recorte superpuesto al fondo.

Con **[Flichara AI](https://flichara.com)** puedes preparar material de referencia listo para producción en cuestión de segundos.
- **Hojas de personaje de cuatro vistas y de rotación** — Mantén las proporciones del personaje en las vistas frontal, lateral, posterior y de primer plano con una relación de aspecto uniforme de `16:9` o `9:16`.
- **Cambio de vestuario con un clic** — Elige entre casi 1.000 conjuntos seleccionados y conserva intactos los rasgos faciales del personaje.
- **Control de complexión y peso** — Combina seis tipos de complexión con cuatro niveles de peso (`45 / 52 / 58 / 66 kg`) sin alterar el rostro.
- **768 maniquíes en distintas poses** — Úsalos directamente como referencia de pose y para transferir movimiento.
- **Integración nativa con MCP** — Conecta Flichara AI directamente con Claude Code, Cursor o Codex para automatizar la generación de material por lotes.

---

## Estructura del repositorio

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

## Licencia

Las configuraciones de los flujos de trabajo, los scripts y la documentación se publican bajo la **licencia MIT**. Los pesos de modelos de terceros (MiniMax H3, 10Eros PRISM2, Latent Upscaler 3D, RelayVSR, RIFE) se rigen por las licencias que sus respectivos responsables publican en Hugging Face.
