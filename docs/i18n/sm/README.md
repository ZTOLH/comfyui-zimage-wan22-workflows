[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

O se aoina o galuega a ComfyUI na faʻataʻitaʻia i luga o se komepiuta feaveaʻi VRAM 12 GB: 2 tusitusiga-i-faʻataʻiga + 3 tusitusiga-i le vitio galuega e faʻaaoga ai naʻo ComfyUI autu node ⁇ leai ni masani node packs, na ona sii mai faʻatusa ma aumai le JSON.

## Vaega

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: tuusao 10242 mo ata o le tuufaatasiga, ~ 24 s / ata fuaina
- 03/04/05 Wan2.2 TI2V-5B vitio: 720p/20 laasaga ~8 min, 480p/16 laasaga ~3 min 40 s, 720p/6 laasaga + Turbo LoRA ~3 min 25 s
- Faʻamatalaga i le vitio e pei ona masani ai; faʻavaivaia LoadImage e fesuiaʻi i ata-i-vitio.
- E aofia ai le resumable model download script ma taimi moni fuaina (e le o fuafuaina)

## Amata vave

Download faataitaiga: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB mai ModelScope, resumable).
Kopi faila JSON mai `workflows/` i `<ComfyUI>/user/default/workflows/`, faafou le Uepi UI ma tatala e ala Workflow → Browse Workflows.
Mo T2I na faasaʻo le poloaiga lelei; mo T2V faamatala foi le gaoioiga o le mea pueata (eg "maneta pan faalava").
Mo ata i le vitio, kiliki Ctrl + B i luga o LoadImage i le 'Ata-i-Vitio' vaega e faʻateʻaina ai ma upload se ata muamua.

## Manaoga

ComfyUI 0.34.0+, 12 GB VRAM (8 GB galue mo anapogi / maualalo-faʻamalamalamaina), 32 GB RAM fautuaina, ~ 35 GB tisiki; Pupuni po o Linux.

## Faʻamatalaga

- I 720p / 20 laasaga faiga RAM e sili atu ona faigata nai lo VRAM; le lava o RAM mafai ona aisa ai le masini atoa.
- O configurations e le mafai ona tamoe (eg 121 frames) ua faamauina faamaoni i le faaiuga o le README Saina.

## Laisene & Faaunetupe

[MIT](../../../LICENSE); o le faataitaiga e umia ai aia tatau a le aufaasālalau, tagaʻi i LE FAAMATALAGA ma pepa aloaia/models.md.

---

Mo nisi faamatalaga, screenshots ma pepa aloaia atoa, vaai i le [Faitau atoa o le gagana Saina ua faafaigofieina](../../../README.md)

