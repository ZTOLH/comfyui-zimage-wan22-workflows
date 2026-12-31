[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Z-Image Turbo T2I + Wan2.2 5B T2V

Una colección de flujos de trabajo ComfyUI probados en un portátil con 12 GB VRAM: 2 texto-a imagen + 3 texto-al vídeo workflows usando solamente nodos centrales de ComfyIU — sin paquetes personalizados, solo descargar los modelos e importar el JSON.

## Características

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: Directo 1024² composición borrador, ~24 s/imagen medida
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 pasos ~8 min, 480p /16 pasos ~3 min 40 s, 710p + Turbo LoRA ~3min 25 s
- Texto-ukaw video-wa default; unbypass LoadImage ukaw imaging-to-video. Tiled VAE decoding reduce VRAM use
- Aka script-ax mä modelo de descarga reanudable ukat tiempos reales medidos (no estimados)

## Inicio Rápido

T'aqhesiwi: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ModelScope-t'ax, resumable).
Copia JSON archivos `workflows/` ukatakx `<ComfyUI>/user/default/workflows/`, refresca la interfaz web y abre vía Workflow → Browse Workflows.
T2I-rjam, edit'añäni aka positivo; T2V-rjama, describiriñäni uka cámaran ch'amachañ (e.g. 'slow horizontal pan').
Imaguïr video-rjam sarañ xawqhantï, t'aqe Ctrl+B LoadImage ukaw 'imaguir video-ra' urut satäki ukax jan sarañataki ukat mä primera fotograma jaktäwinak arunak apsuñataki.

## Requerimientos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ukats jan walt'äwinakx), 32 GB RAM, ~35 GB disco; Windows or Linux.

## Nota

- 720p / 20 pasos ukaruw RAM sistemax VRAM-arjam sarxi; RAM insuficiente ukax mä computadora kollunw ch'amachawayi.
- Configuraciones ukax janiwa ch'amachäwir purkiti (e.g. 121 frames) ukatw mä documento chinu README-nx uñt'ayiri.

## Licencia & Créditos

[MIT](../../../LICENSE); modelo copyrights jach'a editores, wakt'i NOTICE y docs/models.md

---

Jaqenak jan walt'äwinx, pantallas ukat documentación completat uñjirïta. [Chino simplificado README](../../../README.md)

