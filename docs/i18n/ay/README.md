[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Mä tamax ComfyUI irnaqawinaka chiqpachapuni yant'atawa 12 GB VRAM laptopanxa: 2 texto-imagen + 3 texto-video irnaqawinaka ukjamarakiwa, akax Comfy UI core nodes ukanakwa ⁇ janiw kuna pachanakas utjkiti, modelo ukanak apaqasma ukat JSON ukamp aptasma.

## Características

- 01 Z-Image Turbo Qullqi: 10242 → imantata 1.5× → kut'ayasiña → RealESRGAN 4× → 30722, ~57 s/imagen ukjam tupt'ata
- 02 Z-Image Turbo Fast: direct 10242 wakichäwinakataki, ~ 24 s/imagen ukch'ukiyañataki
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 pas ~8 min, 480p/16 pas ~3 min 40 s, 720p/6 pas + Turbo LoRA ~3 min 25 s
- Text-to-video por defecto; unbypass LoadImage to switch to image-to-vide. VAE decoding de azulejos VRAM apnaqäwix juk'aqtawayi
- Ukax mayamp apkatat modelo apaqañatak qillqawimpi, chiqpach pachawimpi (jan uka jakhüwinakat)

## Inicio Rápido

Jisk'a modelliruw apaqasma: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ModelScope, mayamp apkatasma).
JSON archivos `workflows/` uksat `<ComfyUI>/user/default/workflows/` ukar copiañani, web UI uksa machaqapt'ayani ukatx Workflow → Browse Workflows uka tuqi jist'ararakini.
T2I ukatakix askiw uka mayt'äwix mayjt'ayatañapa; T2V ukatakix jamuqanakas sarantaskakispawa (jicha "lento pan horizontal").
Jist'aña jamuqata video, Ctrl+B ukampixa LoadImage ukanwa "jist'añata video" tamax uñakipatani ukatx nayrïr fotot apkatani.

## Requerimientos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ukax wali jank'aki/qullqi chaniptayañatakirakiwa), 32 GB RAM iwxt'atawa, ~35 GB disk; Windows jan ukax Linux.

## Nota

- 720p / 20 step uksanx RAM ukax VRAM ukhat sipan juk'amp ch'ullqhiwa; jan phuqhat RAM ukax taqpach maquinaruw katjañ atispa.
- Kunatix jan sum apkatatäkäna (jiwasatakixa 121 fotonakaniwa) ukax chino README ukan tukuyanx qhanpach qillqt'atawa.

## Licencia & Créditos

[MIT]{\displaystyle {MIT}{\textstyle:LICENSE}}); modelo copyright ukax editores jupanakankiriwa, uñakipaya NOTICE ukat docs/models.md.

---

Jaqenak jan walt'äwinx, pantallas ukat documentación completat uñjirïta. [Chino simplificado README](../../../README.md)

