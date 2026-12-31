[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Një koleksion i rrjedhjeve të punës ComfyUI u testua në një laptop me 12 GB VRAM: 2 rrjedhje pune nga teksti në imazh + 3 tekst-në-video duke përdorur vetëm nyjet kryesore të ComfyUI ⁇ pa paketa të veçanta të nyjeve, thjesht shkarkoni modelet dhe importoni JSON.

## Karakteristikat

- 01 Z-Image Turbo Cilësi: 10242 → latente 1.5 × → resample → RealESRGAN 4 × → 30722, ~57 s / imazh i matur
- 02 Z-Image Turbo Fast: direkt 10242 për draftet e kompozitës, ~ 24 sekonda / imazh i matur
- 03/04/05 Wan2.2 TI2V-5B video: 720p / 20 hapa ~ 8 min, 480p / 16 hapa ~ 3 min 40 s, 720p / 6 hapa + Turbo LoRA ~ 3 min 25 s
- Teksti-në-video sipas parazgjedhjes; Unbypass LoadImage për të kaluar në imazh-në-vidjo. Dekodimi i VAE me pllaka ul përdorimin e VRAM
- Përfshin skenarin e shkarkimit të modelit që mund të rifillohet dhe kohëzgjatjet e matura reale (jo vlerësimet)

## Filloni shpejt

Shkarkoni modelet: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB nga ModelScope, i ripërtërirueshëm).
Kopjoni skedarët JSON nga `workflows/` në `<ComfyUI>/user/default/workflows/`, rifreskoni UI-në e uebit dhe hapni përmes Workflow → Browse Workflows.
Për T2I thjesht redaktoni thirrjen pozitive; për T2V përshkruani gjithashtu lëvizjen e kamerës (p.sh. "panel horizontal i ngadaltë").
Për imazhin në video, shtypni Ctrl+B në LoadImage në grupin 'imazhin në vide' për ta anashkaluar atë dhe të ngarkoni një kornizë të parë.

## Kërkesat

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funksionon për rezolucion të shpejtë / të ulët), 32 GB RAM rekomanduar, ~ 35 GB disk; Windows ose Linux.

## Notat

- Në 720p / 20 hapa RAM-i i sistemit është më i ngushtë se VRAM; RAM e pamjaftueshme mund të ngrijë tërë makinën.
- Konfigurimet që nuk arritën të funksiononin (p.sh. 121 korniza) janë dokumentuar në mënyrë të sinqertë në fund të README kineze.

## Licenca & Kredite

[MIT](../../../LICENSE); të drejtat e autorit të modeleve i përkasin botuesve të tyre, shih NOTICE dhe docs/models.md.

---

Për më shumë detaje, fotografi të ekranit dhe dokumentim të plotë, shihni [README e plotë i Shqipërisë së Shqipshme](../../../README.md)

