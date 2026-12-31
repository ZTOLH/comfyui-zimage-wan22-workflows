[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Kolekcija ComfyUI tokova rada koji je zapravo testiran na laptopu od 12 GB VRAM: 2 teksta u sliku + 3 toka rada teksta u video koristeći samo ComfyUI osnovne čvorove — bez prilagođenih paketa čvorova, samo preuzmite modele i uvezite JSON.

## Karakteristike

- 01 Z-Image Turbo kvalitet: 1024² → latentni 1,5× → resample → RealESRGAN 4× → 3072², ~57 s/izmjerena slika
- 02 Z-Image Turbo Fast: direktno 1024² za nacrte kompozicije, izmjereno ~24 s/slika
- 03/04/05 Wan2.2 TI2V-5B video zapisi: 720p/20 koraka ~8 min, 480p/16 koraka ~3 min 40 s, 720p/6 koraka + Turbo LoRA ~3 min 25 s
- Tekst u video po defaultu; poništite premošćivanje LoadImage za prebacivanje na sliku u video. Popločano VAE dekodiranje smanjuje upotrebu VRAM-a
- Uključuje skriptu za preuzimanje modela koji se može nastaviti i stvarno izmjereno vrijeme (ne procjene)

## Brz početak

Preuzmite modele: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB iz ModelScope-a, može se nastaviti).
Kopirajte JSON datoteke iz `workflows/` u `<ComfyUI>/user/default/workflows/`, osvježite web korisničko sučelje i otvorite preko Workflow → Browse Workflows.
Za T2I samo uredite pozitivni prompt; za T2V također opisuju kretanje kamere (npr. 'sporo horizontalno pomicanje').
Za sliku-na-video, pritisnite Ctrl+B na LoadImage u grupi 'image-to-video' da biste je zaobišli i prenijeli prvi kadar.

## Zahtjevi

ComfyUI 0.34.0+, 12 GB VRAM-a (8 GB radi za brzu/nisku rezoluciju), 32 GB RAM-a preporučuje se, ~35 GB disk; Windows ili Linux.

## Uznake

- Pri 720p / 20 koraka sistemska RAM memorija je čvršća od VRAM-a; nedovoljno RAM-a može zamrznuti cijelu mašinu.
- Konfiguracije koje nisu uspjele da se pokrenu (npr. 121 okvir) su iskreno dokumentirane na kraju kineskog README-a.

## Licencje i krediti

[MIT](../../../LICENSE); autorska prava modela pripadaju njihovim izdavačima, pogledajte OBAVIJEST i docs/models.md.

---

Za više detalja, snimaka ekrana i kompletnu dokumentaciju pogledajte [Cjelokupna pojednostavljena kineska README](../../../README.md)

