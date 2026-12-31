[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

O se tuufaatasiga o ComfyUI workflows tofotofoina moni lava i luga o se 12 GB VRAM komepiuta feaveai: 2 mau-e-ata + 3 mau-i-vitio workflows faaaogaina na nodes autu ComfyUI ⁇ leai se tu masani node afifi, na sii maia le faataitaiga ma faaulufale mai le JSON.

## Vaega

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image fuaina
- 02 Z-Image Turbo Vave: tuusao 10242 mo ata tusia, ~ 24 s / faatusa fuaina
- 03/04/05 Wan2.2 TI2V-5B vitio: 720p / 20 laasaga ~ 8 min, 480p / 16 laasaga ~ 3 min 40 s, 720p / 6 laasaga + Turbo LoRA ~ 3 min 25 s
- Text-to-video by default; unbypass LoadImage e fesuiaʻi ai i le ata-i-vitio. Tile VAE decoding faaitiitia VRAM faaaogaina
- E aofia ai resumable faataitaiga sii mai tusitusiga ma taimi moni fuaina (e le o ni tala faatatau)

## Amata vave

Sii mai faataitaiga: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB mai ModelScope, resumable).
Kopi faila JSON mai le `workflows/` i le `<ComfyUI>/user/default/workflows/`, faʻafou le web UI ma tatala e ala i Workflow → Browse Workflows.
Mo le T2I na o le faasaʻo le lelei vave; mo T2V faamatala foi mea pueata gaoioiga (eg 'taugofie pan faalava').
Mo ata-i-vitio, fetaomi Ctrl + B i luga o le LoadImage i le 'image-to-video' kulupu e faʻaleaogaina ai ma lafoina se muamua faʻavaa.

## Manaoga

ComfyUI 0.34.0+, 12 GB VRAM (8 GB galue mo anapogi / maualalo-res), 32 GB RAM fautuaina, ~ 35 GB tisiki; Windows poʻo Linux.

## Faʻamatalaga

- I le 720p / 20 laasaga o le RAM faiga e sili atu nai lo VRAM; lava RAM mafai ona faʻamaluluina le masini atoa.
- Configurations e le mafai ona tamoe (eg 121 frames) o loo faamaumauina faamaoni i le faaiuga o le README Saina.

## Laisene & Faaunetupe

[MIT](../../../LICENSE); o le faʻataʻitaʻiga o puletaofia e ana ia latou tagata lolomitusi, vaʻai FAAALIGA ma docs/models.md.

---

Mo nisi faamatalaga, screenshots ma pepa aloaia atoa, vaai i le [Faitau atoa o le gagana Saina ua faafaigofieina](../../../README.md)

