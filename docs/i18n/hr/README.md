[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Zbirka ComfyUI radnih procesa zapravo testirana na 12 GB VRAM prijenosnom računalu: 2 teksta u sliku + 3 teksta u video radna procesa koristeći samo ComfyUI osnovne čvorove — bez prilagođenih paketa čvorova, samo preuzmite modele i uvezite JSON.

## Označenja

- 01 Z-Image Turbo kvaliteta: 1024² → latentno 1,5× → ponovno uzorkovanje → RealESRGAN 4× → 3072², izmjereno ~57 s/slici
- 02 Z-Image Turbo Fast: izravno 1024² za skice kompozicije, ~24 s/slici izmjereno
- 03/04/05 Wan2.2 TI2V-5B video zapisi: 720p/20 koraka ~8 min, 480p/16 koraka ~3 min 40 s, 720p/6 koraka + Turbo LoRA ~3 min 25 s
- Tekst u video prema zadanim postavkama; poništite LoadImage za prebacivanje na sliku u video. Popločano VAE dekodiranje smanjuje upotrebu VRAM-a
- Uključuje skriptu za preuzimanje modela koja se može nastaviti i stvarno izmjerena vremena (ne procjene)

## Brz početak

Preuzmite modele: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB iz ModelScopea, moguće nastaviti).
Kopirajte JSON datoteke iz `workflows/` u `<ComfyUI>/user/default/workflows/`, osvježite web sučelje i otvorite putem Workflow → Browse Workflows.
Za T2I samo uredite pozitivni prompt; za T2V također opišite kretanje kamere (npr. 'sporo vodoravno pomicanje').
Za sliku-u-video, pritisnite Ctrl+B na LoadImage u 'image-to-video' grupi da je preskočite i učitate prvi okvir.

## Zahtjevi

ComfyUI 0.34.0+, 12 GB VRAM (8 GB radi za brzu/nisku razlučivost), preporučeno 32 GB RAM-a, ~35 GB diska; Windows ili Linux.

## Unimka

- Pri 720p / 20 koraka RAM sustava je čvršći od VRAM-a; nedovoljno RAM-a može zamrznuti cijeli stroj.
- Konfiguracije koje se nisu uspjele pokrenuti (npr. 121 okvir) su pošteno dokumentirane na kraju kineskog README-a.

## Licencje i krediti

[MIT](../../../LICENSE); autorska prava modela pripadaju njihovim izdavačima, pogledajte OBAVIJEST i docs/models.md.

---

Za više detalja, snimaka zaslona i potpune dokumentacije pogledajte [Potpuni pojednostavljeni kineski README](../../../README.md)

