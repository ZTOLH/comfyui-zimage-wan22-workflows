[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI mä 12 GB VRAM laptopan yant'at wakichäwinaka: 2 texto-imagen + 3 texto-vídeo wakichäwinakax ComfyUI core nodes ukakiw apnaqata ⁇ janiw kuna pachanakas utjkiti, modelo ukanak apaqaña ukat JSON ukamp apkataña.

## Características

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/imagen medida
- 02 Z-Image Turbo Fast: direct 10242 wakichäwinakataki, ~ 24 s/imagen ukch'ukiyañataki
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 pasos ~8 min, 480p/16 pasos ~3 min 40 s, 720p/6 pasos + Turbo LoRA ~3 min 25 s
- Text-to-video by default; unbypass LoadImage to switch to image-to-vide. Tiled VAE decoding VRAM apnaqäwix juk'aqtawayi
- Jisk'a t'aqanaka (jisk'a k'añaskunaka)

## Inicio Rápido

Modelos de descarga: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ModelScope, mayamp apkatata).
JSON archivos `workflows/` uksat `<ComfyUI>/user/default/workflows/` ukar copiañani, web UI ukx machaqapt'ayani ukat Workflow → Browse Workflows ukan jist'ararakini.
T2I ukatakix askiw uka mayt'äwix mayjt'ayatañapa; T2V ukatakisti cámara ukan sarnaqawipax uñachayatarakiwa (jicha: 'pan horizontal lento').
Jist'aña jamuqata video ukaru, Ctrl+B ukampi ch'amancht'ama LoadImage ukanxa 'imagen a vídeo' uka tama ukatx janiw nayrïr fotot apkatayaskiti.

## Requerimientos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ukax jank'ak / jisk'a resolución ukatak irnaqi), 32 GB RAM iwxt'atawa, ~ 35 GB disk; Windows jan ukax Linux.

## Nota

- 720p / 20 step uksanx RAM ukax VRAM uksat sipanx juk'amp ch'ullqhiwa; jan phuqhat RAM ukax taqpach maquinaruw katjañ atispa.
- Jani wali suma wakichatanaka (p. ej. 121 fotogramas) China markanxa README ukana tukuyanxa qhanpach qillqt'atawa.

## Licencia & Créditos

[MIT](../../../LICENSE); modelo copyright ukanakax editores jupanakankarakiwa, NOTICE ukat docs/models.md uñxatt'ama.

---

Jaqenak jan walt'äwinx, pantallas ukat documentación completat uñjirïta. [Chino simplificado README](../../../README.md)

