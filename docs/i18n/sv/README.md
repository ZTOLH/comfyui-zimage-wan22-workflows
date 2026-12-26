[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI-workflowpaket · Z-Image Turbo T2I + Wan2.2 5B T2V

En samling ComfyUI-workflows faktiskt testade på en bärbar dator med 12 GB VRAM: 2 text-to-image + 3 text-to-video med endast ComfyUI-kärnnoder — inga anpassade nodpaket, bara ladda ned modeller och importera JSON.

## Huvudfunktioner

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², ~57 s/bild uppmätt
- 02 Z-Image Turbo Fast: direkt 1024² för kompositionsutkast, ~24 s/bild uppmätt
- 03/04/05 Wan2.2 TI2V-5B-videor: 720p/20 steg ~8 min, 480p/16 steg ~3 min 40 s, 720p/6 steg + Turbo LoRA ~3 min 25 s
- Som standard text-to-video; ta bort bypass på LoadImage för image-to-video. Rutnätad VAE-avkodning minskar VRAM-användningen
- Innehåller återupptagbart nedladdningsskript för modeller och verkligt uppmätta tider (inte uppskattningar)

## Snabbstart

Ladda ned modeller: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB från ModelScope, återupptagbart).
Kopiera JSON-filer från `workflows/` till `<ComfyUI>/user/default/workflows/`, uppdatera webbgränssnittet och öppna via Workflow → Browse Workflows.
För T2I räcker det att ändra positiv prompt; för T2V beskriv även kamerarörelse (t.ex. 'slow horizontal pan').
För image-to-video tryck Ctrl+B på LoadImage i gruppen 'image-to-video' för att ta bort bypass och ladda upp en första bild.

## Systemkrav

ComfyUI 0.34.0+, 12 GB VRAM (8 GB fungerar för snabba/lågupplösta lägen), 32 GB RAM rekommenderas, ~35 GB disk; Windows eller Linux.

## Anteckningar

- Vid 720p / 20 steg är systemminnet trängre än VRAM; otillräckligt RAM kan frysa hela datorn.
- Konfigurationer som inte kördes (t.ex. 121 bilder) dokumenteras ärligt i slutet av den kinesiska README.

## Licens och erkännanden

[MIT](../../../LICENSE); modellernas upphovsrätt tillhör respektive utgivare, se NOTICE och docs/models.md.

---

Alla detaljer, skärmbilder och tekniska anteckningar finns i [Fullständig kinesisk dokumentation](../../../README.md)

