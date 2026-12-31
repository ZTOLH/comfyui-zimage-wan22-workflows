[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Z-Image Turbo T2I + Wan2.2 5B T2V - Applikation für Windows

A collection of ComfyUI workflows actually tested on a 12 GB VRAM laptop: 2 text-to-image + 3 text- to-video workflow using only ComfyIU core nodes — no custom node packs, just download the models and import the JSON.

## Функции

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 1024² for composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p /16 steps ~3 min 40 s, 710p + Turbo LoRA ~3min 25 s
- Text-to-video by default; unbypass LoadImage to switch to image-to -Video.Tiled VAE decoding lowers VRAM use
- Includes resumable model download script and real measured timings (not estimates) - 10.9 MB

## Quick Start

Скачайте модели: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB от ModelScope, ресумпибилен).
Копировать JSON файлы из `workflows/` в `<ComfyUI>/user/default/workflows/`, обновить веб-UI и открыть через Workflow → Browse Workflows.
For T2I just edit the positive prompt; for T2V also describe camera movement (e.g. 'slow horizontal pan').
For image-to-video, press Ctrl+B on LoadImage in the 'image-to - video' group to unbypass it and upload a first frame.

## Рекомендации

ComfyUI 0.34.0+, 12 GB VRAM (8 GB works for fast/low-res), 32 GB RAM recommended, ~35 GB disk; Windows or Linux.

## Ноты

- At 720p / 20 steps system RAM is tighter than VRAM; insufficient RAM can freeze the whole machine.
- Конфигурации, которые не смогли быть выполнены (например 121 кадров) документированы честно в конце китайского README.

## Licence & Credits

[MIT](../../../LICENSE); Copyrights da modela pertencen a seus respectivos editores, veja NOTICE e docs/models.md.

---

For more details, screenshots and full documentation, see the Detailed description of this page. [Simplified Chinese README](../../../README.md)

