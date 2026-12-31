[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Ko'ã tembiapo aty ComfyUI rehegua ojehecha peteĩ laptop VRAM 12 GB-pe: 2 texto-gui ta'anga + 3 texto-gui video rembiapo oiporúva umi nodo central ComfyUI añónte ⁇ ndaipóri packs de nodo personalizado, emboguejy umi modelo ha eimporta JSON.

## Mba'eporã

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/imagen ojeipapáva
- 02 Z-Image Turbo Fast: directo 10242 composición rastreros-pe g̃uarã, ~ 24 s/imagen ojeipysóva
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 pasos ~8 min, 480p/16 pasos ~3 min 40 s, 720p/6 pasos + Turbo LoRA ~3 min 25 s
- Jehaipyre ta'angambyrýgui ta'angamýipe; emboyke LoadImage emoambue hag̃ua ta'anga ta'angápe. Decodificación VAE de azulejos omboguejy VRAM jeporu
- Oguereko script de descarga modelo resumible ha tiempo medido añetéva (ndaha'éi estimación)

## Oñepyrũ pya'e

Ñemboguejy modelo: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ModelScope-gui, ikatu oñembopyahu).
Embojuaju JSON-kuéra `workflows/` guive `<ComfyUI>/user/default/workflows/`-pe, embohekopyahu ñandutípe ha eikutu Workflow → Browse Workflows rupive.
T2I-pe g̃uarã embohekopyahu pe ñe'ẽñemi iporãva; T2V-pe avei emombe'u cámara ñemongu'e (techapyrã, "pan horizontal lento").
Ta'anga-gui ta'angamýire, eñapyru Ctrl+B LoadImage ári 'ta'anga- guive ta'angambyrýpe' emboyke hag̃ua ha embohekopyahu hag̃ua peteĩ ta'ãngamýi ñepyrũ.

## Requisitos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB omba'apo pya'e ha sa'i), 32 GB RAM oñeha'ãrõva, ~35 GB disco; Windows térã Linux.

## Ñemohenda:

- 720p / 20 paso-pe RAM sistema imbareteve VRAM-gui; RAM sa'ive ikatu omboty máquina tuichakue.
- Umi configuración ndoikóiva (techapyrã, 121 cuadros) ojehechauka añetete README chino-pe.

## Licencia & Créditos rehegua

[MIT](../../../LICENSE); modelo copyright ha'e umi editor-pe guarã, ehecha NOTICE ha docs/models.md.

---

Jehechakuaa, jehechauka ha documentación completa rehecha [LEED China Simplified Complete README](../../../README.md)

