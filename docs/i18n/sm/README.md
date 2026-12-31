[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

O se tuufaatasiga o ComfyUI workflows moni tofotofoina i luga o se 12 GB VRAM komepiuta feaveai: 2 mau-e-ata + 3 mau-e vitio workflows faaaogaina na nodes autu ComfyUI ⁇ leai se tu masani node afifi, na sii mai le faataitaiga ma faaulufale mai le JSON.

## Vaega

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image fuaina
- 02 Z-Image Turbo Fast: tuusao 10242 mo ata tusia, ~ 24 s / faatusa fuaina
- 03/04/05 Wan2.2 TI2V-5B vitio: 720p / 20 laasaga ~ 8 min, 480p / 16 laasaga ~ 3 min 40 s, 720p / 6 laasaga + Turbo LoRA ~ 3 min 25 s
- Faʻamatalaga-i-ata e ala i le faʻaaogaina; unbypass LoadImage e fesuiaʻi ai i ata-i-vitio. O le VAE decoding o loʻo faʻaitiitia ai le faʻaogaina o le VRAM
- E aofia ai resumable faataitaiga download tusitusiga ma moni fuaina timings (e le o ni tala faatatau)

## Amata vave

Sii mai faataitaiga: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB mai ModelScope, resumable).
Kopi faila JSON mai le `workflows/` i le `<ComfyUI>/user/default/workflows/`, faʻafouina le web UI ma tatala e ala i Workflow → Browse Workflows.
Mo T2I na o le faasaʻo lelei vave; mo T2V faamatala foi mea pueata gaoioiga (eg 'taugofie pan faalava').
Mo le ata-i-vitio, fetaomi Ctrl+B i luga o le LoadImage i le vaega 'image-to-video' e toe faʻafoʻi ai ma lafoina se muamua faʻavaa.

## Manaoga

ComfyUI 0.34.0+, 12 GB VRAM (8 GB galue mo anapogi / maualalo-res), 32 GB RAM fautuaina, ~ 35 GB tisiki; Windows poʻo Linux.

## Faʻamatalaga

- I le 720p / 20 laasaga o le RAM faiga e sili atu ona faigata nai lo VRAM; lava RAM mafai faʻamaluluina le masini atoa.
- Faʻatulagaina e le mafai ona tamoe (eg 121 faʻataʻitaʻiga) o loʻo tusia i le faamaoni i le faaiuga o le Saina README.

## Laisene & Faaunetupe

[MIT](../../../LICENSE); o le faʻataʻitaʻiga o puletaofia e ana ia latou tagata lolomitusi, vaʻai FAAALIGA ma docs/models.md.

---

Mo nisi faamatalaga, screenshots ma pepa aloaia atoa, vaai i le [Faitau atoa o le gagana Saina ua faafaigofieina](../../../README.md)

