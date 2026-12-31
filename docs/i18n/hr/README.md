[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# KomfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Skuplja ComfyUI radnih tokova zapravo testirana na 12 GB VRAM laptop: 2 tekst-na-slika + 3 tekst-na -video radni tokovi koristeći samo ComfyUI osnovne čvorove ⁇ ne prilagođene čvor pakete, jednostavno preuzmi modeli i uvozite JSON.

## Označenja

- 01 Z-Imaging Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/imagen mjereno
- 02: Z-Image Turbo Fast: direktna 10242 za rasprave o sastavu, ~ 24 s/sliku mjereno
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 koraka ~ 8 min, 480p/16 koraka ~ 3 min 40 s, 720p/6 koraka + Turbo LoRA ~ 3 min 25 s
- Default tekst-video; neobičajena prelazak LoadImage prebaciti na sliku-video.
- Uzima se i nastavni model preuzimanja skripta i stvarna mjerena vremena (ne procjene)

## Brz početak

Snimka modela: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB iz ModelScope, nastavljiv).
Kopirajte JSON datoteke iz `workflows/` u `<ComfyUI>/user/default/workflows/`, osvježite web UI i otvorite putem Workflow → Browse Workflows.
Za T2I samo uređujte pozitivni poziv; za T2V također opisujte pokret kamere (npr. "spori horizontalni panel").
Za sliku na video, pritisnite Ctrl+B na LoadImage u grupi 'slika na video' da ga ne obiđete i učite prvi okvir.

## Zahtjevi

ComfyUI 0.34.0+, 12 GB VRAM (8 GB radi za brze / niske rezolucije), preporučeno 32 GB RAM, ~ 35 GB diska; Windows ili Linux.

## Unimka

- U 720p / 20 step sistem RAM je čvršći od VRAM; nedostatak RAM može zamrznuti cijelu mašinu.
- U skladu s člankom 3. stavkom 1. točkama 4. i 5.

## Licencje i krediti

[MIT](../../../LICENSE); autorska prava na modele pripadaju njihovim izdavačima, gledajte NOTICE i doc/models.md.

---

Za više detalja, snimaka zaslona i potpune dokumentacije pogledajte [Potpuni pojednostavljeni kineski README](../../../README.md)

