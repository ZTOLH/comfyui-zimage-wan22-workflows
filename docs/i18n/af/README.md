[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

'n Samenvatting van ComfyUI workflows wat daadwerks op 'n 12 GB VRAM laptop getoets is: 2 tekst-na-afbeelding + 3 tekst-na-video workflows met slegs ComfyUI kernnodes — geen aangepaste node-pakke nie, net die modelle laai en die JSON importeer.

## Kenmerke

- 01 Z-Image Turbo Kwaliteit: 1024² → latensie 1,5× → heropmaak → RealESRGAN 4× → 3072², ~57 s/afbeelding gemeten
- 02 Z-Image Turbo Snel: direk 1024² vir kompositieontwerpe, ~24 s/afbeelding gemete
- Wan2.2 TI2V-5B videos: 720p/20 stappe ~8 min, 480p/16 stappe ~3 min 40 s, 720p/6 stappe + Turbo LoRA ~3 min 25 s
- Standaard tekst-na-video; verander LoadImage om na beeld-na-video te gaan. Gepaarde VAE-dekoding verlaag VRAM gebruik
- Bevat herstelbare model-download script en werklik gemete tydspanne (nie geskatt nie)

## Vinnige begin

Laai models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB van ModelScope, herstelbaar)
Kopieer JSON-bestande uit `workflows/` na `<ComfyUI>/user/default/workflows/`, verskaf die web-UI en open via Workflow → Blaai Workflows
Vir T2I pas net die positiewe prompt aan; vir T2V beskryf ook kamerabeweging (bv. 'lang horisontale pan')
Vir beeld-na-video, druk Ctrl+B op LoadImage in die 'beeld-na-video' groep om dit te verander en 'n eerste frame op te laai

## Vereistes

ComfyUI 0.34.0+, 12 GB VRAM (8 GB werk vir swaarder/laag-res), 32 GB RAM aanbeveel, ~35 GB skrif; Windows of Linux

## Notas

- By 720p / 20 stappe is die stelsel RAM strakker as VRAM; onvoldoende RAM kan die hele maas verstop
- Konfigurasies wat nie geslaag het (bv. 121 beelde) word eerlik gedokumenteer by die einde van die Chinees README

## Lisensie en krediete

[MIT](../../../LICENSE); die regte van model behoort aan hul respeksieke uitgevers, sien NOTICE en docs/models.md.

---

Vir meer besonderhede, skermkiekies en volledige dokumentasie, sien die [Volledige vereenvoudigde Chinese LEES](../../../README.md)

