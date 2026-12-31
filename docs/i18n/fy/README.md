[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

‘n Sameling vaan ComfyUI workflows die daadwerkelik getest is op ‘n 12 GB VRAM laptop: 2 text-to-image + 3 text-to-video workflows met sjelel ComfyUI core nodes – gein custom node pakket, net de modellen downloaden en de JSON importeere.

## Funksjes

- 01 Z-Image Turbo Kwaliteit: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/beeld gemeten
- 02 Z-Image Turbo Snel: direk 1024² vir komposisie teken, ~24 s/beeld gemeten
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 stappe ~8 min, 480p/16 stappe ~3 min 40 s, 720p/6 stappe + Turbo LoRA ~3 min 25 s
- Stikke teks-na-video; unbind LoadImage om na beelde-na-video te wèrden. Tiled VAE decoding neet VRAM gebruk
- Bevat opslagbare modeldownload script en reële gemeten tijden (nei schattingen)

## Snelstart

Modelle downloaden: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB vaan ModelScope, opslagbaar)
Kopieer JSON filen út `workflows/` nei `<ComfyUI>/user/default/workflows/`, verfris de web UI en open via Workflow → Browse Workflows
Vir T2I bewerke de positieve prompt; vir T2V beskriuwe ook kamera beweging (b. 'slow horizontal pan')
Vir beelde-na-video, druk Ctrl+B op LoadImage in de 'beelde-na-video' groep om dit te unbind en eet eerste frame op te laden

## Fersiken

ComfyUI 0.34.0+, 12 GB VRAM (8 GB werkt vir snel/laag-res), 32 GB RAM aanbevolen, ~35 GB schijf; Windows of Linux

## Notysje

- Ta 720p / 20 stappe is system RAM strikker dan VRAM; mèt inzèkke RAM kan de heele machine stikken
- Konfiguratie die nije geheen is (b. 121 frames) is ehrlijk opgenaam op eind vaan de Chinees README

## Lisinsje en tankbewiis

[MIT](../../../LICENSE); de modelrechtes hie te deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur deur

---

Foar mear details, skermfoljekopyen en folsleine dokumintaasje sjoch de [Folslein ienfâldich Sjineesk READMEName](../../../README.md)

