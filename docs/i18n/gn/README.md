[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Peteĩ aty ComfyUI rembiapo rehegua ojehecha peteĩ laptop VRAM 12 GB-pe: 2 texto-gui-imagen + 3 texto-gui video tembiapo oiporúva comfyUI core node ⁇ ndaipóri pa'i node personalizado, embojuaje umi modelo ha emporta JSON.

## Mba'eporã

- 01 Z-Image Turbo Kualidad: 10242 → latente 1.5× → reéchantillón → RealESRGAN 4× → 30722, ~57 s/imagen medida
- 02 Z-Image Turbo Fast: 10242 directa umi jehai ñemohenda rehegua, ~ 24 s/imagen ojehecha
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 step ~8 min, 480p/16 step ~3 min 40 s, 720p/6 step + Turbo LoRA ~3 min 25 s
- Ñe'ẽtekuaa-gui-pe; eho'ỹvo LoadImage-gui emoambue hag̃ua ta'anga-gui-gui-pividio.
- Oguereko guión de descarga modelo resumible ha tiempo real ojehechava (nda'ipóri estimación)

## Oñepyrũ pya'e

Modelo descarga: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ModelScope-gui, ojeipysóva jeývo).
Ehai kuatiarogue JSON `workflows/`-gui `<ComfyUI>/user/default/workflows/`-pe, emyatyrõ ñanduti pegua ha embohe'a tembiapo rehegua.
T2I-pe g̃uarã embohape'ỹi va'erã pe pytyvõrã ijojaha'ỹva; T2V-pe gõy avei omyesakã cámara movimiento (por ejemplo, "pañuelo horizontal mbeguekatúva").
Ta'ãnga-pehecha hag̃ua, emopy'ã Ctrl+B LoadImage-pe 'Ta'ãnga guive ta'ãnga peve' atyme ani hag̃ua reñemomýi ha emboguejy peteĩ kuatiahaipyre.

## Requisitos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB omba'apóva pya'e/pypuku resolución rehe), 32 GB RAM ojeporuva'ekue, ~ 35 GB disco; Windows térã Linux.

## Ñemohenda:

- 720p / 20 paso sistema RAM ipya'evéva VRAM-gui; RAM nahembiapovéiva ikatu omopirĩ máquina tuichakue.
- Umi configuración ndojapóiva (por ejemplo, 121 fotograma) oñemombe'u porãve hikuái README chino ipahaitépe.

## Licencia & Créditos rehegua

[MIT](../../../LICENSE); umi derecho de autor modelo ha'e imarangatúva, ehecha NOTÍSIA ha doc/models.md.

---

Jehechakuaa, jehechauka ha documentación completa rehecha [LEED China Simplified Complete README](../../../README.md)

