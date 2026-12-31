[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Kollezzjoni ta ' flussi ta' xogħol ComfyUI attwalment ittestjati fuq laptop VRAM ta ' 12 GB: 2 test-to-image + 3 text-to-video workflows bl-użu biss nodes ewlenin ComfyUI ⁇ ebda pakketti node personalizzati, sempliċement tniżżel il-mudelli u importa l-JSON.

## Karatteristiċi

- 01 Z-Image Turbo Qualità: 10242 → latent 1.5× → resampling → RealESRGAN 4× → 30722, ~57 s/immaġni mkejla
- 02 Z-Image Turbo Fast: 10242 dirett għal abbozzi ta' kompożizzjoni, ~ 24 s/immaġni mkejla
- 03/04/05 Wan2.2 TI2V-5B vidjos: 720p/20 passi ~8 min, 480p/16 passi ~3 min 40 s, 720p/6 passi + Turbo LoRA ~3 min 25 s
- It-test għal vidjo bħala default; agħar minn LoadImage biex tbiddel għall-immaġni għal vidjo.
- Jinkludi skritt ta' download tal-mudell li jista' jerġa' jiġi rrestaurat u timings imkejla reali (mhux stimi)

## Bidu malajr

Modelli tniżżil: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB minn ModelScope, resumable).
Kopja fajls JSON minn `workflows/` għal `<ComfyUI>/user/default/workflows/`, refresh l-UI tal-web u tiftaħ permezz ta ' Workflow → Browse Workflows.
Għall-T2I sempliċement editja l-impunt pożittiv; għall-T2V jiddeskrivi wkoll il-moviment tal-kamera (eż. "pan orizzontali bil-mod").
Għal stampa għal vidjo, iċċaqlaq Ctrl+B fuq LoadImage fil-grupp 'immaġni għal video' biex titneħħa u tniżżel l-ewwel qafas.

## Rekwiżiti

ComfyUI 0.34.0+, 12 GB VRAM (8 GB jaħdem għal veloċi / low-res), 32 GB RAM rakkomandata, ~ 35 GB disk; Windows jew Linux.

## Noti

- Fil-pass 720p / 20 sistema RAM hija aktar stretta minn VRAM; insuffiċjenti RAM jista 'jqiegħed l-magna kollha.
- Il-konfigurazzjonijiet li ma setgħux jitħaddmu (eż. 121 qafas) huma dokumentati b'mod onest fl-aħħar tar-README Ċiniż.

## Il-liċenzja u l-krediti

[MIT](../../../LICENSE); id-drittijiet tal-awtur tal-mudell huma ta' l-edituri rispettivi tagħhom, ara NOTICE u docs/models.md.

---

Għal aktar dettalji, skrinshots u dokumentazzjoni sħiħa, ara l- [QREDIJA KBISA Semplifikata taċ-Ċiniż](../../../README.md)

