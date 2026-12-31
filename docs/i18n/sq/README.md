[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Një koleksion i flukseve të punës ComfyUI të testuara në të vërtetë në një laptop VRAM 12 GB: 2 flukse pune tekst-në-imazh + 3 flukse pune tekst-në-video duke përdorur vetëm nyjet kryesore ComfyUI — pa paketa nyje të personalizuara, thjesht shkarkoni modelet dhe importoni JSON.

## Karakteristikat

- 01 Z-Image Turbo Cilësia: 1024² → latente 1,5× → rimostrim → RealESRGAN 4× → 3072², ~57 s/imazh i matur
- 02 Z-Image Turbo Fast: direkt 1024² për draftet e kompozimeve, ~24 s/imazh i matur
- 03/04/05 Videot Wan2.2 TI2V-5B: 720p/20 hapa ~8 min, 480p/16 hapa ~3 min 40 s, 720p/6 hapa + Turbo LoRA ~3 min 25 s
- Tekst-në-video si parazgjedhje; anashkaloni LoadImage për të kaluar në imazh-në-video. Dekodimi me pllaka VAE ul përdorimin e VRAM
- Përfshin skriptin e shkarkimit të modelit që mund të rifillohet dhe oraret e matura reale (jo vlerësime)

## Filloni shpejt

Shkarkoni modelet: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB nga ModelScope, i rifillueshëm).
Kopjoni skedarët JSON nga `workflows/` në `<ComfyUI>/user/default/workflows/`, rifreskoni ndërfaqen e uebit dhe hapeni përmes Workflow → Browse Workflows.
Për T2I thjesht modifikoni promptin pozitiv; për T2V përshkruani gjithashtu lëvizjen e kamerës (p.sh. 'panish i ngadalshëm horizontal').
Për "imazh në video", shtypni Ctrl+B në LoadImage në grupin "imazh në video" për ta anashkaluar atë dhe për të ngarkuar kornizën e parë.

## Kërkesat

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funksionon për shpejtësi/rezolucion të ulët), rekomandohet 32 ​​GB RAM, disk ~ 35 GB; Windows ose Linux.

## Notat

- Në 720p / 20 hapa RAM-i i sistemit është më i ngushtë se VRAM; RAM i pamjaftueshëm mund të ngrijë të gjithë makinën.
- Konfigurimet që nuk u ekzekutuan (p.sh. 121 korniza) dokumentohen me ndershmëri në fund të README kineze.

## Licenca & Kredite

[MIT](../../../LICENSE); Të drejtat e autorit të modelit u përkasin botuesve të tyre përkatës, shihni NJOFTIM dhe docs/models.md.

---

Për më shumë detaje, fotografi të ekranit dhe dokumentim të plotë, shihni [README e plotë i Shqipërisë së Shqipshme](../../../README.md)

