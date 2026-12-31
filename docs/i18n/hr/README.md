[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B

Zbirka ComfyUI tokova rada testirana na 12 GB VRAM laptopu: 2 teksta-slika + 3 tekst-video tokovi rada koristeći samo ComfyUI osnovne čvorove ⁇ bez prilagođenih paketa čvora, jednostavno preuzmite modele i importirajte JSON.

## Označenja

- 01 Z-slika Turbo kvaliteta: 10242 → latentna 1,5 × → resampling → RealESRGAN 4 × → 30722, ~57 s / slika mjerena
- 02 Z-Image Turbo Fast: direktno 10242 za kompozitivne nacrtove, ~ 24 s / mjerena slika
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 koraka ~8 min, 480p/16 koraka ~3 min 40 s, 720p/6 koraka + Turbo LoRA ~3 min 25 s
- Tekst-na-video podrazumevano; unbypass LoadImage da pređe na sliku-na-videu.
- Uložen je scenarij za preuzimanje modela koji se može nastaviti i stvarna mjerena vremena (ne procjene)

## Brz početak

Preuzmite modele: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB iz ModelScope, obnovljivi).
Kopirajte JSON datoteke iz `workflows/`-a u `<ComfyUI>/user/default/workflows/`, osvežite web UI i otvorite putem Workflow → Browse Workflows.
Za T2I samo uređujte pozitivan poziv; za T2V također opišite kretanje kamere (npr. "spori horizontalni pan").
Za pretvaranje slike u video, pritisnite Ctrl+B na LoadImage u grupi 'image-to-video' da biste ga oborili i učitali prvi okvir.

## Zahtjevi

ComfyUI 0.34.0+, 12 GB VRAM-a (8 GB radi za brzu / nisku rezoluciju), preporučeno 32 GB RAM-a, ~ 35 GB disk; Windows ili Linux.

## Unimka

- Kod 720p / 20 koraka sustavni RAM je tjesniji od VRAM-a; nedovoljna memorija može zamrznuti cijelu mašinu.
- Konfiguracije koje nisu uspjele pokrenuti (npr. 121 okvira) dokumentirane su na kraju kineskog README-a.

## Licencje i krediti

[MIT](../../../LICENSE); autorska prava na modele pripadaju njihovim izdavačima, vidjeti NOTICE i docs/models.md.

---

Za više detalja, snimaka zaslona i potpune dokumentacije pogledajte [Potpuni pojednostavljeni kineski README](../../../README.md)

