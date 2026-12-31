[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

In samling ComfyUI-workflows dy't eins hifke binne op in 12 GB VRAM-laptop: 2 tekst-nei-ôfbylding + 3 tekst-nei-fideo-workflows mei allinich ComfyUI-kearnknooppunten - gjin oanpaste knooppuntpakketten, download gewoan de modellen en ymportearje de JSON.

## Funksjes

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/ôfbylding mjitten
- 02 Z-Image Turbo Fast: direkt 1024² foar komposysjekonsepten, ~24 s/ôfbylding mjitten
- 03/04/05 Wan2.2 TI2V-5B fideo's: 720p/20 stappen ~8 min, 480p/16 stappen ~3 min 40 s, 720p/6 stappen + Turbo LoRA ~3 min 25 s
- Standert tekst-nei-fideo; unbypass LoadImage om te wikseljen nei ôfbylding-nei-fideo. Tiled VAE-dekodearring ferleget VRAM-gebrûk
- Omfettet resumable model download skript en echte mjitten timings (gjin skattings)

## Snelstart

Download modellen: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB fan ModelScope, opnij mooglik).
Kopiearje JSON-bestannen fan `workflows/` nei `<ComfyUI>/user/default/workflows/`, ferfarskje de web-UI en iepenje fia Workflow → Browse Workflows.
Foar T2I gewoan bewurkje de positive prompt; foar T2V beskriuwt ek kamerabeweging (bygelyks 'stadige horizontale pan').
Foar ôfbylding-nei-fideo, druk op Ctrl+B op LoadImage yn 'e groep 'ôfbylding-nei-fideo' om it te ûntbrekken en in earste frame te uploaden.

## Fersiken

ComfyUI 0.34.0+, 12 GB VRAM (8 GB wurket foar fluch / lege-res), 32 GB RAM oanrikkemandearre, ~ 35 GB skiif; Windows of Linux.

## Notysje

- By 720p / 20 stappen systeem RAM is strakker as VRAM; ûnfoldwaande RAM kin freeze de hiele masine.
- Konfiguraasjes dy't net slagge om te rinnen (lykas. 121 frames) wurde dokumintearre earlik oan 'e ein fan' e Sineeske README.

## Lisinsje en tankbewiis

[MIT](../../../LICENSE); model auteursrjochten hearre ta harren respektive útjouwers, sjoch NOTICE en docs/models.md.

---

Foar mear details, skermfoljekopyen en folsleine dokumintaasje sjoch de [Folslein ienfâldich Sjineesk READMEName](../../../README.md)

