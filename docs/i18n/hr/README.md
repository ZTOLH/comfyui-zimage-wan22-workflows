[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Kompletne kompatibilne linije ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Skup kompletnih radnih nizova ComfyUI koji je stvarno testiran na laptopu s 12 GB VRAM-a: 2 niza tekst-u-sliku + 3 niza tekst-u-video koristeći samo osnovne čvorove ComfyUI — bez prilagođenih paketa čvorova, samo preuzmite modele i uvežite JSON datoteku.

## Označenja

- 01 Z-Image Turbo Kvaliteta: 1024² → latent 1.5× → ponovno uzimanje → RealESRGAN 4× → 3072², ~57 s/slika izmjereno
- 02 Z-Image Turbo Brzina: direktna 1024² za draftove sastava, ~24 s/slika izmjereno
- 03/04/05 Wan2.2 TI2V-5B videa: 720p/20 koraka ~8 min, 480p/16 koraka ~3 min 40 s, 720p/6 koraka + Turbo LoRA ~3 min 25 s
- Podrazumjevano tekst na video; isključi LoadImage da bi se prešao na sliku na video. Tiled VAE dekodiranje smanjuje korištenje VRAM-a
- Uključuje skriptu za ponovno preuzimanje modela i izmjerene vrijeme (ne procjene)

## Brz početak

Preuzimanje modela: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB s ModelScope, ponovno preuzimanje)
Kopiraj JSON datoteke iz `workflows/` u `<ComfyUI>/user/default/workflows/`, osvježi web interfejs i otvori putem Workflow → Pretraži Workflowove
Za T2I samo izmijeni pozitivni prompt; za T2V opisite i kretanje kamere (npr. 'sporost horizontalno pomicanje')
Za sliku na video, pritisnite Ctrl+B na LoadImage u grupi 'slika na video' da bi isključili i preuzeli prvu sliku

## Zahtjevi

ComfyUI 0.34.0+, 12 GB VRAM (8 GB je dovoljno za brz/nižu rezoluciju), preporučuje se 32 GB RAM-a, ~35 GB diska; Windows ili Linux

## Unimka

- Na 720p / 20 koraka sistema je manje RAM-a od VRAM-a; nedovoljno RAM-a može zamrzavati cijeli računar
- Konfiguracije koje nisu uspjelo pokretati (npr. 121 okvira) su istinito dokumentirane na kraju hrvatskog README-a

## Licencje i krediti

[MIT](../../../LICENSE); pravila modela pripadaju svojim izdavačima, pogledajte NOTICE i docs/models.md.

---

Za više detalja, snimaka zaslona i potpune dokumentacije pogledajte [Potpuni pojednostavljeni kineski README](../../../README.md)

