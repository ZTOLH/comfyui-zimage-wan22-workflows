[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Kompleto de Workflows ComfyUI — Z-Image Turbo + Wan2.2 5B

Koleksion de workflows ComfyUI probados en laptop de 12 GB de VRAM: 2 de texto-a-imaje + 3 de texto-a-video, todos kon nodos nucleo sin plugins personalizados; descargar modelos i importar JSON basta.

## Karakteristikas

- 01 Z-Image Turbo Kalidad: 1024² → latent upscale → RealESRGAN 4× → 3072², ~57 s/imaje
- 02 Z-Image Turbo Rapido: 1024² direktamente, ~24 s/imaje
- 03/04/05 Wan2.2 TI2V-5B: 720p 20 pasos ~8 min, 480p 16 pasos ~3 min 40 s, 720p 6 pasos + Turbo LoRA ~3 min 25 s
- Por defecto texto-a-video; desaktivar bypass de LoadImage para imagen-a-video; VAE por bloques ahorra VRAM
- Inkluye script de descarga kon reanudasion i datos medidos en la maquina

## Empieso Rapido

Descargar modelos: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB desde ModelScope, reanudable).
Kopiar JSON de `workflows/` a `<ComfyUI>/user/default/workflows/`, refreskar i abrir en Workflow → Browse Workflows.
Para texto-a-imaje kambiar el prompt; para video deskribir tambien el movimiento de kamera.
Para imagen-a-video presionar Ctrl+B para kitar el bypass de LoadImage i subir la primera imagen.

## Rekizitos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB sirve para modo rapido/baja resolusion), 32 GB RAM, ~35 GB disco; Windows / Linux.

## Notas

- A 720p 20 pasos la RAM es mas kritika ke la VRAM; falta de RAM puede konjelar el sistema.
- Konfiguraciones ke no funcionan (komo 121 fotogramas) estan marksadas al final del dokumento chino.

## Lisensia i Rekonosimiento

[MIT](../../../LICENSE); modelos pertenecen a sus autores, ver NOTICE i docs/models.md.

---

Para mas detalyos, imajes i dokumentasion kompleta, mirar el [README Kompleto en Chino Simplifikado](../../../README.md)

