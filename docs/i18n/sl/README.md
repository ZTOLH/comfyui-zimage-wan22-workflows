[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Komfui Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Skupina komfui workflowov, resno preizkušena na laptopu s 12 GB VRAM: 2 workflow za tekst v sliko in 3 workflow za tekst v video, ki uporabljajo samo osnovne vozlišča ComfyUI – brez specialnih paketov vozlišč, le prenesite modele in vnesite JSON.

## Značilnosti

- 01 Z-Image Turbo Kakovost: 1024² → latent 1.5× → ponovno vzorčenje → RealESRGAN 4× → 3072², ~57 s/obrazec izmerjeno
- 02 Z-Image Turbo Hitro: neposredno 1024² za predlogi sestavitve, ~24 s/obrazec izmerjeno
- 03/04/05 Wan2.2 TI2V-5B videoposnetki: 720p/20 korakov ~8 min, 480p/16 korakov ~3 min 40 s, 720p/6 korakov + Turbo LoRA ~3 min 25 s
- Po defaultu: besedilo v videoposnetek; za preklop na sliko v videoposnetek odstranite nalaganje slike. Površinsko dekodiranje VAE z mrežami zmanjša uporabo VRAM
- Vključuje skripto za ponovno nalaganje modela in izmerjene čase (ne ocene)

## Hitro začetek

Nalaganje modelov: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB iz ModelScope, ponovno nalaganje)
Kopirajte JSON datoteke iz `workflows/` v `<ComfyUI>/user/default/workflows/`, osvežite spletno vmesnico in odprite preko Workflow → Preiskati delovanje
Za T2I samo spremeni pozitivno področje; za T2V opisujte tudi gibanje kamer (npr. 'pomembna horizontalna premik')
Za sliko v videoposnetek pritisnite Ctrl+B na LoadImage v skupini 'slika v videoposnetek' za odstranitev in naložite prvi obrazec

## Zahteve

ComfyUI 0.34.0+, 12 GB VRAM (8 GB je dovolj za hitro in nizko različnost), 32 GB RAM priporočeno, ~35 GB diska; Windows ali Linux

## Opombe

- Pri 720p / 20 korakov je uporabna RAM manjša kot VRAM; ne dovoljeno RAM lahko zastavi celo računalnik
- Konfiguracije, ki so neuspele (npr. 121 obrazcev), so pravilno opisane na koncu slovenskega README-a

## Licenca in krediti

[MIT](../../../LICENSE); avtorji modelov pripadajo svojim izdajalcem, glej NOTICE in docs/models.md.

---

Za več podrobnosti, zaslone in celotno dokumentacijo glejte [Celotna preprosta kitajska README](../../../README.md)

