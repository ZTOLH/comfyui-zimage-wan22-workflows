[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Mox-shex — Z-Image Turbo + Wan2.2 5B

12 GB VRAM laptop gge tso-nyi ComfyUI mox-shex: ome text-to-image + nyip text-to-video, core node zza, plugin ap-dzu; model lox, JSON ke.

## Sse-zhybbu

- 01 Z-Image Turbo Quality: 1024² → latent upscale → RealESRGAN 4× → 3072², ~57 s/imagen
- 02 Z-Image Turbo Fast: 1024², ~24 s/imagen
- 03/04/05 Wan2.2 TI2V-5B: 720p 20 step ~8 min, 480p 16 step ~3 min 40 s, 720p 6 step + Turbo LoRA ~3 min 25 s
- Default text-to-video; LoadImage bypass zo image-to-video; VAE VRAM la
- Resume lox script gge mox-shex ndo

## Hxep-zzit ap-zyx

Model lox: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ModelScope, resume).
`workflows/` JSON `<ComfyUI>/user/default/workflows/` ke, refresh, Workflow → Browse Workflows zo.
Text-to-image prompt pat; video gge camera mox bbu.
Image-to-video Ctrl+B zo LoadImage bypass la, nyip ap-zo.

## Ap-dzu sse

ComfyUI 0.34.0+, 12 GB VRAM (8 GB fast/low-res), 32 GB RAM, ~35 GB; Windows / Linux.

## Zzit-mo

- 720p 20 step RAM VRAM cheye ggo-ndza; RAM ap-ho system ap-ex.
- Ap-ex mox (121 frame) Zzit-nyi zzit mop gge bbu.

## Bbu-la gge ndo

[MIT](../../../LICENSE); model cy author zza, NOTICE gge docs/models.md hxep.

---

Bahu zzit-mo, ap-zo lox gge zzit-hmo, hxep: [Nuosu-ndza Zzit-hmo README](../../../README.md)

