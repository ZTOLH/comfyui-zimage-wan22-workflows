[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Zbirka delovnih tokov ComfyUI je dejansko preizkušena na prenosnem računalniku VRAM z 12 GB: 2 besedila v sliko + 3 besedilnih v video tokov, ki uporabljajo samo jedre ComfyUI ⁇ brez prilagojenih paketov vozlov, preprosto prenesite modele in uvozite JSON.

## Značilnosti

- 01 Z-Image Turbo Kvaliteta: 10242 → latentna 1,5× → ponovna vzorec → RealESRGAN 4× → 30722, ~57 s/imago izmerjeno
- 02 Z-Image Turbo Fast: neposredno 10242 za osnutke sestave, ~ 24 s/izgled izmerjen
- 03/04/05 Wan2.2 TI2V-5B videoposnetki: 720p/20 korak ~ 8 min, 480p/16 korak ~ 3 min 40 s, 720p/6 korak + Turbo LoRA ~ 3 min 25 s
- Predpostavljeno besedilo na video; preklicite LoadImage, da prehodite na sliko na video.
- Vključuje nastavljiv scenarij za prenos modela in realno merjeno časovno obdobje (ne ocen)

## Hitro začetek

Izplačilo modelov: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB iz ModelScope, ponovno uporabljiv).
Kopirati datoteke JSON iz `workflows/` v `<ComfyUI>/user/default/workflows/`, osvežiti spletno UI in odpreti prek poteka dela → Preiskavanje delovnih tokov.
Za T2I preprosto urejte pozitiven znak; za T2V opisujte tudi gibanje kamere (npr. "pomalji vodoravni panel").
Za sliko na video pritisnite Ctrl+B v skupini LoadImage v kategoriji 'slika na video', da ga ne obiščete in prenesete prvi okvir.

## Zahteve

ComfyUI 0.34.0+, 12 GB VRAM (8 GB deluje za hitre/nizko raztopine), priporočljivo 32 GB RAM, ~ 35 GB disk; Windows ali Linux.

## Opombe

- Pri 720p / 20 korakih je RAM strožja od VRAM; nezadostna RAM lahko zamrzne celotno stroj.
- Konfiguracije, ki niso se izvajale (npr. 121 okvirov), so na koncu kitajskega README pošteno dokumentirane.

## Licenca in krediti

[MIT](../../../LICENSE); avtorske pravice na modele pripadajo njihovim izdajateljem, glej NOTICE in docs/models.md.

---

Za več podrobnosti, zaslone in celotno dokumentacijo glejte [Celotna preprosta kitajska README](../../../README.md)

