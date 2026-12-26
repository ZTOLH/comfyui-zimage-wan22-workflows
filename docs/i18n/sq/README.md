[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Suite Workflow ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Një koleksion i fluturimeve të punës ComfyUI në fakt testohet në një laptop VRAM prej 12 GB: 2 fluturime të punës nga teksti në imazh + 3 fluturime tekst-video duke përdorur vetëm nodet thelbësore ComfyUI ⁇ asnjë paketë të përshtatshme të nodeve, thjesht shkarkoni modelet dhe importoni JSON.

## Karakteristikat

- 01 Z-Image Turbo Cilësi: 10242 → latent 1.5× → repampling → RealESRGAN 4× → 30722, ~57 s/imatge matur
- 02 Z-Image Turbo Fast: direkt 10242 për projektet e kompozitës, ~ 24 sekonda/imatge të matur
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 hapa ~ 8 min, 480p/16 hapa ~ 3 min 40 s, 720p/6 hapa + Turbo LoRA ~ 3 min 25 s
- Tekst-video në mënyrë të domosdoshme; largohu LoadImage për të kaluar në imazh-video. Dekodifikimi VAE i shtuar ul përdorimin e VRAM
- Përfshiron skenarën e shkarkimit të modelet e ringjallura dhe kohëzgjatjet reale të matur (jo vlerësime)

## Filloni shpejt

Modelet e shkarkimit: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB nga ModelScope, të ripërdorshme).
Kopjoje skedarët JSON nga `workflows/` në `<ComfyUI>/user/default/workflows/`, rinovoni UI-në e internetit dhe hapni përmes Workflow → Browse Workflows.
Për T2I thjesht editojeni kërkesën pozitive; për T2V përshkruani gjithashtu lëvizjen e kamerës (p.sh. "plakë të ngadaltë horizontale").
Për të bërë foto-video, shtypni Ctrl+B në LoadImage në grupin 'image-to-video' për ta shmangur atë dhe ngarkuar një kuadër të parë.

## Kërkesat

ComfyUI 0.34.0+, 12 GB VRAM (8 GB punon për të shpejtë / me rezolucion të ulët), 32 GB RAM rekomanduar, ~ 35 GB disk; Windows ose Linux.

## Notat

- Në 720p / 20 step sistemi RAM është më i ngushtë se VRAM; RAM jo e mjaftueshme mund të ngrirë të gjithë makinën.
- Konfigurimet që nuk funksionuan (p.sh. 121 kuadër) dokumentohen me ndershmëri në fund të README-së kineze.

## Licenca & Kredite

[MIT](../../../LICENSE); të drejtat e autorit të modelet i përkasin botuesit e tyre të respektuara, shih NOTICE dhe docs/models.md.

---

Për më shumë detaje, fotografi të ekranit dhe dokumentim të plotë, shihni [README e plotë i Shqipërisë së Shqipshme](../../../README.md)

