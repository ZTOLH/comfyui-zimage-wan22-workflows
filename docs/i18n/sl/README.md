[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Zbirka delovnih tokov ComfyUI, dejansko preizkušena na prenosnem računalniku z 12 GB VRAM: 2 delovna toka besedila v sliko + 3 delovni tokovi besedila v video z uporabo samo osnovnih vozlišč ComfyUI — brez paketov vozlišč po meri, samo prenesite modele in uvozite JSON.

## Značilnosti

- 01 Z-Image Turbo Quality: 1024² → latentno 1,5× → ponovno vzorčenje → RealESRGAN 4× → 3072², izmerjeno ~57 s/sliko
- 02 Z-Image Turbo Fast: neposredno 1024² za osnutke kompozicije, izmerjeno ~24 s/sliko
- 03/04/05 Videoposnetki Wan2.2 TI2V-5B: 720p/20 korakov ~8 min, 480p/16 korakov ~3 min 40 s, 720p/6 korakov + Turbo LoRA ~3 min 25 s
- Privzeto besedilo v video; unbypass LoadImage za preklop na sliko v video. Dekodiranje VAE z ploščicami zmanjša uporabo VRAM-a
- Vključuje skript za prenos modela za nadaljevanje in dejanske izmerjene čase (ne ocene)

## Hitro začetek

Prenesite modele: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB iz ModelScope, možnost nadaljevanja).
Kopirajte datoteke JSON iz `workflows/` v `<ComfyUI>/user/default/workflows/`, osvežite spletni uporabniški vmesnik in odprite prek Potek dela → Prebrskaj po potekih dela.
Za T2I samo uredite pozitivni poziv; za T2V opišite tudi gibanje kamere (npr. 'slow horizontal pan').
Za sliko v video pritisnite Ctrl+B na LoadImage v skupini 'image-to-video', da jo razveljavite in naložite prvi okvir.

## Zahteve

ComfyUI 0.34.0+, 12 GB VRAM (8 GB deluje za hitro/nizko ločljivost), priporočeno 32 GB RAM-a, ~35 GB diska; Windows ali Linux.

## Opombe

- Pri 720p / 20 korakih je sistemski RAM tesnejši od VRAM-a; premalo RAM-a lahko zamrzne celoten stroj.
- Konfiguracije, ki se niso uspele zagnati (npr. 121 okvirjev), so pošteno dokumentirane na koncu kitajskega README.

## Licenca in krediti

[MIT](../../../LICENSE); avtorske pravice za modele pripadajo njihovim založnikom, glejte OBVESTILO in docs/models.md.

---

Za več podrobnosti, zaslone in celotno dokumentacijo glejte [Celotna preprosta kitajska README](../../../README.md)

