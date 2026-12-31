[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Una regorta de flussos de traballu ComfyUI testados in realidade in unu portàtile VRAM de 12 GB: 2 flussus de traballu testu-immagine + 3 testu-vidèolu impreende petzi nodos fundamentales de ComfyUI ⁇ no b'at pachetes de nodos personalizados, bastat a iscarrigare sos modellos e importare su JSON.

## Caraterìsticas

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/imàgine mesurada
- 02 Z-Image Turbo Fast: diretu 10242 pro sos disinnos de cumponidura, ~ 24 s/immàgine mesurada
- 03/04/05 Wan2.2 videos TI2V-5B: 720p/20 passos ~ 8 minutos, 480p/16 passos ~ 3 minutos 40 segundos, 720p/6 passos + Turbo LoRA ~ 3 minutos 25 segundos
- Text-to-video pro impostazione predefinida; unbypass LoadImage pro passare a image-to-Video. Tiled VAE decoding reduit s'impreu de VRAM
- Includet iscritu de carrigamentu de su modellu chi si podet torrare a incumentzare e sos tempos medidos reales (no istimadas)

## Comintzu de s'isperimentu

Is modellos de iscarrigamentu: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB dae ModelScope, chi si podent torrare a impreare).
Copiare sos archìvios JSON dae `workflows/` in `<ComfyUI>/user/default/workflows/`, agiornare s'interfache web e aberrer pro mèdiu de Workflow → Browse Workflows.
Pro T2I basta a modificare s'incàrrigu positivu; pro T2V descriet fintzas su movimentu de sa càmera (pro esèmpiu "pan horizontal lent").
Pro sa cunversione dae immàgine a vìdeu, imprime Ctrl+B in LoadImage in su grupu 'imàgine-a-vídeu' pro nde bogare unu primu fotogramma.

## Requisitos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funtzionat pro risolutziones lestras/bassas), 32 GB RAM cunsigliadu, ~35 GB discu; Windows o Linux.

## Notas

- A 720p / 20 passos sa RAM de su sistema est prus istrinta de sa VRAM; sa RAM insufficiente podet blocare s'intera màchina.
- Sas configuratziones chi no ant pòdidu funtzionare (a esèmpiu 121 fotogrammas) sunt documentadas in manera onesta a sa fine de su README tzinesu.

## Licèntzia e creditos

[MIT](../../../LICENSE); sos deretos de autore de sos modellos apartenent a sos editores respetivos, bìdere NOTICE e docs/models.md.

---

Pro prus detàllios, iscranes e documentatzione cumpleta, agatare su [Completa Lìtera de su chinesu simplificadu](../../../README.md)

