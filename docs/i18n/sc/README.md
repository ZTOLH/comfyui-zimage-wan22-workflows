[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Una colletzione de flùmenes de traballu ComfyUI testados in realidade in unu laptop VRAM de 12 GB: 2 flùmenes di testu a immagine + 3 flùmenes d'oru text to video impreende isceti nodos printzipales ComfyUI ⁇ no is pacos nodos personalizados, basta scàrrigare sos modellos e importare su JSON.

## Caraterìsticas

- 01 Z-Image Turbo Qualidade: 10242 → latente 1.5× → resampling → RealESRGAN 4× → 30722, ~57 s/imàgine mesurada
- 02 Z-Image Turbo Fast: diretu 10242 pro sos disinnos de cumpositzione, ~ 24 s/imàgine mesurada
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 passos ~8 min, 480p/16 passos ~3 min 40 s, 720p/6 passos + Turbo LoRA ~3 min 25 s
- Depositamente de testu a video; non biviare su LoadImage pro passare a immagine a video. Tiled VAE decoding reduit s'impreu de VRAM
- Incluet scriptu de download de modellu resumìbile e timings medidos reales (non istimadas)

## Comintzu de s'isperimentu

Modèlli de iscarrigamentu: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB dae ModelScope, resumìbile).
Copia de sos archìvios JSON dae `workflows/` in `<ComfyUI>/user/default/workflows/`, refresca s'interfaccia web e aberta tramite Workflow → Browse Workflows.
Pro T2I, basta editare su puntu de puntada positivu; pro T2V descriet fintzas su movimentu de sa càmera (pro esèmpiu "panoràgiu orizontziale lentu").
Pro immagine a video, premare su Ctrl+B in LoadImage in su grupu 'immagine a video' pro non biàere e carrigare unu primu cuadru.

## Requisitos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funtzionat pro resones rapidas/bassas), 32 GB RAM cunsigliada, ~35 GB disco; Windows o Linux.

## Notas

- A 720p / 20 passos su sistema de RAM est prus istrintu chi VRAM; RAM insufìtziale podet frìdere sa màchina intreaga.
- Sas cunfiguratziones chi non ant incumentzadu (pro esempru 121 cuadros) sunt documentadas in manera onesta a sa fine de su README tzinesu.

## Licèntzia e creditos

[MIT](../../../LICENSE); sos deretos de autore de su modellu belongant a sas editores respectivas issoro, agatare NOTICE e docs/models.md.

---

Pro prus detàllios, iscranes e documentatzione cumpleta, agatare su [Completa Lìtera de su chinesu simplificadu](../../../README.md)

