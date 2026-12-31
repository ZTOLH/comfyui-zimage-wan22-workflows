[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B

Zbirka ComfyUI radnih tokova testirana na 12 GB VRAM laptopu: 2 teksta-na-sliku + 3 tekst-na-video radni tokovi koristeći samo ComfyUI osnovne čvorove ⁇ bez prilagođenih paketa čvora, jednostavno preuzmite modele i importirajte JSON.

## Karakteristike

- 01 Z-Image Turbo Kvalitet: 10242 → latentno 1,5× → resampling → RealESRGAN 4× → 30722, ~57 s/izrađena slika
- 02 Z-Image Turbo Fast: direktno 10242 za kompozitivne nacrte, ~ 24 s/izraz mjereno
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 koraka ~8 min, 480p/16 koraka ~3 min 40 s, 720p/6 koraka + Turbo LoRA ~3 min 25 s
- Tekst-na-video podrazumevano; Unbypass LoadImage da pređete na sliku-na-videu.
- Uključuje skraćeni model za preuzimanje skripte i stvarne izmjerene vremenske periode (ne procjene)

## Brz početak

Preuzmite modele: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB iz ModelScope, obnovljivi).
Kopiraj JSON datoteke iz `workflows/` u `<ComfyUI>/user/default/workflows/`, osveži web UI i otvori preko Workflow → Browse Workflows.
Za T2I samo uređujte pozitivan poziv; za T2V takođe opišite kretanje kamere (npr. "spori horizontalni pan").
Za pretvaranje slike u video, pritisnite Ctrl+B na LoadImage u grupi 'image-to-video' da biste ga zaobišli i učitali prvi okvir.

## Zahtjevi

ComfyUI 0.34.0+, 12 GB VRAM-a (8 GB radi za brzu/nisku rezoluciju), 32 GB RAM preporučeno, ~35 GB disk; Windows ili Linux.

## Uznake

- Na 720p / 20 stepeni sistem RAM je tjesniji od VRAM-a; nedovoljan RAM može zamrznuti cijelu mašinu.
- Konfiguracije koje nisu uspjele da se pokrenu (npr. 121 okvira) su dokumentovane na kraju kineske README.

## Licencje i krediti

[MIT](../../../LICENSE); autorska prava na modele pripadaju njihovim izdavačima, pogledajte NOTICE i docs/models.md.

---

Za više detalja, snimaka ekrana i kompletnu dokumentaciju pogledajte [Cjelokupna pojednostavljena kineska README](../../../README.md)

