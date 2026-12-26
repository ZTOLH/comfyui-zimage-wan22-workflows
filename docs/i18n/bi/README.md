[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Z-Image Turbo T2I + Wan2.2 5B T2V

Wan koleksion blong ComfyUI workflows i mekem on 12 GB VRAM laptop: 2 text-to-image + 3 text-video workflow we oli givim nomo ComfyIU core nodes — no custom node packs, yu save download model mo import JSON.

## Feature

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: direkt 1024² for composition drafts, ~24 s/image measured
- Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p /16 steps ~3 min 40 s, 710p + Turbo LoRA ~3min 25 s
- Text-to-video blong default; unbypass LoadImage blong switchem long imej-to video. Tiled VAE decoding reduces VRAM use
- Includes resumable model download script and real measured timings (not estimates)

## Start

Models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB from ModelScope, resumable) ^ "The 1984-2006 Timeline".
Kopim JSON files blong `workflows/` long `<ComfyUI>/user/default/workflows/`, refresh i web UI mo mekem i open via Workflow → Browse Workflows.
For T2I i no save edita positivi; for T2V i mas deskripta mo mobil blong kamera (e.g. 'slow horizontal pan').
Mo blong save wan iframe, pres Ctrl+B long LoadImage in the 'image-to-video' group for unbypass it and upload a first frame.

## Requirements

ComfyUI 0.34.0+, 12 GB VRAM (8 GB i mekem blong save/loem), 32 GB RAM recommended, ~35 GB disk; Windows or Linux.

## Not blong

- 720p/20 steps, sistem RAM i stret blong VRAM; nosufficient RAM i save freeze ol masin.
- Konfigurasi we oli no gat stret (e.g. 121 frames) i dokumentim onwan long fim blong Chinese README.

## Lisensi mo Credits

[MIT](../../../LICENSE); model copyrights i stap long ol publisher blong hem, mekem notice mo docs/models.md.

---

For more details, screenshots and full documentation, see the [Full Simplified Chinese README](../../../README.md)

