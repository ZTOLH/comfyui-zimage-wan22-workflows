[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Il-karżi ta’ workflows ta’ ComfyUI li jkunu jkunu jkunu fuq laptop bil VRAM 12 GB: 2 workflows ta’ testu-imagi + 3 workflows ta’ testu-video, li jkunu jkunu jkunu fil-karżi ta’ nodes ta’ ComfyUI — kif 100 KB, jkunu jkunu jkunu il-modelli u jkunu jkunu il-JSON.

## Karatteristiċi

- 01 Z-Imaj Turbo Qualità: 1024² → latenti 1.5× → riproċessa → RealESRGAN 4× → 3072², ~57 s/immagine misurat
- 02 Z-Imaj Turbo Velok: 1024² dirett li jkunu f’kumposizzjoni, ~24 s/immagine misurat
- Wan2.2 TI2V-5B video: 720p/20 passi ~8 min, 480p/16 passi ~3 min 40 s, 720p/6 passi + Turbo LoRA ~3 min 25 s
- T2V b’default; jkunu ġieħa LoadImage biex jikbru f’immagine-2-video. Dikjew VAE jgħidu l-isku tal-VRAM
- Jinklud l-skript tal-dowġa tal-modelli u l-tiemijiet reali (m’istimata)

## Bidu malajr

Dowġa modelli: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB minn ModelScope, resumable)
Kopia il-ħajt JSON minn `workflows/` f’`<ComfyUI>/user/default/workflows/`, rinnova l-interfeżi web u ġieħa b’Workflow → Browse Workflows
Għal T2I jkunu jedit il-promp positiv; għal T2V jkunu jkunu jikbru l-moviment tal-kamera (m’eksempli: 'pan orizzontali l-ġewwa')
Għal immagine-2-video, jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu jkunu j

## Rekwiżiti

ComfyUI 0.34.0+, 12 GB VRAM (8 GB jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk jekk j

## Noti

- F’720p / 20 step jekk il-ħajt tal-ram hija kċiżi minn il-ram tal-vr; ram kif kien ġewwa jkunu ħajt il-karż.
- Il-konfigurazzjonijiet li jkunu ħadha (m’eksempli 121 frame) jikbru jkunu ħajt li jkunu f’ħaġġa tal-README tal-Khineż.

## Il-liċenzja u l-krediti

[MIT](../../../LICENSE); il-kopirħa tal-model li jgħidu għall-pubblikar jew, jkunu f’NOTICE u docs/models.md.

---

Għal aktar dettalji, skrinshots u dokumentazzjoni sħiħa, ara l- [QREDIJA KBISA Semplifikata taċ-Ċiniż](../../../README.md)

