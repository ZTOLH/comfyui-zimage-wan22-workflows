[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Peteĩ ComfyUI rembiaporã ñemono’õ añetehápe oñeha’ãva peteĩ portátil VRAM 12 GB-pe: 2 jehaipyre-gui ta’ãngamýime + 3 jehaipyre-gui ta’ãngamýi rembiaporã oiporúva ComfyUI nodo núcleo añoite — ndaipóri paquete nodo personalizado, emboguejy mante umi modelo ha egueru JSON.

## Mba'eporã

- 01 Z-Image Turbo Tekoporã: 10242 → latente 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/imagen ojeipapáva
- 02 Z-Image Turbo Fast: directo 10242 composición rastrero-pe g̃uarã, 24 s/imagen ojeipysóva
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 paso ~8 min, 480p/16 paso ~3 min 40 s, 720p/6 paso + Turbo LoRA ~3 min 25 s
- Jehaipyre-gui-tembiecharã jeporavopyre; emboyke LoadImage emoambue hag̃ua ta'anga-gui-tupi. VAE decodificación de azulejos omboguejy VRAM jeporu
- Oikehápe modelo descarga guión resumible ha tiempo real medido (ndaha'éi estimación)

## Oñepyrũ pya'e

Emboguejy modelo: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ModelScope-gui, ikatu ojepuru jey).
Embojuaju JSON-kuéra `workflows/` guive `<ComfyUI>/user/default/workflows/`-pe, embohekopyahu ñanduti veve ha eikutu Workflow → Browse Workflows rupive.
T2I-pe g̃uarã emoambue pe mba'e porãite; T2V-pe guarã emombe'u avei cámara ñemongu'e (techapyrã, "pan horizontal lento").
Ta'anga-gui ta'angamýime, eñapyru Ctrl+B LoadImage ári 'ta'anga-guigua-pe' aty rehe emboyke ha emoĩ peteĩ ta'ãnga ñepyrũ.

## Requisitos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB omba'apo pya'e ha sa'i), 32 GB RAM ojejerure, ~35 GB disco; Windows térã Linux.

## Ñemohenda:

- 720p / 20 paso-pe RAM sistema imbareteve VRAM-gui; RAM sa'ive ikatu omboty máquina tuichakue.
- Umi configuración ndoikóiva (techapyrã, 121 fotograma) oñemombe'u añetete README chino-pe.

## Licencia & Créditos rehegua

[MIT](../../../LICENSE); umi modelo copyright ha'e umi editor-pe, ehecha NOTICE ha docs/models.md.

---

Jehechakuaa, jehechauka ha documentación completa rehecha [LEED China Simplified Complete README](../../../README.md)

