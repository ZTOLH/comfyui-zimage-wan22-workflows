[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflows — Z-Image Turbo + Wan2.2 5B

12GB VRAM laptopда тест ийинвай ComfyUI workflows: 2 текст→image ва 3 текст→video, тек ComfyUI core nodes, custom pack авач.

## Функциялар

- 01 Z-Image Turbo: 1024² → 3072², ~57 с/image
- 02 Z-Image Turbo Rapid: 1024², ~24 с/image
- 03/04/05 Wan2.2 TI2V-5B: 720p ~8 минут, 480p ~3:40, 720p 6 step ~3:25
- Текст→video, LoadImage bypass акъуд image→video; VAE блокдиз VRAM хъсан
- Модель ачир script (resume) ва машинада тест ийинвай вахтар

## Ваддик Башлаву

Модель: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB, ModelScope).
`workflows/` JSON `<ComfyUI>/user/default/workflows/`диз качир.
Prompt дягъай; video патал камерадин амукьун йаз.
Image→video патал Ctrl+B ягъиз LoadImage bypass акъуд.

## Талабар

ComfyUI 0.34.0+, 12GB VRAM, 32GB RAM, ~35GB; Windows / Linux.

## Кьетӏен ахвар

- 720p 20 step-да RAM VRAMDistance гъал-гъал; RAM аваймаз система дугъда.
- Ишлемейин конфигурациялар (121 frame) китай документдин ахирда ава.

## Лицензия ва рахмет

[MIT](../../../LICENSE); модельрин copyright автордиз, NOTICE, docs/models.md.

---

Вириrolysis Details, сиретар ва тафсифат патал [Китай чӏалдин сад-сад README](../../../README.md)

