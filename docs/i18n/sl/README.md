[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B

Zbirka ComfyUI potekov dela, ki so bili dejansko preizkušeni na prenosnem računalniku z 12 GB VRAM: 2 teksta-na-sliko + 3 besedila-na-video poteki dela, ki uporabljajo samo jedrne vozlišča ComfyUI ⁇ brez prilagojenih paketov vozlišč, preprosto prenesite modele in uvozite JSON.

## Značilnosti

- 01 Z-slika Turbo Kakovost: 10242 → latentna 1,5 × → resampling → RealESRGAN 4 × → 30722, ~ 57 s / slika izmerjena
- 02 Z-Image Turbo Fast: neposredna 10242 za kompozicijske osnutke, ~ 24 s/izmerjena slika
- 03/04/05 Wan2.2 TI2V-5B videoposnetki: 720p / 20 korakov ~ 8 min, 480p / 16 korakov ~ 3 min 40 s, 720p / 6 korakov + Turbo LoRA ~ 3 min 25 s
- Privzeto besedilo v video; unbypass LoadImage za preklop na sliko v video. Dekodiranje VAE z ploščicami zmanjša porabo VRAM-a
- Vključuje skript za prenos modela, ki ga je mogoče obnoviti, in dejansko izmerjene časovne preskuse (ne ocene)

## Hitro začetek

Prenesite modele: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB iz ModelScope, obnovljiv).
Kopirajte datoteke JSON iz `workflows/` v `<ComfyUI>/user/default/workflows/`, osvežite spletno uporabniško vmesnik in odprite prek poteka dela → Preglejte poteke dela.
Za T2I preprosto uredite pozitivni poziv; za T2V tudi opišite gibanje kamere (npr. "počasno vodoravno premikanje").
Za prenos slike v video, pritisnite Ctrl+B na LoadImage v skupini 'image-to-video', da ga obidete in naložite prvi okvir.

## Zahteve

ComfyUI 0.34.0+, 12 GB VRAM (8 GB deluje za hitro/nizko ločljivost), 32 GB RAM priporočeno, ~35 GB disk; Windows ali Linux.

## Opombe

- Pri 720p / 20 korakih je sistem RAM tesnejši od VRAM-a; nezadosten RAM lahko zamrzne celoten stroj.
- Konfiguracije, ki niso bile izvedene (npr. 121 okvirjev), so dokumentirane na koncu kitajskega README-ja.

## Licenca in krediti

[MIT](../../../LICENSE); avtorske pravice za modele pripadajo njihovim izdajateljem, glej NOTICE in docs/models.md.

---

Za več podrobnosti, zaslone in celotno dokumentacijo glejte [Celotna preprosta kitajska README](../../../README.md)

