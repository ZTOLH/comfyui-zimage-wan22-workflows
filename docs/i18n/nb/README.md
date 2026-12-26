[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI-arbeidsflytpakke · Z-Image Turbo T2I + Wan2.2 5B T2V

En samling ComfyUI-arbeidsflyter faktisk testet på en bærbar med 12 GB VRAM: 2 text-to-image + 3 text-to-video med kun ComfyUI-kjernenoder — ingen egendefinerte nodepakker, bare last ned modeller og importer JSON.

## Hovedfunksjoner

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², målt ~57 s/bilde
- 02 Z-Image Turbo Fast: direkte 1024² for komposisjonsutkast, målt ~24 s/bilde
- 03/04/05 Wan2.2 TI2V-5B-videoer: 720p/20 steg ~8 min, 480p/16 steg ~3 min 40 s, 720p/6 steg + Turbo LoRA ~3 min 25 s
- Som standard text-to-video; fjern bypass på LoadImage for image-to-video. Flisvis VAE-dekoding senker VRAM-bruken
- Inneholder gjenopptakbart nedlastingsskript for modeller og faktisk målte tider (ikke estimater)

## Hurtigstart

Last ned modeller: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB fra ModelScope, gjenopptakbart).
Kopier JSON-filer fra `workflows/` til `<ComfyUI>/user/default/workflows/`, oppdater webgrensesnittet og åpne via Workflow → Browse Workflows.
For T2I holder det å endre positiv prompt; for T2V beskriv også kamerabevegelse (f.eks. 'slow horizontal pan').
For image-to-video trykk Ctrl+B på LoadImage i gruppen 'image-to-video' for å fjerne bypass og laste opp en første ramme.

## Systemkrav

ComfyUI 0.34.0+, 12 GB VRAM (8 GB fungerer for raske/lavoppløste modus), 32 GB RAM anbefales, ~35 GB disk; Windows eller Linux.

## Merknader

- Ved 720p / 20 steg er systemminnet strammere enn VRAM; utilstrekkelig RAM kan fryse hele maskinen.
- Konfigurasjoner som ikke lot seg kjøre (f.eks. 121 rammer) er ærlig dokumentert i slutten av den kinesiske README.

## Lisens og kredittering

[MIT](../../../LICENSE); modellenes opphavsrett tilhører deres utgivere, se NOTICE og docs/models.md.

---

Alle detaljer, skjermbilder og tekniske notater finner du i [Fullstendig kinesisk dokumentasjon](../../../README.md)

