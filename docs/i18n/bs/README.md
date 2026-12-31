[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Kolekcija ComfyUI radnih tokova zapravo testirana na 12 GB VRAM laptop: 2 tekst-na-slika + 3 tekst-na -video radni tokovi koristeći samo ComfyUI osnovne čvorove ⁇ bez prilagođenih čvorovnih paketa, samo preuzmite modele i uvožite JSON.

## Karakteristike

- 01 Z-Image Turbo Kvalitet: 10242 → latentni 1,5× → ponovljeni uzorak → RealESRGAN 4× → 30722, ~57 s/imagen mjereno
- 02 Z-Image Turbo Fast: direktna 10242 za rasprave o sastavu, ~ 24 s/s slika
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 koraka ~ 8 min, 480p/16 koraka ~ 3 min 40 s, 720p/6 koraka + Turbo LoRA ~ 3 min 25 s
- Default tekst-video; prebaci LoadImage da bi se prešao na slika-video.
- Uzima se nastavljiv model preuzimanja skripta i stvarna mjerena vremena (ne procjene)

## Brz početak

Model za preuzimanje: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB iz ModelScope, nastavljiv).
Kopiraj JSON datoteke iz `workflows/` u `<ComfyUI>/user/default/workflows/`, osvježi web UI i otvori preko Workflow → Browse Workflows.
Za T2I samo uređujte pozitivan poziv; za T2V takođe opisujte pokret kamere (npr. "spori horizontalni panel").
Za sliku na video, pritisnite Ctrl+B na LoadImage u grupi 'slika na video' da ga ne obiđete i učite prvi okvir.

## Zahtjevi

ComfyUI 0.34.0+, 12 GB VRAM (8 GB radi za brze / niske rezolucije), preporučeno 32 GB RAM, ~ 35 GB disk; Windows ili Linux.

## Uznake

- Na 720p / 20 step sistem RAM je čvršći od VRAM; nedostatak RAM može zamrznuti celu mašinu.
- Konfiguracije koje nisu uspele da se pokrenu (npr. 121 okvir) su iskreno dokumentovane na kraju kineske README-e.

## Licencje i krediti

[MIT](../../../LICENSE); autorska prava na modele pripadaju njihovim izdavačima, gledajte NOTICE i docs/models.md.

---

Za više detalja, snimaka ekrana i kompletnu dokumentaciju pogledajte [Cjelokupna pojednostavljena kineska README](../../../README.md)

